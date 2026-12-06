#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建 GitHub Pages 白名单发布目录 _site/（CI 与本地共用）。

背景（2026-12-05 工程化改造）：
    旧 workflow 用 publish_dir: . + exclude_assets 黑名单，实测无效——
    gh-pages 上累计公开了 1588 个文件，含 .workbuddy/memory/*.md 记忆、
    309 个 .py、22 个 .jsonl、node_modules 353 个文件、_feishu_auth.py 等。
    黑名单永远追不上新增文件类型，改为「白名单重建」。

白名单（只有这些会被发布到公开站点）：
    * 根级 HTML：**显式白名单 ROOT_HTML_ALLOW**（5 个页面，P2-1 收紧）
    * 根级资产：*.css / *.xml / robots.txt / .nojekyll
    * posts/   下全部 *.html（91 期日报）
    * weekly/  下全部 *.html（周报页面；.json / .md 不发布）
    * supplement/ 下全部 *.html（从当前 gh-pages 稀疏检出后保留，排除隐藏目录）
    * 幂等注入「补充日报」导航链接（仅在 supplement/index.html 存在时）

P2-1（2026-12-06）：旧 `*.html` 通配把 21 个历史抓取页 / 中间产物一并公开
（共 6.63 MB，其中 wx_article_1/2.html 占 82.7%）。sitemap.xml 与 index.html
对这 16 个页面均 0 处引用，停发不产生站内死链。改为显式白名单 + 1 MB 单文件护栏，
并保留 Google 站点验证文件（删掉会失去 Search Console 所有权）。
仓库文件**不删除**，只停止发布，便于一行回退与历史取证。

用法：
    py -3 tools/build_site.py --out _site --preserve _ghp
    py -3 tools/build_site.py --out _site --verify-only
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ROOT_EXACT = {'.nojekyll', 'robots.txt', 'sitemap.xml', 'BingSiteAuth.xml'}
# 根级 HTML 显式白名单：站点功能页 + 搜索引擎所有权验证文件。
# 新增页面必须在此登记，否则不会发布 —— 防止历史抓取页再次被通配带上线。
ROOT_HTML_ALLOW = {
    'index.html', 'archive.html', 'frontier.html', 'metrics.html',
    'google1b151a8d902ffe73.html',
}
ROOT_SUFFIX = ('.css', '.xml')
MAX_ROOT_BYTES = 1_048_576  # 1 MB：根级单文件护栏，拦截误放的大体积抓取页
SITE_DIRS = ('posts', 'weekly')
SENSITIVE_SUFFIX = ('.py', '.js', '.ts', '.json', '.jsonl', '.md', '.log',
                    '.env', '.bat', '.ps1', '.vbs', '.ppt', '.pptx', '.db', '.cfg', '.ini')

SUP_LINK = ('<a href="supplement/" style="margin-left:16px;color:#ff9800;'
            'font-weight:bold;border:1px solid #ff9800;padding:2px 10px;'
            'border-radius:4px;" title="查看补充日报">⇄ 补充日报</a>')
ARCHIVE_LINK_RE = re.compile(r'(<a href="archive\.html"[^>]*>全部归档</a>)')


def _copy_html_tree(src, dst):
    """只复制 *.html，跳过隐藏目录 / node_modules，保留相对结构。"""
    n = 0
    if not src.exists():
        return n
    for p in sorted(src.rglob('*.html')):
        rel = p.relative_to(src)
        if any(part.startswith('.') or part in ('node_modules', '__pycache__')
               for part in rel.parts):
            continue
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, target)
        n += 1
    return n


def build(out, preserve=None):
    out = Path(out)
    if not out.is_absolute():
        out = ROOT / out
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    counts = {}

    # 1) 根级白名单文件（只取根级，不递归）
    n = 0
    for p in sorted(ROOT.iterdir()):
        if not p.is_file():
            continue
        allowed = (p.name in ROOT_EXACT or p.name in ROOT_HTML_ALLOW
                   or p.name.endswith(ROOT_SUFFIX))
        if not allowed:
            continue
        size = p.stat().st_size
        if size > MAX_ROOT_BYTES:
            raise SystemExit('根级白名单文件超过 1 MB 护栏：%s (%d B)，'
                             '疑似历史抓取页误入根目录' % (p.name, size))
        shutil.copy2(p, out / p.name)
        n += 1
    (out / '.nojekyll').write_text('', encoding='utf-8')
    counts['root'] = n

    # 2) 日报 / 周报页面
    for d in SITE_DIRS:
        counts[d] = _copy_html_tree(ROOT / d, out / d)

    # 3) 补充日报子站（main 里没有，来自 gh-pages 稀疏检出或本地目录）
    sup_src = None
    if preserve:
        cand = Path(preserve)
        if not cand.is_absolute():
            cand = ROOT / cand
        if (cand / 'supplement').is_dir():
            sup_src = cand / 'supplement'
    if sup_src is None and (ROOT / 'supplement').is_dir():
        sup_src = ROOT / 'supplement'
    if sup_src:
        counts['supplement'] = _copy_html_tree(sup_src, out / 'supplement')
        # 子站页面可能用相对 style.css，补一份
        if (out / 'style.css').exists() and (out / 'supplement').is_dir():
            shutil.copy2(out / 'style.css', out / 'supplement' / 'style.css')
    else:
        counts['supplement'] = 0

    # 4) 幂等注入「补充日报」导航链接
    if (out / 'supplement' / 'index.html').exists():
        for name in ('index.html', 'archive.html'):
            f = out / name
            if not f.exists():
                continue
            text = f.read_text(encoding='utf-8')
            if 'href="supplement/"' in text:
                continue
            text, k = ARCHIVE_LINK_RE.subn(r'\1\n      ' + SUP_LINK, text, count=1)
            if k:
                f.write_text(text, encoding='utf-8')
        counts['supplement_link'] = 'INJECTED'
    else:
        counts['supplement_link'] = 'SKIP(no supplement/index.html)'

    return out, counts


def verify(out):
    """终检：_site 中不得出现任何源码 / 数据 / 记忆 / 凭证文件。"""
    out = Path(out)
    if not out.is_absolute():
        out = ROOT / out
    bad = [p.relative_to(out).as_posix() for p in out.rglob('*')
           if p.is_file() and p.suffix.lower() in SENSITIVE_SUFFIX
           and p.name != 'robots.txt']
    hidden = [p.relative_to(out).as_posix() for p in out.rglob('*')
              if p.is_file() and any(part.startswith('.') and part != '.nojekyll'
                                     for part in p.relative_to(out).parts)]
    bad += hidden
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='_site')
    ap.add_argument('--preserve', default='', help='稀疏检出的旧 gh-pages 目录（含 supplement/）')
    ap.add_argument('--verify-only', action='store_true')
    a = ap.parse_args()

    if not a.verify_only:
        out, counts = build(a.out, a.preserve or None)
        print('BUILD_SITE  %s' % out)
        for k, v in counts.items():
            print('  %-18s %s' % (k, v))
    bad = verify(a.out)
    if bad:
        print('VERIFY FAIL  白名单目录含 %d 个敏感文件：' % len(bad))
        for p in bad[:15]:
            print('   ', p)
        return 1
    print('VERIFY OK  白名单目录无源码 / 数据 / 记忆 / 凭证文件')
    return 0


if __name__ == '__main__':
    sys.exit(main())
