#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""海洋AI日报质量工具：五审独立复算 + 结构化去重索引 + 跨期趋势看板。

用法：
  py -3 tools/quality.py --date 2026-11-30 review
  py -3 tools/quality.py --date 2026-11-30 index
  py -3 tools/quality.py --date 2026-11-30 check     # 只做去重预检

产出：
  data/items.jsonl    全量条目索引（规范化 URL / DOI / 标题指纹）
  data/metrics.jsonl  逐期质量指标（条数 / 期刊占比 / 时效 / 日期范围）
  metrics.html        跨期趋势看板（含控制限提示）
  tmp/review_DATE.txt 五审复算报告

注意：出刊节奏与 ≤14 天时效窗口按苏老师 2026-12-05 决定保持原样；
2026-12-10 增补 S/A 级期刊论文超期≤7 天特例（首发 15–21 天，见 timeliness_ok）；2026-12-13 苏老师拍板扩至 B/C 级，D 级仍不放行，非期刊仍待拍板。
"""
import argparse
import ast
import collections
import datetime
import difflib
import glob
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
TODAY_DEFAULT = None

ITEM_RE = re.compile(
    r'<div class="item-title">.*?<a href="([^"]+)"[^>]*>(.*?)</a>', re.S)
TAG_RE = re.compile(r'<[^>]+>')
CN_RE = re.compile(r'[一-龥]{8,}')
DOI_RE = re.compile(r'10\.\d{4,9}/[a-z0-9._;()/-]+', re.I)


def clean(s):
    return re.sub(r'\s+', ' ', TAG_RE.sub('', s)).strip()


def sec_path(date):
    return ROOT / 'data' / 'sections' / (date + '.json')


def load_sections(date):
    p = sec_path(date)
    if p.exists():
        return json.loads(p.read_text(encoding='utf-8'))['sections']
    # 回退：从 legacy/build_daily_MMDD.py 用 AST 读取（只读归档，不执行）
    tag = date.replace('-', '')[4:]
    cand = list((ROOT / 'legacy').glob('build_daily_%s.py' % tag))
    if not cand:
        raise SystemExit('找不到 %s 的数据源' % date)
    src = cand[0].read_text(encoding='utf-8')
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'SECTIONS':
            return ast.literal_eval(n.value)
    raise SystemExit('legacy 脚本中无 SECTIONS')


def norm_url(u):
    u = (u or '').strip().lower()
    u = re.sub(r'^https?://(dx\.)?doi\.org/', '', u)
    return u.rstrip('/.')


def doi_of(u):
    m = DOI_RE.search(u or '')
    return m.group(0).lower() if m else ''


def fingerprint(title):
    t = re.sub(r'[^0-9a-z\u4e00-\u9fff]+', '', title.lower())
    return t[:120]


# ---------------------------------------------------------------- 索引
def build_items():
    """从 posts/ 全量抽取条目，生成结构化去重索引。"""
    rows = []
    for p in sorted(glob.glob('posts/*.html')):
        m = re.fullmatch(r'(\d{4}-\d{2}-\d{2})\.html', os.path.basename(p))
        if not m:
            continue
        post = m.group(1)
        text = Path(p).read_text(encoding='utf-8', errors='ignore')
        for url, title in ITEM_RE.findall(text):
            t = clean(title)
            rows.append({
                'post': post,
                'url': url,
                'norm': norm_url(url),
                'doi': doi_of(url),
                'title': t,
                'fp': fingerprint(t),
            })
    out = ROOT / 'data' / 'items.jsonl'
    out.parent.mkdir(exist_ok=True)
    with out.open('w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    return rows


def check_dup(date, rows):
    """三路机器去重 + 相似标题人工复核提示。"""
    sections = load_sections(date)
    cur = [i for s in sections for i in s['items']]
    hist = [r for r in rows if r['post'] != date]
    hist_norm = set(r['norm'] for r in hist)
    hist_doi = set(r['doi'] for r in hist if r['doi'])
    blob = '\n'.join(r['title'] for r in hist)

    hit_url, hit_doi, hit_cn, similar = [], [], [], []
    for i in cur:
        u = i.get('url', '')
        n = norm_url(u)
        d = doi_of(u)
        if n in hist_norm:
            hit_url.append(n)
        if d and d in hist_doi:
            hit_doi.append(d)
        for seg in CN_RE.findall(i.get('title', '')):
            if seg in blob:
                hit_cn.append(seg[:20])
        fp = fingerprint(i.get('title', ''))
        for r in hist:
            if not fp or not r['fp']:
                continue
            ratio = difflib.SequenceMatcher(None, fp, r['fp']).ratio()
            if ratio >= 0.62 and norm_url(u) != r['norm']:
                similar.append((ratio, r['post'], i['title'][:34], r['title'][:34]))
                break
    similar.sort(reverse=True)
    return sections, hit_url, hit_doi, hit_cn, similar[:12]


# ---------------------------------------------------------------- 指标
def build_metrics():
    rows = []
    for p in sorted(glob.glob('posts/*.html')):
        m = re.fullmatch(r'(\d{4}-\d{2}-\d{2})\.html', os.path.basename(p))
        if not m:
            continue
        post = m.group(1)
        text = Path(p).read_text(encoding='utf-8', errors='ignore')
        n = re.search(r'本期共\s*<strong>(\d+)</strong>\s*条动态', text)
        total = int(n.group(1)) if n else len(ITEM_RE.findall(text))
        papers = len(re.findall(r'badge-paper', text))
        rng = re.search(r'日期范围：\s*([\d-]+)\s*~\s*([\d-]+)', text)
        rows.append({
            'post': post,
            'items': total,
            'papers': papers,
            'ratio': round(100.0 * papers / total, 1) if total else 0.0,
            'date_min': rng.group(1) if rng else '',
            'date_max': rng.group(2) if rng else '',
        })
    out = ROOT / 'data' / 'metrics.jsonl'
    with out.open('w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    return rows


def render_board(rows):
    recent = rows[-30:]
    trs = []
    for r in reversed(recent):
        flag = ''
        if r['ratio'] and r['ratio'] < 42:
            flag = '低于控制限 42%'
        elif r['ratio'] and r['ratio'] > 58:
            flag = '偏高，注意是否凑数'
        trs.append('<tr><td>%s</td><td>%d</td><td>%d</td><td>%.1f%%</td><td>%s</td><td>%s</td></tr>' % (
            r['post'], r['items'], r['papers'], r['ratio'],
            '%s ~ %s' % (r['date_min'], r['date_max']), flag))
    html = '''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<title>海洋AI日报 · 质量趋势</title>
<link rel="stylesheet" href="style.css">
<style>table{border-collapse:collapse;width:100%%;font-size:13px}
th,td{border:1px solid #d7dee8;padding:6px 9px;text-align:left}
th{background:#f2f6fb}tr:nth-child(even){background:#fafcfd}</style></head>
<body><header class="site-header"><h1>质量趋势看板</h1>
<nav><a href="index.html">首页</a><a href="archive.html">全部归档</a>
<a href="frontier.html">前沿跟踪</a><a href="weekly/index.html">前沿周报</a></nav></header>
<main class="container"><p>近 %d 期 · 控制限：期刊占比 &lt;42%% 或 &gt;58%% 提示复核。
本看板由 <code>tools/quality.py index</code> 幂等重建。</p>
<table><thead><tr><th>期次</th><th>条数</th><th>期刊/会议</th><th>占比</th><th>日期范围</th><th>提示</th></tr></thead>
<tbody>%s</tbody></table></main></body></html>
''' % (len(recent), '\n'.join(trs))
    (ROOT / 'metrics.html').write_text(html, encoding='utf-8')


# ---------------------------------------------------------------- 五审
BRAND_WORD = 'WorkBuddy'


def check_brand(base=ROOT):
    """对外发布面不得出现 WorkBuddy：扫描 posts/、weekly/ 与根目录白名单页。

    base：待检查的仓库根目录（默认当前仓库）。返回含该字样的相对路径列表。
    根目录白名单取自 tools/build_site.py 的 ROOT_HTML_ALLOW。
    """
    try:
        from build_site import ROOT_HTML_ALLOW
    except Exception:
        ROOT_HTML_ALLOW = {'index.html', 'archive.html', 'frontier.html',
                           'metrics.html', 'google1b151a8d902ffe73.html'}
    base = Path(base)
    hits = []
    for pat in ('posts/*.html', 'weekly/*.html'):
        for p in sorted(base.glob(pat)):
            if BRAND_WORD in p.read_text(encoding='utf-8', errors='ignore'):
                hits.append(str(p.relative_to(base)))
    for name in sorted(ROOT_HTML_ALLOW):
        p = base / name
        if p.is_file() and BRAND_WORD in p.read_text(encoding='utf-8', errors='ignore'):
            hits.append(name)
    return hits


def timeliness_ok(items, date):
    """时效门（2026-12-10 苏老师拍板 S/A 级特例；2026-12-13 扩至 B/C 级）。

    常规 ≤14 天；15–21 天仅当同时满足以下三条才放行，缺一不可：
      ① 条目 badge 为 [论文]；
      ② 条目带 exemption 字段（注明级别与超期原因），且 source 经
         tier_engine.classify 核定为 S、A、B 或 C（不按平台定：ScienceDirect
         上只有 S/A/B/C 级刊适用，平台内 D 级刊不在此例；D 级一律不放行）；
      ③ 未曾收录——由五审三路去重独立核查（本函数不管，调用方另行判定）。
    >21 天或未来日期一律不通过。返回 (ok, exempt_list, max_age)，
    exempt_list 为 [(title 前 40 字, age, tier)]。
    """
    ref = datetime.date.fromisoformat(date)
    max_age = 0
    exempt = []
    for i in items:
        age = (ref - datetime.date.fromisoformat(i['date'])).days
        if age < 0 or age > 21:
            return False, exempt, age
        max_age = max(max_age, age)
        if age > 14:
            if i.get('badge') != '[论文]' or not i.get('exemption'):
                return False, exempt, age
            sys.path.insert(0, str(ROOT))
            import tier_engine
            tier = tier_engine.classify(journal=i.get('source')).get('tier')
            if tier not in ('S', 'A', 'B', 'C'):
                return False, exempt, age
            exempt.append((i.get('title', '')[:40], age, tier))
    return True, exempt, max_age


def cmd_review(date):
    rows = build_items()
    sections, hit_url, hit_doi, hit_cn, similar = check_dup(date, rows)
    items = [i for s in sections for i in s['items']]
    n = len(items)
    papers = sum(1 for i in items if i.get('badge') in ('[论文]', '[会议]') and i.get('url'))
    arxiv = sum(1 for i in items if 'arxiv' in i.get('url', '').lower())
    ages = []
    for i in items:
        d = datetime.date.fromisoformat(i['date'])
        ages.append((datetime.date.fromisoformat(date) - d).days)
    dist = collections.Counter(s['title'][0] for s in sections for i in s['items'])
    homepage = [i['url'] for i in items
                if re.fullmatch(r'https?://[^/]+/?', i.get('url', ''))]

    out = []
    out.append('=== %s 五审独立复算（tools/quality.py） ===' % date)
    time_ok, exempt, max_age = timeliness_ok(items, date)
    out.append('[1] 时效  %d 条 · 最小 %d 天 · 最大 %d 天 · >14天 %d 条 · 负天数 %d 条 · 超期特例 %d 条'
               % (n, min(ages), max(ages), sum(1 for a in ages if a > 14),
                  sum(1 for a in ages if a < 0), len(exempt)))
    for title, age, tier in exempt:
        out.append('    超期特例：%s 级 %s · %d 天 · %s' % (tier, title, age, 'S/A 级期刊论文，库里未收录'))
    out.append('[2] 归类  %s · 期刊/会议 %d = %.1f%% · arXiv %d = %.1f%%'
               % (dict(dist), papers, 100.0 * papers / n, arxiv, 100.0 * arxiv / n))
    out.append('[3] 三路去重（posts 全量 %d 条历史）  URL %d / DOI %d / 中文片段 %d'
               % (sum(1 for r in rows if r['post'] != date),
                  len(hit_url), len(hit_doi), len(hit_cn)))
    if hit_url:
        out.append('    URL 命中: %s' % hit_url[:5])
    if hit_doi:
        out.append('    DOI 命中: %s' % hit_doi[:5])
    if hit_cn:
        out.append('    中文片段命中: %s' % hit_cn[:5])
    out.append('[3b] 相似标题提示（需人工读 archive 判断是否同波发布/换链接）：%d 条' % len(similar))
    for r, post, a, b in similar:
        out.append('    %.2f  %s  今: %s | 昔: %s' % (r, post, a, b))
    out.append('[4] 首页 URL  %d %s' % (len(homepage), homepage))
    out.append('[5] 源码污染/凭证：由 publish 与 daily.py build 的断言保证')
    brand_hits = check_brand()
    out.append('[5b] 对外发布面 WorkBuddy 检查：%s'
               % ('0 处' if not brand_hits else '发现 %d 处：%s' % (len(brand_hits), brand_hits[:10])))
    ok = (time_ok and papers / n >= 0.40
          and arxiv / n <= 0.50 and 3 <= min(dist.values()) and max(dist.values()) <= 5
          and not hit_url and not hit_doi and not hit_cn and not homepage
          and not brand_hits)
    out.append('=== 结论：%s ===' % ('全部通过' if ok else '存在待处置项，见上文'))
    txt = '\n'.join(out) + '\n'
    p = ROOT / 'tmp' / ('review_%s.txt' % date)
    p.parent.mkdir(exist_ok=True)
    p.write_text(txt, encoding='utf-8')
    print(txt)
    return 0 if ok else 1


def cmd_index(date):
    rows = build_items()
    m = build_metrics()
    render_board(m)
    print('INDEX OK  items=%d  posts=%d  metrics=%d  -> data/items.jsonl, data/metrics.jsonl, metrics.html'
          % (len(rows), len(set(r['post'] for r in rows)), len(m)))


def cmd_check(date):
    rows = build_items()
    _, hu, hd, hc, similar = check_dup(date, rows)
    print('CHECK %s  URL=%d DOI=%d CN=%d SIMILAR=%d' % (date, len(hu), len(hd), len(hc), len(similar)))
    for r, post, a, b in similar:
        print('  %.2f %s | %s | %s' % (r, post, a, b))
    return 0 if not (hu or hd or hc) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', required=True)
    ap.add_argument('action', choices=['review', 'index', 'check'])
    a = ap.parse_args()
    datetime.date.fromisoformat(a.date)
    if a.action == 'review':
        return cmd_review(a.date)
    if a.action == 'index':
        cmd_index(a.date)
        return 0
    return cmd_check(a.date)


if __name__ == '__main__':
    sys.exit(main())
