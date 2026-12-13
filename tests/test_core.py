#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""核心回归测试（仅标准库，无需 pytest）。

运行：py -3 -m unittest discover -s tests -v
覆盖：AST 抽条目、幂等发布、五审复算、结构化索引、凭证扫描。
"""
import ast
import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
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

    def test_timeliness_exemption(self):
        """2026-12-10 苏老师拍板：S/A 级期刊论文超期≤7 天（首发 15–21 天）、
        库里未收录的，可凭 exemption 标记收录；2026-12-13 扩至 B/C 级；
        缺标记、超 21 天、D 级一律不放行。"""
        base = {'title': 'Characterizing ocean flows with the scattering transform',
                'badge': '[论文]', 'abstract': '', 'source': 'Science Advances',
                'url': 'https://doi.org/10.1126/sciadv.aef3725', 'date': '2026-11-25'}
        ok, _, _ = quality.timeliness_ok([dict(base)], '2026-12-10')
        self.assertFalse(ok, '15 天无 exemption 标记应不通过')
        marked = dict(base, exemption='S级超期1天，库里未收录')
        ok, ex, mx = quality.timeliness_ok([marked], '2026-12-10')
        self.assertTrue(ok, 'S 级带标记 15 天应通过')
        self.assertEqual(len(ex), 1)
        self.assertEqual(ex[0][2], 'S')
        self.assertEqual(mx, 15)
        too_old = dict(marked, date='2026-11-18')
        ok, _, _ = quality.timeliness_ok([too_old], '2026-12-10')
        self.assertFalse(ok, '22 天即使带标记也应不通过')
        mdpi = dict(marked, source='Journal of Marine Science and Engineering')
        ok, _, _ = quality.timeliness_ok([mdpi], '2026-12-10')
        self.assertFalse(ok, 'D 级带标记也应不通过')
        news = dict(marked, badge='[要闻]')
        ok, _, _ = quality.timeliness_ok([news], '2026-12-10')
        self.assertFalse(ok, '非论文 badge 不应享受特例')
        sci_rep = dict(marked, source='Scientific Reports',
                       exemption='B级超期1天，库里未收录')
        ok, ex, _ = quality.timeliness_ok([sci_rep], '2026-12-10')
        self.assertTrue(ok, 'B 级带标记 15 天应通过')
        self.assertEqual(ex[0][2], 'B')
        frontiers = dict(marked, source='Frontiers in Marine Science',
                         exemption='C级超期1天，库里未收录')
        ok, ex, _ = quality.timeliness_ok([frontiers], '2026-12-10')
        self.assertTrue(ok, 'C 级带标记 15 天应通过')
        self.assertEqual(ex[0][2], 'C')

    def test_index_schema(self):
        rows = quality.build_items()
        self.assertGreater(len(rows), 500)
        for row in rows[:50]:
            self.assertIn('norm', row)
            self.assertIn('fp', row)
            self.assertIn('post', row)


class TestSecurity(unittest.TestCase):
    def test_no_hardcoded_credentials(self):
        """全仓凭证门禁（12-06 起）：不再只扫 tools/*.py。"""
        import credential_gate
        self.assertEqual(credential_gate.scan(), [],
                         '工作树发现疑似明文凭证，见 credential_gate.py 输出')

    def test_gate_cli_passes(self):
        r = run(ROOT / 'tools' / 'credential_gate.py')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('CREDENTIAL GATE OK', r.stdout)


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

    def test_root_html_is_explicit_allowlist(self):
        """P2-1：根级只发布 5 个功能/验证页，历史抓取页不得上线。"""
        import build_site
        out, counts = build_site.build(ROOT / 'tmp' / '_site_allow')
        self.assertEqual(counts['root'], 9)  # 5 页面 + 4 资产（robots/css/2 xml）
        self.assertEqual(sorted(p.name for p in out.glob('*.html')),
                         sorted(build_site.ROOT_HTML_ALLOW))
        for name in ('arxiv_ocean_ml.html', 'wx_article_1.html',
                     'wx_article_2.html', 'cmems_news.html', 'argo_news.html'):
            self.assertFalse((out / name).exists(), '%s 不应发布' % name)
        # Google 站点验证文件必须保留，否则失去 Search Console 所有权
        self.assertTrue((out / 'google1b151a8d902ffe73.html').exists())
        self.assertEqual(build_site.verify(out), [])

    def test_root_size_guard(self):
        """P2-1：超过 1 MB 的根级白名单文件必须被护栏拦下。"""
        import build_site
        from unittest import mock
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / 'src'
            src.mkdir()
            (src / 'index.html').write_bytes(b'x' * (build_site.MAX_ROOT_BYTES + 1))
            with mock.patch.object(build_site, 'ROOT', src):
                with self.assertRaises(SystemExit):
                    build_site.build(Path(td) / 'out')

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


class TestFinish(unittest.TestCase):
    """工程改造提交（--message）不应被日报条数 / 期刊占比闸门误拦。"""

    def test_engineering_commit_skips_report_gates(self):
        import daily
        from unittest import mock

        fake = mock.Mock()
        fake.stdout = ''  # 无暂存改动 → 不触发真实 commit
        with mock.patch.object(daily, 'summary') as s, \
             mock.patch.object(daily.subprocess, 'run', return_value=fake), \
             mock.patch.object(daily, '_delegate'):
            with contextlib.redirect_stdout(io.StringIO()):
                daily.cmd_finish('2026-12-06', None, do_push=False, message='chore: engineering')
            s.assert_not_called()

    def test_report_commit_still_runs_gates(self):
        import daily
        from unittest import mock

        fake = mock.Mock()
        fake.stdout = ''
        with mock.patch.object(daily, 'summary', return_value=(35, 18)) as s, \
             mock.patch.object(daily.subprocess, 'run', return_value=fake), \
             mock.patch.object(daily, '_delegate'):
            with contextlib.redirect_stdout(io.StringIO()):
                daily.cmd_finish('2026-11-30', [], do_push=False)
            s.assert_called_once()


class TestPushVerify(unittest.TestCase):
    """P0 回归（12-06）：远端领先不得误判为「待补推」。"""

    def test_five_states(self):
        import push_verify
        from unittest import mock

        head, remote = 'a' * 40, 'b' * 40
        # (local, remote, _is_ancestor 依次返回值, 期望状态, 期望调用次数)
        cases = [
            (head, head, [], 'synced', 0),
            (head, '', [], 'unknown', 0),
            (head, remote, [True], 'behind', 1),
            (head, remote, [False, True], 'ahead', 2),
            (head, remote, [False, False], 'diverged', 2),
        ]
        for h, r, ancestry, expected, calls in cases:
            with self.subTest(expected=expected):
                with mock.patch.object(push_verify, '_obj_exists', return_value=True), \
                     mock.patch.object(push_verify, '_is_ancestor',
                                       side_effect=ancestry) as anc:
                    self.assertEqual(push_verify.classify(h, r), expected)
                    self.assertEqual(anc.call_count, calls)

    def test_confirm_sync_tolerates_stale_readback(self):
        """12-06：push 已成功但首次 API 回读滞后，最终复核应判 synced。"""
        import push_verify
        from unittest import mock
        head, old = 'a' * 40, 'b' * 40
        with mock.patch.object(push_verify, 'time') as t, \
             mock.patch.object(push_verify, 'remote_head',
                               side_effect=[(old, 'api'), (head, 'ls-remote')]), \
             mock.patch.object(push_verify, 'classify',
                               side_effect=['ahead', 'synced']):
            t.sleep.return_value = None
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(push_verify.confirm_sync(head, tries=2, delay=0),
                                 'synced')

    def test_token_is_never_in_remote_url(self):
        """GITHUB_TOKEN 只能走 http.extraheader，不得写入 remote URL。"""
        src = (ROOT / 'tools' / 'push_verify.py').read_text(encoding='utf-8')
        self.assertIn('http.extraheader', src)
        self.assertNotIn('set-url', src)
        self.assertIn('def scrub(', src)


class TestNotify(unittest.TestCase):
    def _run(self, mode):
        env = dict(os.environ)
        if mode is None:
            env.pop('OCEAN_CHANNELS', None)
        else:
            env['OCEAN_CHANNELS'] = mode
        return subprocess.run([sys.executable, str(ROOT / 'tools' / 'notify.py'),
                               '--date', DATE, '--dry-run'], cwd=str(ROOT),
                              capture_output=True, text=True, encoding='utf-8',
                              errors='replace', env=env)

    def test_disabled_is_not_a_failure(self):
        r = self._run('off')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('DISABLED', r.stdout)
        self.assertIn('未委派任何外部调用', r.stdout)

    def test_default_and_auto_are_also_paused(self):
        """全局持久暂停：默认与 auto 都不得因「恰好配了凭证」复活推送。"""
        for mode in (None, 'auto'):
            with self.subTest(mode=mode or 'default'):
                r = self._run(mode)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn('DISABLED', r.stdout)
                self.assertIn('未委派任何外部调用', r.stdout)


class TestDTierQuota(unittest.TestCase):
    """D 级 ≤2 条/日配额（苏老师 2026-12-06 拍板，2026-12-07 起生效）。"""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT))
        import screen  # noqa: E402
        import tier_engine  # noqa: E402
        cls.screen = screen
        cls.tier_engine = tier_engine

    def test_screen_cap_keeps_top_scored_d(self):
        rows = [
            {'tier': 'D', 'score': 59.0, 'title': 'd1'},
            {'tier': 'A', 'score': 58.0, 'title': 'a1'},
            {'tier': 'D', 'score': 57.0, 'title': 'd2'},
            {'tier': 'D', 'score': 56.0, 'title': 'd3'},
        ]
        kept, truncated = self.screen.cap_d_tier(rows, cap=2)
        self.assertEqual([r['title'] for r in kept], ['d1', 'a1', 'd2'])
        self.assertEqual(truncated, 1)
        self.assertEqual(self.screen.D_TIER_DAILY_CAP, daily.D_TIER_DAILY_CAP)

    @staticmethod
    def _sections(d_count):
        """构造满足条数/占比闸门的 9 方向 sections，含 d_count 条 D 级（MDPI）。"""
        sections = []
        d_left = d_count
        for si in range(9):
            items = []
            for ii in range(4):
                if d_left > 0:
                    items.append({'title': 'D 条目', 'badge': '[论文]',
                                  'source': 'Remote Sensing',
                                  'url': 'https://doi.org/10.3390/rs18010001'})
                    d_left -= 1
                else:
                    items.append({'title': '普通条目', 'badge': '[论文]',
                                  'source': 'Nature',
                                  'url': 'https://doi.org/10.1038/s41586-026-00001-1'})
            sections.append({'title': '方向%d' % si, 'items': items})
        return sections

    def test_summary_gate_blocks_third_d(self):
        with self.assertRaises(AssertionError):
            daily.summary(self._sections(3), '2026-12-07')

    def test_summary_gate_allows_two_d(self):
        n, _ = daily.summary(self._sections(2), '2026-12-07')
        self.assertEqual(n, 36)

    def test_summary_gate_exempts_history(self):
        n, _ = daily.summary(self._sections(3), DATE)  # 2026-11-30 历史期豁免
        self.assertEqual(n, 36)

    def test_inzynieria_mineralna_registered_b(self):
        for name in ('Inżynieria Mineralna', 'Inzynieria Mineralna'):
            self.assertEqual(self.tier_engine.classify(name)['tier'], 'B', name)


class TestBrandCheck(unittest.TestCase):
    """R-04：对外发布面不得出现 WorkBuddy（2026-12-10-03）。"""

    def _base(self, td, with_word):
        base = Path(td)
        (base / 'posts').mkdir()
        (base / 'weekly').mkdir()
        page = '<p>Powered by %sAI</p>' % ('WorkBuddy ' if with_word else '')
        (base / 'posts' / '2026-12-10.html').write_text(page, encoding='utf-8')
        (base / 'index.html').write_text('<html>ok</html>', encoding='utf-8')
        return base

    def test_page_with_word_fails(self):
        with tempfile.TemporaryDirectory() as td:
            hits = quality.check_brand(self._base(td, True))
            self.assertEqual(hits, ['posts/2026-12-10.html'])

    def test_clean_page_passes(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(quality.check_brand(self._base(td, False)), [])

    def test_root_allowlist_page_checked(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            (base / 'posts').mkdir()
            (base / 'index.html').write_text('<p>WorkBuddy</p>', encoding='utf-8')
            self.assertEqual(quality.check_brand(base), ['index.html'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
