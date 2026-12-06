#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""公开仓库凭证门禁：扫描当前工作树，发现明文 Secret 即失败。

背景（2026-12-06 事故复盘）：
  旧 `TestSecurity` 只扫 `tools/*.py`，漏掉根目录 `.bat/.ps1/.txt/.md` 中的
  真实飞书 App Secret（`run_upload_to_feishu.bat`、`set_feishu_env_permanent.ps1`、
  `automation_query_result.txt`）。且该 Secret 自 2026-03-30 起就在 git 历史里，
  删当前文件不能撤销泄露 —— **必须到飞书开放平台轮换**。

本门禁只判断「当前工作树是否还有明文凭证」，防止再次写入；
历史泄露需靠轮换密钥解决，不在本脚本能力范围。

用法：
  py -3 tools/credential_gate.py          # 退出码 0=干净 / 1=命中
  python3 tools/credential_gate.py        # CI（Linux）
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTS = {'.py', '.ps1', '.bat', '.vbs', '.md', '.env', '.json',
        '.yml', '.yaml', '.txt', '.js', '.ts', '.cfg', '.ini'}
# 注意：`.workbuddy` **不可跳过** —— 该目录内 memory / skills 均已入库，
# 12-06 事故复盘中的历史 dump 就藏在项目根与记忆文件里。只排除生成物与 .git。
SKIP_PARTS = {'.git', 'node_modules', 'tmp', '_site', '_ghp',
              '__pycache__', '.pytest_cache'}

PATTERNS = [
    # 赋值型硬编码：SECRET / KEY / PASSWORD / TOKEN 后跟 20+ 位字母数字
    re.compile(r'(?i)(app_?secret|app_?key|password|passwd|access_?token)'
               r'\s*[=:]\s*["\']?[A-Za-z0-9]{20,}'),
    # App ID 与长串 Secret 出现在同一赋值行
    re.compile(r'(?i)cli_[a-z0-9]{14,}\s*[=:]\s*["\']?[A-Za-z0-9]{20,}'),
]

# 已泄露密钥的 SHA-256 指纹（**不存明文**，否则门禁脚本自身就会命中，
# 也避免再次把 secret 写进公开仓库）。轮换后仍保留检测，防止从旧文件复制回来。
KNOWN_LEAK_SHA256 = {
    '6a381b2dcb29d742e65611f07b4d9dd7abe6e767fc407102330df6cf38cc8aa3',
}
TOKEN = re.compile(r'[A-Za-z0-9]{20,}')


def scan():
    bad = []
    for p in ROOT.rglob('*'):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        rel = p.relative_to(ROOT)
        if any(part in SKIP_PARTS or part.startswith('.git') for part in rel.parts):
            continue
        try:
            text = p.read_text(encoding='utf-8', errors='ignore')
        except OSError:
            continue
        hit = None
        for pat in PATTERNS:
            m = pat.search(text)
            if m:
                hit = pat.pattern[:40]
                break
        if not hit:
            for tok in TOKEN.findall(text):
                if hashlib.sha256(tok.encode('ascii')).hexdigest() in KNOWN_LEAK_SHA256:
                    hit = 'known-leaked-secret(sha256)'
                    break
        if hit:
            bad.append('%s :: %s' % (rel.as_posix(), hit))
    return bad


def main():
    bad = scan()
    if bad:
        print('CREDENTIAL GATE FAIL  发现 %d 处疑似明文凭证：' % len(bad))
        for line in bad[:20]:
            print('  ', line)
        print('处置：移除明文、改用环境变量；若该密钥曾入库，须到服务商后台轮换。')
        return 1
    print('CREDENTIAL GATE OK  当前工作树无明文凭证')
    return 0


if __name__ == '__main__':
    sys.exit(main())
