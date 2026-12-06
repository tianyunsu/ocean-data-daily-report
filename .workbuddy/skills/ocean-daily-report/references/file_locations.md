# 海洋AI研究日报 — 文件位置（角色定义）

> **2026-12-06 更新**：本文件按 12-05 工程化改造 + 12-06 飞书暂停重写。
> 旧版描述的 `build_daily.py` / `gen_html.py` / 正则替换 SECTIONS / 飞书推送已全部作废；
> **统一入口是 `tools/daily.py`**，流程细节以 `SKILL.md` 与 `RUNBOOK.md` 为准。
> 不写死绝对路径；示例路径仅为历史 Administrator 环境示意，当前机器为 `C:\Users\sutia\WorkBuddy\PC-20260312LHBE\Claw`。

## 角色定义

| 角色 | 说明 | 当前实现 |
|------|------|---------|
| `$SECTIONS_JSON` | **唯一当期数据源** | `$GH_REPO/data/sections/YYYY-MM-DD.json` |
| `$DATA_SOURCE` | 承载 `SECTIONS` 的模板文件（**只作为数据载体，不执行**） | `$GH_REPO/feishu_write_doc.py` |
| `$CLI` | 统一命令行入口 | `$GH_REPO/tools/daily.py`（`build/render/publish/review/index/finish/run`） |
| `$GH_REPO` | GitHub Pages 仓库根目录 | `https://github.com/tianyunsu/ocean-data-daily-report` 的本地 clone |
| `$HTML_OUT` | HTML 简报输出目录 | `$GH_REPO/daily_reports/` |
| `$POSTS` | 已发布存档 | `$GH_REPO/posts/YYYY-MM-DD.html`（**全量存档，去重必扫**） |
| `$SITE` | Pages 白名单构建产物（生成物，gitignore） | `$GH_REPO/_site/`（`tools/build_site.py`） |
| `$OA_KEY` | OpenAlex API key（**本地文件，已 gitignore，绝不入库**；读取序「环境变量 `OPENALEX_API_KEY` > 本文件」） | `$GH_REPO/_openalex_key.txt` |
| `$PYTHON` | Python 3.9+ | Windows `py -3`；Linux / macOS / 云端 `python3`（`tools/` 内部用 `sys.executable`） |

> `$DATA_SOURCE` 只有**一个职责**：存放 `SECTIONS` 占位，`tools/daily.py build` 用 **AST** 定位赋值区间注入。
> **严禁执行 `feishu_write_doc.py`** —— 2026-12-06 起飞书发布（云文档 / 机器人 / 邮件）全局暂停。
> 旧的 `deploy_report.py`、`run_daily_report.py`、按期 `build_daily_MMDD.py` / `gen_html_MMDD.py` / `publish_MMDD.py`
> 全部废弃；103 个历史按期脚本冻结在 `legacy/`（只读归档，禁止执行）。

## 9大方向定义

1. 海洋人工智能（Ocean AI / Marine Artificial Intelligence）
2. 海洋数字孪生（Ocean Digital Twin / Marine Digital Twin）
3. 海洋可视化（Ocean Visualization / Geospatial Display）
4. 海洋数据质量（Ocean Data Quality Control / QA/QC）
5. 海洋数据处理（Ocean Data Processing / Computing）
6. 海洋数据管理与共享（Ocean Data Management & Sharing，**含地质样品共享、数据共享平台**）
7. 开放航次与科考（Open Cruises / Research Expeditions，**含船时共享 Ship Time Sharing**）
8. 海洋数据中心（Ocean Data Centers / Infrastructure）
9. 工具与代码资源（Tools & Code Resources）

> 每方向 **3-5 条**，全日报 **27-45 条**；确无新内容可为 0，宁缺不凑数。
> 各方向「可收录 / 禁止归入」判定见 `quality_standards.md` 的「方向归类严格规则」。

## 数据流（12-05 起）

```
阶段零  git pull origin main + sync_skills.py install
阶段一  顶会 / IEEE 强制检索（IEEE 必走 Crossref created 通道）
阶段二  harvest.py + screen.py + 9 方向检索 + 来源覆盖矩阵逐组打卡 + 跨期去重
阶段三  写 data/sections/YYYY-MM-DD.json
        → daily.py build  （AST 注入 SECTIONS）
        → daily.py render （生成 daily_reports/海洋AI简报_YYYY-MM-DD.html）
阶段四  daily.py publish  （幂等：复制到 posts/ + 更新 index.html / archive.html）
        → tools/notify.py --dry-run（飞书暂停，输出 DISABLED 留痕即正常）
        → 周报 / 看板判定
阶段五  tools/quality.py review（五审独立复算）+ index（去重索引 / 趋势看板）
        → tools/credential_gate.py（CI 内自动执行，本地可手跑）
阶段六  写 .workbuddy/memory/YYYY-MM-DD.md + 滚动 MEMORY.md + 双路径自动化摘要
        → daily.py finish（git add/commit + push_verify.py 回读远端 sha，**必做**）
        → CI: tools/build_site.py 白名单构建 _site/ → 全量替换 gh-pages
```

> **改内容必须重跑 `build → render → publish`**；`publish` 幂等，重跑**无需** `git checkout` 回滚。
> **飞书文档不属必需产出物**；恢复须苏老师显式指令 + `OCEAN_CHANNELS=on` + 配齐凭证 + **先轮换飞书 App Secret**。

## 新电脑接入步骤

1. `git clone` 仓库，先读 `RUNBOOK.md` / `SETUP_NEW_MACHINE.md` / `README.md`，再读最近 3 期 `posts/` 与 `MEMORY.md` 去重基准
2. `python3 -m pip install -r requirements.txt`（Windows 用 `py -3`）
3. 配 OpenAlex key（环境变量优先）、仓库级 `git config user.email/user.name`；云端配 `GITHUB_TOKEN`
4. 跑 `tools/credential_gate.py` + `python3 -m unittest discover -s tests -v` 自检
5. 按 `SKILL.md` 六阶段执行（手动触发；出刊节奏与 ≤14 天窗口冻结不改）
