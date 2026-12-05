#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推送闭环：push + 只读 API 回读 sha 比对，把 11-24 / 11-30 的人工判据固化为代码。

判据（写入 RUNBOOK）：
  * push 报 EOF / 502 / Empty reply 不等于失败 —— 可能已成功、仅回读通道被阻断。
  * 也可能确实失败 —— 用只读 GET api.github.com/.../commits/main 回读远端 sha
    与本地 HEAD 比对，一致即已同步，禁止重复补推。
  * 回读通道不通而 push 也报错时，保留本地提交并在输出中明确「待补推」。

用法：py -3 tools/push_verify.py [--date YYYY-MM-DD] [--no-push]
"""
import argparse
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API = 'https://api.github.com/repos/tianyunsu/ocean-data-daily-report/commits/main'
GIT_OPTS = ['-c', 'http.version=HTTP/1.1', '-c', 'http.sslBackend=openssl']


def local_head():
    r = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=str(ROOT),
                       capture_output=True, text=True)
    return r.stdout.strip().lower() if r.returncode == 0 else ''


def remote_head():
    """回读远端 sha：优先只读 API；API 限流 / 不可达时回退 git ls-remote。

    两种通道都是只读，且都不以 push 命令自身的返回值下结论
    （11-24 单通道误判 / 11-30 真实失败的共同教训）。
    """
    try:
        req = urllib.request.Request(API, headers={
            'User-Agent': 'ocean-daily-push-verify/1.0',
            'Accept': 'application/vnd.github+json'})
        with urllib.request.urlopen(req, timeout=25) as resp:
            d = json.loads(resp.read().decode('utf-8', 'ignore'))
        sha = (d.get('sha') or '').lower()
        if sha:
            return sha
        print('  API 返回空 sha，改用 git ls-remote')
    except Exception as e:
        print('  API 回读失败（%s），改用 git ls-remote' % str(e)[:80])

    r = subprocess.run(['git'] + GIT_OPTS +
                       ['ls-remote', 'origin', 'refs/heads/main'],
                       cwd=str(ROOT), capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    if r.returncode == 0 and r.stdout.strip():
        return r.stdout.split()[0].lower()
    print('  git ls-remote 亦不可达: %s' % (r.stderr or '').strip()[:120])
    return ''


def push_once():
    r = subprocess.run(['git'] + GIT_OPTS + ['push', 'origin', 'main'],
                       cwd=str(ROOT), capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    msg = ((r.stdout or '') + (r.stderr or '')).strip().splitlines()
    tail = ' | '.join(msg[-3:]) if msg else '(无输出)'
    print('  push exit=%d  %s' % (r.returncode, tail[:220]))
    return r.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', default='')
    ap.add_argument('--no-push', action='store_true')
    ap.add_argument('--retries', type=int, default=3)
    a = ap.parse_args()

    head = local_head()
    print('本地 HEAD  %s' % head[:12])
    remote = remote_head()
    print('远端 HEAD  %s' % (remote[:12] if remote else '(不可达)'))

    if remote and remote.startswith(head[:12]):
        print('结论：远端与本地一致，无需推送（禁止重复补推）')
        return 0

    if a.no_push:
        print('结论：--no-push，仅提交未推送，待网络恢复后补推')
        return 0

    for k in range(1, a.retries + 1):
        print('推送尝试 %d/%d' % (k, a.retries))
        push_once()
        time.sleep(2)
        remote = remote_head()
        if remote and remote.startswith(head[:12]):
            print('结论：推送成功，API 回读 sha 与本地 HEAD 一致')
            return 0
        print('  回读仍落后（远端 %s）' % (remote[:12] if remote else '不可达'))

    print('结论：真实推送失败（非单通道误判）。本地提交已保住，待 github.com 恢复后重跑本脚本。')
    print('      另一台机器执行前必须先 git pull，否则跨机器去重基准会落后一期。')
    return 1


if __name__ == '__main__':
    sys.exit(main())
