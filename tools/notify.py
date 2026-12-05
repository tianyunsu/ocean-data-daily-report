#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段四通知链路统一入口：显式开关 + 状态留痕，杜绝每期「失败空转」。

背景：飞书云文档 / 机器人 / 邮件三条通道在多数机器上都缺凭证，
旧流程仍每期实际调用一次，产生 code=10003 / WEBHOOK 未配置 / 未配置邮箱
的失败日志，既不送达也污染当日日志。本脚本把「未配置」显式建模为
DISABLED（正常状态，exit 0，不阻断 Pages 发布），只有凭证齐备才委派执行。

判定：
  OCEAN_CHANNELS=off   → 全部 DISABLED（强制关闭，用于纯本地出刊）
  OCEAN_CHANNELS=on    → 强制启用，缺凭证时明确报 MISSING（exit 2）
  OCEAN_CHANNELS=auto  → 默认；按凭证自动判定

通道与凭证：
  飞书云文档  FEISHU_APP_ID / FEISHU_APP_SECRET 或 _feishu_credentials.env
  飞书机器人  FEISHU_WEBHOOK_URL
  邮件        REPORT_EMAIL_SENDER + REPORT_EMAIL_PASSWORD

用法：
  py -3 tools/notify.py --date 2026-11-30
  py -3 tools/notify.py --date 2026-11-30 --dry-run   # 只判定不委派
"""
import argparse
import datetime
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CRED_FILE = ROOT / '_feishu_credentials.env'


def probe():
    doc = bool(os.environ.get('FEISHU_APP_ID') and os.environ.get('FEISHU_APP_SECRET')) \
        or CRED_FILE.exists()
    return {
        'feishu_doc': doc,
        'feishu_bot': bool(os.environ.get('FEISHU_WEBHOOK_URL')),
        'email': bool(os.environ.get('REPORT_EMAIL_SENDER')
                      and os.environ.get('REPORT_EMAIL_PASSWORD')),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', required=True)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    datetime.date.fromisoformat(a.date)

    mode = os.environ.get('OCEAN_CHANNELS', 'auto').lower()
    st = probe()
    lines = ['=== %s 阶段四通知链路（tools/notify.py） ===' % a.date,
             '模式 OCEAN_CHANNELS=%s' % mode]
    if mode == 'off':
        st = {k: False for k in st}
        for k, v in st.items():
            lines.append('  %-12s DISABLED（OCEAN_CHANNELS=off）' % k)
        status = 'DISABLED'
    else:
        for k, v in st.items():
            lines.append('  %-12s %s' % (k, 'ENABLED' if v else 'DISABLED（未配置凭证）'))
        status = 'PARTIAL' if any(st.values()) and not all(st.values()) \
            else ('ENABLED' if all(st.values()) else 'DISABLED')

    if mode == 'on' and not any(st.values()):
        lines.append('结论：MISSING —— 强制启用但无任何通道凭证')
        print('\n'.join(lines))
        return 2

    if any(st.values()) and not a.dry_run:
        lines.append('委派执行 run_daily_report.py（内部按凭证跳过未配置的子通道）')
        r = subprocess.run([sys.executable, str(ROOT / 'run_daily_report.py')],
                           cwd=str(ROOT), capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=180)
        lines.append('  exit=%d' % r.returncode)
        lines.append('  ' + ' | '.join((r.stdout or '').strip().splitlines()[-6:]))
    else:
        lines.append('未委派任何外部调用（正常状态，不阻断 GitHub Pages 发布）')

    lines.append('结论：%s' % status)
    txt = '\n'.join(lines) + '\n'
    out = ROOT / 'tmp' / ('channels_%s.txt' % a.date)
    out.parent.mkdir(exist_ok=True)
    out.write_text(txt, encoding='utf-8')
    print(txt)
    return 0


if __name__ == '__main__':
    sys.exit(main())
