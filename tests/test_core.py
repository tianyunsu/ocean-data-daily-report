#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""核心回归测试（仅标准库，无需 pytest）。

运行：py -3 -m unittest discover -s tests -v
覆盖：AST 抽条目、幂等发布、五审复算、结构化索引、凭证扫描。
"""
import ast
import hashlib
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import daily  # noqa: E402
import quality  # noqa: E402

DATE = '2026-11-30'


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], cwd=str(ROOT),
                          capture_output=True, text=True, encoding='utf-8', errors='replace')


class TestSections(unittest.TestCase):
    def test_json_matches_legacy(self):
        """外置 JSON 与 legacy 数据源的 SECTIONS 必须逐字一致，信息零丢失。"""
        sections = daily.load_sections(DATE)
        src = (ROOT / 'legacy' / 'build_daily_1130.py').read_text(encoding='utf-8')
        legacy = None
        for n in ast.parse(src).body:
            if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'SECTIONS':
                legacy = ast.literal_eval(n.value)
                break
        self.assertEqual(sections, legacy)
        self.assertEqual(sum(len(s['items']) for s in sections), 35)

    def test_quality_gates(self):
        sections = daily.load_sections(DATE)
        n, papers = daily.summary(sections)
        self.assertEqual(n, 35)
        self.assertGreaterEqual(papers / n, 0.40)


class TestIdempotentPublish(unittest.TestCase):
    def test_republish_does_not_change_files(self):
        """重跑 publish 不产生重复卡片，且 index/archive 内容不变。"""
        idx = ROOT / 'index.html'
        arc = ROOT / 'archive.html'
        before = (hashlib.md5(idx.read_bytes()).hexdigest(),
                  hashlib.md5(arc.read_bytes()).hexdigest())
        r = run(ROOT / 'tools' / 'daily.py', 'publish', '--date', DATE)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('ALREADY_PRESENT', r.stdout)
        after = (hashlib.md5(idx.read_bytes()).hexdigest(),
                 hashlib.md5(arc.read_bytes()).hexdigest())
        self.assertEqual(before, after, '幂等发布不应改变 index/archive')
        needle = 'posts/%s.html' % DATE
        self.assertEqual(idx.read_text(encoding='utf-8').count(needle), 1)
        self.assertEqual(arc.read_text(encoding='utf-8').count(needle), 1)


class TestReview(unittest.TestCase):
    def test_review_passes(self):
        r = run(ROOT / 'tools' / 'quality.py', '--date', DATE, 'review')
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-500:])
        self.assertIn('全部通过', r.stdout)

    def test_index_schema(self):
        rows = quality.build_items()
        self.assertGreater(len(rows), 500)
        for row in rows[:50]:
            self.assertIn('norm', row)
            self.assertIn('fp', row)
            self.assertIn('post', row)


class TestSecurity(unittest.TestCase):
    def test_no_hardcoded_credentials(self):
        import re
        pat = re.compile(r'cli_[a-z0-9]{10,}|FEISHU_APP_SECRET\s*=\s*[\'"][^\'"]{8,}', re.I)
        for p in (ROOT / 'tools').glob('*.py'):
            self.assertIsNone(pat.search(p.read_text(encoding='utf-8')), str(p))


class TestBuildSite(unittest.TestCase):
    """公开站点白名单：不得出现源码 / 数据 / 记忆 / 凭证文件。"""

    def test_whitelist_clean(self):
        import build_site
        out, counts = build_site.build(ROOT / 'tmp' / '_site_test')
        self.assertEqual(build_site.verify(out), [])
        self.assertGreaterEqual(counts['posts'], 90)
        self.assertGreaterEqual(counts['weekly'], 9)
        self.assertTrue((out / 'index.html').exists())
        self.assertFalse((out / 'tools' / 'daily.py').exists())

    def test_supplement_link_is_idempotent(self):
        import build_site
        ghp = ROOT / 'tmp' / '_ghp_test' / 'supplement'
        (ghp / 'posts').mkdir(parents=True, exist_ok=True)
        (ghp / 'index.html').write_text('<html>supplement</html>', encoding='utf-8')
        (ghp / 'posts' / '2026-03-23.html').write_text('<html>post</html>', encoding='utf-8')
        out, counts = build_site.build(ROOT / 'tmp' / '_site_supp', ghp.parent)
        self.assertEqual(counts['supplement'], 2)
        self.assertEqual(build_site.verify(out), [])
        for name in ('index.html', 'archive.html'):
            f = out / name
            if f.exists():
                self.assertEqual(f.read_text(encoding='utf-8').count('href="supplement/"'), 1)
        # 再跑一次：链接仍恰好一个（幂等）
        out2, _ = build_site.build(ROOT / 'tmp' / '_site_supp', ghp.parent)
        self.assertEqual((out2 / 'index.html').read_text(encoding='utf-8').count('href="supplement/"'), 1)


class TestNotify(unittest.TestCase):
    def test_disabled_is_not_a_failure(self):
        env = dict(os.environ, OCEAN_CHANNELS='off')
        r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'notify.py'),
                            '--date', DATE, '--dry-run'], cwd=str(ROOT),
                           capture_output=True, text=True, encoding='utf-8',
                           errors='replace', env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('DISABLED', r.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
