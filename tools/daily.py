#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""海洋AI日报统一 CLI。

取代「每期复制 build_daily_MMDD.py / gen_html_MMDD.py / publish_MMDD.py」的做法。
数据源统一为 data/sections/YYYY-MM-DD.json；HTML 模板统一为 tools/_template_gen_html.py。
历史按期脚本已冻结在 legacy/（只读归档，不可执行）。

用法（在仓库根目录执行）：
  py -3 tools/daily.py init    --date 2026-12-05
  py -3 tools/daily.py build   --date 2026-12-05
  py -3 tools/daily.py render  --date 2026-12-05
  py -3 tools/daily.py publish --date 2026-12-05
  py -3 tools/daily.py review  --date 2026-12-05
  py -3 tools/daily.py index   --date 2026-12-05
  py -3 tools/daily.py finish  --date 2026-12-05
  py -3 tools/daily.py run     --date 2026-12-05

设计要点：
  1. publish 幂等：重跑不会重复插入卡片，无需 git checkout 回滚。
  2. build 用 AST 定位 SECTIONS 赋值区间，禁用跨节正则（11-05 事故）。
  3. finish 把「执行完成即提交更新」固化为流程，并回读远端 sha 校验。
  4. 出刊节奏与 ≤14 天时效窗口按苏老师 2026-12-05 决定保持原样，不在此改动。
"""
import argparse
import ast
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEEKDAYS = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
TAGS = ['海洋AI', '数字孪生', '可视化', '数据质量', '数据处理',
        '数据共享', '开放航次', '数据中心', '工具资源']

os.chdir(ROOT)


def sec_path(date):
    return ROOT / 'data' / 'sections' / (date + '.json')


def load_sections(date):
    p = sec_path(date)
    if not p.exists():
        raise SystemExit('缺少数据源 %s，请先运行: py -3 tools/daily.py init --date %s' % (p, date))
    data = json.loads(p.read_text(encoding='utf-8'))
    sections = data['sections']
    assert len(sections) == 9, '必须 9 个方向'
    return sections


def date_parts(date):
    dt = datetime.date.fromisoformat(date)
    return dt, '%d年%d月%d日' % (dt.year, dt.month, dt.day), WEEKDAYS[dt.weekday()]


D_TIER_DAILY_CAP = 2            # D 级（预警/受限）每日入选上限，与 screen.py 同名常量保持一致
D_QUOTA_EFFECTIVE = '2026-12-07'  # 苏老师 2026-12-06 拍板次日生效，历史期豁免


def _publisher_hint(url):
    """由 URL/DOI 推导出版集团提示，供 tier_engine 集团规则判定。"""
    u = (url or '').lower()
    if '10.3390/' in u or 'mdpi.com' in u:
        return 'MDPI'
    if 'hindawi.com' in u:
        return 'Hindawi'
    if 'frontiersin.org' in u:
        return 'Frontiers'
    return None


def count_d_items(sections):
    """统计本期入选条目（有 URL 者）中 D 级条数。

    判定走 tier_engine.classify(source, publisher_hint)：登记表命中优先，
    未命中时按出版集团规则（MDPI/Hindawi=D）兜底。
    """
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    import tier_engine
    n = 0
    for s in sections:
        for i in s['items']:
            if not i.get('url'):
                continue
            r = tier_engine.classify(i.get('source') or '', _publisher_hint(i.get('url')))
            if r['tier'] == 'D':
                n += 1
    return n


def summary(sections, date=None):
    items = [i for s in sections for i in s['items']]
    n = len(items)
    papers = sum(1 for i in items if i.get('badge') in ('[论文]', '[会议]') and i.get('url'))
    assert 27 <= n <= 45, '条目数 %d 不在 27-45' % n
    assert all(3 <= len(s['items']) <= 5 for s in sections), '方向条数不在 3-5'
    assert papers / n >= 0.40, '期刊占比不足 40%%（%.1f%%）' % (100.0 * papers / n)
    if date is None or date >= D_QUOTA_EFFECTIVE:
        d = count_d_items(sections)
        assert d <= D_TIER_DAILY_CAP, 'D 级条数 %d 超过每日上限 %d' % (d, D_TIER_DAILY_CAP)
    return n, papers


# ---------------------------------------------------------------- build
def cmd_build(date, sections):
    """把 SECTIONS 注入 feishu_write_doc.py（AST 定位赋值区间）。"""
    n, papers = summary(sections, date)
    path = ROOT / 'feishu_write_doc.py'
    content = path.read_text(encoding='utf-8')
    tree = ast.parse(content)
    span = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                getattr(t, 'id', '') == 'SECTIONS' for t in node.targets):
            span = (node.lineno, node.end_lineno)
            break
    if not span:
        raise SystemExit('feishu_write_doc.py 中未找到 SECTIONS 赋值')
    lines = content.splitlines(keepends=True)
    new_repr = repr(sections).replace('\\x27', "'")
    lines[span[0] - 1:span[1]] = ['SECTIONS = ' + new_repr + '\n']
    path.write_text(''.join(lines), encoding='utf-8')
    print('BUILD OK  %s  items=%d papers=%d %.1f%%' % (date, n, papers, 100.0 * papers / n))


# ---------------------------------------------------------------- render
def cmd_render(date, sections):
    dt, date_cn, weekday = date_parts(date)
    tpl = (ROOT / 'tools' / '_template_gen_html.py').read_text(encoding='utf-8')
    script = (tpl.replace('__DATE__', date)
                 .replace('__DATE_CN__', date_cn)
                 .replace('__WEEKDAY__', weekday))
    tmp = ROOT / 'tmp' / ('gen_html_%s.py' % date.replace('-', ''))
    tmp.parent.mkdir(exist_ok=True)
    tmp.write_text(script, encoding='utf-8')
    r = subprocess.run([sys.executable, str(tmp)], cwd=str(ROOT),
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.stdout.strip():
        print(r.stdout.strip())
    if r.returncode:
        raise SystemExit('render 失败:\n' + (r.stderr or '')[:800])
    out = ROOT / 'daily_reports' / ('海洋AI简报_%s.html' % date)
    html = out.read_text(encoding='utf-8')
    assert "'badge':" not in html, 'HTML 存在源码污染'
    assert date_cn in html and weekday in html, '页眉日期/星期与 date 不一致'
    print('RENDER OK  %s  %s B' % (out.name, out.stat().st_size))


# ---------------------------------------------------------------- publish
def _card(date, sections, n, papers):
    parts = []
    for s in sections:
        for i in s['items']:
            if i.get('badge') == '[备注]' or not i.get('url'):
                continue
            parts.append('%s（%s %s）' % (i['title'], i.get('source', ''), i.get('date', '')[5:]))
    excerpt = ('9 个研究方向 · %d 条精选资讯（期刊/会议论文 %d 条，占比 %.1f%%）。'
               % (n, papers, 100.0 * papers / n)) + '；'.join(parts) + '。'
    tags = '\n'.join('                    <span class="tag">%s</span>' % t for t in TAGS)
    dt, date_cn, weekday = date_parts(date)
    return '''    <div class="post-card">
                <div class="post-header">
                    <a href="posts/%s.html" class="post-title">海洋AI技术日报 · %s（%s）</a>
                    <span class="post-date">%s</span>
                </div>
                <p class="post-excerpt">%s</p>
                <div class="post-tags">
%s
                </div>
    </div>


''' % (date, date, weekday, date, excerpt, tags)


def _li(date, sections, n, papers):
    parts = []
    for s in sections:
        for i in s['items']:
            if i.get('badge') == '[备注]' or not i.get('url'):
                continue
            parts.append('%s（%s %s）' % (i['title'], i.get('source', ''), i.get('date', '')[5:]))
    dt, date_cn, weekday = date_parts(date)
    return ('<li><a href="posts/%s.html"><strong>%s</strong></a>（%s） · '
            '9个方向 · %d条动态 · 重点：%s。</li>'
            % (date, date, weekday, n, '；'.join(parts)))


def _dedup_blocks(text, needle, marker):
    """按 marker 切块，同一 needle 只保留第一个块（幂等收敛）。"""
    chunks = re.split(r'(?=%s)' % re.escape(marker), text)
    seen = False
    out = []
    for c in chunks:
        if needle in c:
            if seen:
                continue
            seen = True
        out.append(c)
    return ''.join(out), seen


def cmd_publish(date, sections):
    """幂等发布：复制 posts + index/archive 每期恰好一次。"""
    n, papers = summary(sections, date)
    src = ROOT / 'daily_reports' / ('海洋AI简报_%s.html' % date)
    if not src.exists():
        raise SystemExit('缺少 %s，请先 render' % src)
    dst = ROOT / 'posts' / (date + '.html')
    shutil.copyfile(src, dst)
    print('COPIED -> posts/%s.html' % date)

    needle = 'posts/%s.html' % date

    # --- index.html ---
    ip = ROOT / 'index.html'
    text = ip.read_text(encoding='utf-8')
    assert "'badge':" not in text, 'index.html 存在源码污染，先修复再发布'
    text, _ = _dedup_blocks(text, needle, '<div class="post-card">')
    if needle in text:
        print('INDEX       ALREADY_PRESENT（幂等跳过）')
    else:
        m = re.search(r'<div class="post-card">', text)
        if not m:
            raise SystemExit('index.html 未找到 post-card 锚点')
        text = text[:m.start()] + _card(date, sections, n, papers) + text[m.start():]
        print('INDEX       INSERTED')
    ip.write_text(text, encoding='utf-8')

    # --- archive.html ---
    ap = ROOT / 'archive.html'
    atext = ap.read_text(encoding='utf-8')
    assert "'badge':" not in atext, 'archive.html 存在源码污染，先修复再发布'
    atext, _ = _dedup_blocks(atext, needle, '<li>')
    if needle in atext:
        print('ARCHIVE     ALREADY_PRESENT（幂等跳过）')
    else:
        dt, date_cn, weekday = date_parts(date)
        head = '<h2>📅 %d年%d月</h2>' % (dt.year, dt.month)
        li = _li(date, sections, n, papers)
        if head in atext:
            m = re.search(re.escape(head) + r'[^<]*<ul>', atext)
            if not m:
                raise SystemExit('archive.html 月份标题存在但找不到 <ul>')
            atext = atext[:m.end()] + li + atext[m.end():]
        else:
            m = re.search(r'<h2[^>]*>', atext)
            if not m:
                raise SystemExit('archive.html 未找到 <h2> 锚点')
            block = head + '\n      <ul>' + li + '</ul>\n      '
            atext = atext[:m.start()] + block + atext[m.start():]
        print('ARCHIVE     INSERTED（月份 %d年%d月）' % (dt.year, dt.month))
    ap.write_text(atext, encoding='utf-8')

    # 终检：每期恰好一次
    assert ip.read_text(encoding='utf-8').count(needle) == 1, 'index 卡片数异常'
    assert ap.read_text(encoding='utf-8').count(needle) == 1, 'archive 条目数异常'
    print('PUBLISH OK  %s  items=%d papers=%d %.1f%%' % (date, n, papers, 100.0 * papers / n))


# ---------------------------------------------------------------- 委派子命令
def _delegate(script, date, extra=None):
    cmd = [sys.executable, str(ROOT / 'tools' / script), '--date', date]
    if extra:
        cmd += extra
    r = subprocess.run(cmd, cwd=str(ROOT))
    if r.returncode:
        raise SystemExit('%s 返回 %d' % (script, r.returncode))


def cmd_init(date):
    p = sec_path(date)
    if p.exists():
        print('已存在，未覆盖: %s' % p)
        return
    skeleton = {'date': date, 'sections': [
        {'title': t, 'en': '', 'items': []} for t in [
            '一、海洋人工智能', '二、海洋数字孪生', '三、海洋可视化',
            '四、海洋数据质量', '五、海洋数据处理', '六、数据管理与共享',
            '七、开放航次与科考', '八、海洋数据中心', '九、工具与代码资源']]}
    p.write_text(json.dumps(skeleton, ensure_ascii=False, indent=2), encoding='utf-8')
    print('INIT OK  %s（9 方向空骨架，请填入 3-5 条/方向）' % p)


def cmd_finish(date, sections, do_push=True, message=None):
    """执行完成即提交更新：git add/commit + push + 远端 sha 回读。

    两类提交：
      * 日报提交（默认）→ 必须有当期 sections，且通过 summary() 条数 / 期刊占比硬断言；
      * 工程改造提交（给 --message）→ 允许无当期 sections，用于 skill / 工具 / 记忆类改动，
        不应被「27-45 条 / 期刊 ≥40%」的日报闸门误拦（12-06 补）。
    """
    n, papers = (0, 0) if message else summary(sections, date)
    subprocess.run(['git', 'add', '-A'], cwd=str(ROOT), check=True)
    diff = subprocess.run(['git', 'diff', '--cached', '--name-only'],
                          cwd=str(ROOT), capture_output=True, text=True).stdout.strip()
    if not diff:
        print('FINISH     无改动，跳过提交')
    else:
        msg = message or ('daily(%s): %d items / 9 directions / %d journal papers (%.1f%%) + memory sync' % (
            date, n, papers, 100.0 * papers / n))
        subprocess.run(['git', 'commit', '-m', msg], cwd=str(ROOT), check=True)
        print('FINISH     COMMITTED  %d 个文件' % len(diff.splitlines()))
    if do_push:
        _delegate('push_verify.py', date)


def main():
    ap = argparse.ArgumentParser(description='海洋AI日报统一 CLI')
    ap.add_argument('command', choices=['init', 'build', 'render', 'publish',
                                        'review', 'index', 'finish', 'run'])
    ap.add_argument('--date', required=True, help='YYYY-MM-DD')
    ap.add_argument('--no-push', action='store_true', help='finish 时只提交不推送')
    ap.add_argument('--message', default='', help='finish 时自定义 commit message（工程改造提交用）')
    a = ap.parse_args()
    datetime.date.fromisoformat(a.date)

    if a.command == 'init':
        cmd_init(a.date)
        return
    if a.command == 'finish':
        # 工程改造提交（--message）无需当期 sections；日报提交仍强制加载并校验。
        sections = None if a.message else load_sections(a.date)
        cmd_finish(a.date, sections, not a.no_push, a.message or None)
        return

    sections = load_sections(a.date)
    if a.command == 'build':
        cmd_build(a.date, sections)
    elif a.command == 'render':
        cmd_build(a.date, sections)
        cmd_render(a.date, sections)
    elif a.command == 'publish':
        cmd_publish(a.date, sections)
    elif a.command == 'review':
        _delegate('quality.py', a.date, ['review'])
    elif a.command == 'index':
        _delegate('quality.py', a.date, ['index'])
    elif a.command == 'run':
        cmd_build(a.date, sections)
        cmd_render(a.date, sections)
        cmd_publish(a.date, sections)
        _delegate('quality.py', a.date, ['review'])
        _delegate('quality.py', a.date, ['index'])
        cmd_finish(a.date, sections, not a.no_push)


if __name__ == '__main__':
    main()
