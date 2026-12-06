#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推送闭环：五态判定 + 只读 sha 回读 + GITHUB_TOKEN 适配。

判据（RUNBOOK 第六节）：
  * push 报 EOF / 502 / Empty reply 不等于失败，也不等于成功；只看 sha 比对。
  * 远端可能领先（另一台机器已提交）——此时 push 会被 non-fast-forward 拒绝，
    必须明确提示 `git pull --rebase`，不得重试到底再误报「真实推送失败」。
  * API 回读有缓存滞后（12-05 / 12-06 实证），故以 `git ls-remote` 为主通道；
    推送尝试耗尽后必须再走 `confirm_sync()` 带延迟独立复核，才允许判「推送失败」。

五态（相对远端 main）：
  synced    远端 == 本地 HEAD        → 已同步，禁止重复补推
  ahead     远端是本地 HEAD 的祖先  → 本地领先，可推送
  behind    本地 HEAD 是远端祖先    → 远端领先，须先 pull --rebase，禁止 push
  diverged  分叉                    → 须人工处置，禁止 push
  unknown   回读不可达              → 进入 push 循环，耗尽后判「待补推」

用法：
  py -3 tools/push_verify.py --date YYYY-MM-DD
  py -3 tools/push_verify.py --no-push          # 只判定不推送
  GITHUB_TOKEN=... py -3 tools/push_verify.py  # 云端用 token（不落盘、不进日志）
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API = 'https://api.github.com/repos/tianyunsu/ocean-data-daily-report/commits/main'
GIT_OPTS = ['-c', 'http.version=HTTP/1.1', '-c', 'http.sslBackend=openssl']
TOKEN = os.environ.get('GITHUB_TOKEN', '').strip()


def git(args):
    """统一构造 git 命令；token 只通过 http.extraheader 传递，不写入 remote URL / 配置。"""
    cmd = ['git'] + GIT_OPTS
    if TOKEN:
        cmd += ['-c', 'http.extraheader=AUTHORIZATION: bearer ' + TOKEN]
    return subprocess.run(cmd + args, cwd=str(ROOT), capture_output=True,
                          text=True, encoding='utf-8', errors='replace')


def scrub(s):
    return s.replace(TOKEN, '***') if TOKEN else s


def local_head():
    r = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=str(ROOT),
                       capture_output=True, text=True)
    return r.stdout.strip().lower() if r.returncode == 0 else ''


def remote_head():
    """主通道 git ls-remote（实时）；不可达时回退只读 API。返回 (sha, 来源)。"""
    r = git(['ls-remote', 'origin', 'refs/heads/main'])
    if r.returncode == 0 and r.stdout.strip():
        return r.stdout.split()[0].lower(), 'ls-remote'
    try:
        req = urllib.request.Request(API, headers={
            'User-Agent': 'ocean-daily-push-verify/1.0',
            'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(req, timeout=25) as resp:
            d = json.loads(resp.read().decode('utf-8', 'ignore'))
        sha = (d.get('sha') or '').lower()
        if sha:
            return sha, 'api'
    except Exception as e:
        print('  API 回读亦失败: %s' % str(e)[:80])
    return '', ''


def _obj_exists(sha):
    return subprocess.run(['git', 'cat-file', '-e', sha + '^{commit}'],
                          cwd=str(ROOT), capture_output=True).returncode == 0


def _is_ancestor(a, b):
    return subprocess.run(['git', 'merge-base', '--is-ancestor', a, b],
                          cwd=str(ROOT), capture_output=True).returncode == 0


def classify(head, remote):
    if not remote:
        return 'unknown'
    if remote == head:
        return 'synced'
    if not _obj_exists(remote):
        git(['fetch', 'origin', 'main'])
    if _obj_exists(remote):
        if _is_ancestor(head, remote):
            return 'behind'
        if _is_ancestor(remote, head):
            return 'ahead'
        return 'diverged'
    return 'unknown'


def push_once():
    r = git(['push', 'origin', 'main'])
    msg = scrub(((r.stdout or '') + (r.stderr or '')).strip())
    tail = ' | '.join(msg.splitlines()[-3:]) if msg else '(无输出)'
    print('  push exit=%d  %s' % (r.returncode, tail[:220]))
    return r.returncode


def confirm_sync(head, tries=3, delay=5):
    """推送后的独立复核：回读通道可能有缓存 / 代理滞后。

    2026-12-06 实证：`push exit=0 5744c39..4dd1dc4` 已成功，但紧随其后的
    API 回读仍返回旧 sha，导致误判「真实推送失败」。下结论前必须再等几秒、
    独立回读若干次；直接以第一次回读为准会给出假阴性。
    """
    last = 'unknown'
    for i in range(tries):
        time.sleep(delay)
        remote, src = remote_head()
        last = classify(head, remote)
        print('  最终复核 %d/%d  %s → %s (%s)' % (
            i + 1, tries, remote[:12] if remote else '不可达', last,
            src or '无通道'))
        if last in ('synced', 'behind', 'diverged'):
            return last
    return last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', default='')
    ap.add_argument('--no-push', action='store_true')
    ap.add_argument('--retries', type=int, default=3)
    a = ap.parse_args()

    head = local_head()
    print('本地 HEAD  %s' % head[:12])
    remote, src = remote_head()
    print('远端 HEAD  %s  (%s)' % (remote[:12] if remote else '(不可达)',
                                  src or '无通道'))
    state = classify(head, remote)
    print('同步状态  %s' % state)

    if state == 'synced':
        print('结论：远端与本地一致，无需推送（禁止重复补推）')
        return 0
    if state in ('behind', 'diverged'):
        print('结论：远端领先或已分叉，**禁止 push**（会被 non-fast-forward 拒绝）。')
        print('      先执行 git pull --rebase origin main，再重跑本脚本。')
        print('      另一台机器执行前也必须先 git pull，否则跨机器去重基准会落后一期。')
        return 2
    if a.no_push:
        print('结论：--no-push，仅提交未推送，待网络恢复后补推')
        return 0

    for k in range(1, a.retries + 1):
        print('推送尝试 %d/%d' % (k, a.retries))
        push_once()
        time.sleep(2)
        remote, src = remote_head()
        state = classify(head, remote)
        print('  回读 %s → %s' % (remote[:12] if remote else '不可达', state))
        if state == 'synced':
            print('结论：推送成功，sha 回读与本地 HEAD 一致')
            return 0
        if state in ('behind', 'diverged'):
            print('结论：推送期间远端被其他机器更新，请先 git pull --rebase，禁止强推')
            return 2

    final = confirm_sync(head)
    if final == 'synced':
        print('结论：推送成功（首次回读通道滞后，最终复核 sha 与本地 HEAD 一致）')
        return 0
    if final in ('behind', 'diverged'):
        print('结论：推送期间远端被其他机器更新，请先 git pull --rebase，禁止强推')
        return 2
    print('结论：真实推送失败（非单通道误判，最终复核仍未同步）。'
          '本地提交已保住，待 github.com 恢复后重跑本脚本。')
    print('      另一台机器执行前必须先 git pull，否则跨机器去重基准会落后一期。')
    return 1


if __name__ == '__main__':
    sys.exit(main())
