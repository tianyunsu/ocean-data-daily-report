#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""repo-guard CI v0.1.0：检查本次推送 / PR 新增的内容，防止本机信息污染仓库。
由 .github/workflows/repo-guard.yml 调用。仓库根目录可放 .repo-guard-allow
（每行一个路径正则，# 开头为注释），用于豁免路径与体积检查。规则与 repo-guard.ps1 保持一致。"""
import os, re, subprocess, sys

Z = "0" * 40
EMPTY = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
BLOCK_PATH = [r"(^|/)\.env(\.[^/]*)?$", r"(^|/)_feishu_credentials\.env$", r"(^|/)_openalex_key\.txt$",
              r"(^|/)_feishu_auth_local\.py$", r"\.(pem|key|pfx|p12)$", r"(^|/)id_(rsa|ed25519)[^/]*$",
              r"(^|/)(node_modules|__pycache__|\.venv|venv|tmp|_site|_ghp)/", r"\.log$"]
SECRET = [r"gh[pousr]_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{40,}", r"AKIA[0-9A-Z]{16}",
          r"sk-[A-Za-z0-9_-]{24,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"open-apis/bot/v2/hook/[0-9a-f-]{20,}",
          r"(?i)(app_?secret|api_?key|access_?token|client_?secret|password)\s*['\"]?\s*[:=]\s*['\"][A-Za-z0-9_\-+/=]{16,}['\"]",
          r"environ\.get\(\s*['\"][A-Z_]*(KEY|TOKEN|SECRET|PASS)[A-Z_]*['\"]\s*,\s*['\"][A-Za-z0-9_\-]{12,}['\"]"]
PLACEHOLDER = re.compile(r"(?i)x{4,}|your|example|placeholder|dummy|\*{3}")
LOCAL_PATH = re.compile(r"(?i)\b[A-Z]:\\(?:Users|Documents and Settings)\\[^\\\s\"'<>]+")
SELF = {"repo-guard.ps1", ".github/repo_guard_ci.py", ".github/workflows/repo-guard.yml"}
WARN_MB, FAIL_MB = 5, 50
errors = 0


def git(*a):
    r = subprocess.run(["git", "-c", "core.quotepath=false", *a], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout


def emit(kind, msg, f=None):
    global errors
    if kind == "error":
        errors += 1
    print(f"::{kind}{' file=' + f if f else ''}::{msg}")


after = os.environ.get("AFTER") or "HEAD"
before = os.environ.get("BEFORE") or ""
if not before or before == Z or git("cat-file", "-e", before + "^{commit}")[0] != 0:
    rc, out = git("merge-base", after, "origin/" + os.environ.get("DEFAULT_BRANCH", "main"))
    before = out.strip() if rc == 0 and out.strip() else EMPTY

allow = []
if os.path.exists(".repo-guard-allow"):
    allow = [l.strip() for l in open(".repo-guard-allow", encoding="utf-8")
             if l.strip() and not l.startswith("#")]

_, names = git("diff", "--name-only", "--diff-filter=AM", before, after)
for n in filter(None, names.splitlines()):
    if any(re.search(a, n) for a in allow):
        continue
    for p in BLOCK_PATH:
        if re.search(p, n):
            emit("error", f"禁止提交的文件：{n}", n)
            break
    rc, sz = git("cat-file", "-s", f"{after}:{n}")
    if rc == 0 and sz.strip().isdigit():
        mb = int(sz) / 1048576
        if mb >= FAIL_MB:
            emit("error", f"文件过大（{mb:.1f} MB）：{n}", n)
        elif mb >= WARN_MB:
            emit("warning", f"大文件（{mb:.1f} MB）：{n}", n)

_, diff = git("diff", "-U0", "--no-color", before, after)
cur, paths = "", {}
for line in diff.splitlines():
    if line.startswith("+++ b/"):
        cur = line[6:]
        continue
    if not line.startswith("+") or line.startswith("+++") or cur in SELF:
        continue
    for p in SECRET:
        m = re.search(p, line)
        if m and not PLACEHOLDER.search(m.group(0)):
            emit("error", f"疑似密钥：{m.group(0)[:6]}…（已打码）", cur)
    m = LOCAL_PATH.search(line)
    if m:
        paths.setdefault(cur, m.group(0))
for f, p in paths.items():
    emit("warning", f"含本机绝对路径：{p}", f)

if before != EMPTY:
    _, log = git("log", "--format=%h%x09%(trailers:key=Machine,valueonly,separator=)", f"{before}..{after}")
    miss = [l.split("\t")[0] for l in log.splitlines() if l and not l.split("\t", 1)[-1].strip()]
    if miss:
        emit("notice", f"{len(miss)} 个提交缺少 Machine 标记：{', '.join(miss[:10])}")

print(f"repo-guard: {errors} 个错误")
sys.exit(1 if errors else 0)
