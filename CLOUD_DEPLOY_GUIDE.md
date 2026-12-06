# 海洋 AI 日报 · 上云部署操作手册

> 版本 v1.1 · 2026-12-06 · 状态：待苏老师按步骤操作
> 前置：云电脑已开通（已确认）。本手册把「CLOUD_MIGRATION_PLAN.md」的规划落地为可照做的界面操作。
> **12-06 修订**：①飞书发布（云文档 / 机器人 / 邮件）**全局暂停**，不再配置飞书连接器，不推送、不验收；②云端为 Linux，命令前缀一律 `python3`（`py -3` 是 Windows 写法）；③GitHub push 用 `GITHUB_TOKEN` 环境变量（`tools/push_verify.py` 走 `http.extraheader`）；④`tools/credential_gate.py` 已接入 CI 与单测，推送前会拦截明文凭证。
> **出刊节奏仍冻结**（苏老师 12-05 决定：非每天使用电脑）；下文「每天 09:00」是云端任务的技术配置示例，是否启用日更属待拍板事项，本轮未改。

---

## 0. 先厘清一个关键选择

WorkBuddy 定时任务有**两种**「关机也能跑」的来源，能力不同：

| 来源 | 执行环境 | 能否访问本机文件 | 能否推企微 | 适合 |
|---|---|---|---|---|
| **云端** | 云端沙箱 | ❌ 不能 | ❌ 不支持 | 轻量自足任务 |
| **项目** | 云端项目环境 | 用项目资料/连接器 | ✅ 支持 | **日报这种重状态任务** |

**结论：日报走「项目」来源**（官方推荐标准路径：本地调好 → 打包 → 建项目 → 项目内建定时 → 推企微）。「云电脑已开通」是第 0 步门槛通过，但最终落地应选「项目来源」。

---

## 1. 建项目

1. 侧边栏 → 项目 → 新建项目，命名「海洋AI日报」。
2. 成员：苏老师本人。
3. 记下项目里的「资料库 / 资产库」位置，后面上传用。

## 2. 上传资料（代码 + 技能 + 状态说明）

| 资料 | 来源 | 说明 |
|---|---|---|
| `ocean-daily-report` 技能 | 见打包 zip `ocean-daily-report_deploy.zip` | 让云端任务能命中权威流程 |
| 关键脚本 `tools/` | 同上 | 统一 CLI（daily.py / quality.py / push_verify.py） |
| 文档 `RUNBOOK.md` / `CLOUD_PROMPT.md` | 同上 | 执行手册 + 定时任务 prompt |

> **注意**：仓库 `.git` 目录、凭证文件（`_openalex_key.txt` / `_feishu_credentials.env`）、`legacy/` 103 个冻结脚本、`library.db` **不要上传**。代码与状态以 GitHub 为准，云端运行时会自动 clone。

## 3. 配置连接器

| 连接器 | 用途 | 是否必需 |
|---|---|---|
| GitHub | 云端 clone/push 仓库 | ✅ 必需；**推荐直接用 `GITHUB_TOKEN` 环境变量**（HTTPS + `http.extraheader`），比连接器更可控 |
| ~~飞书~~ | ~~日报推送飞书文档 + 机器人~~ | ❌ **12-06 起全局暂停**：不配置、不推送、不验收。恢复须苏老师显式指令 + `OCEAN_CHANNELS=on` + **先轮换飞书 App Secret** |
| OpenAlex | 文献检索 key | 无官方连接器，走环境变量 `OPENALEX_API_KEY` |

> ⚠️ 待实测：GitHub 连接器在**云端项目环境**的授权是否生效（文档提示「个人授权连接器票据仅存本地」）。若失效，直接用 HTTPS + `GITHUB_TOKEN` 即可，无需连接器。
> ⚠️ **公开仓库禁硬编码凭证**：token 只能在环境变量里，`tools/credential_gate.py` 会扫描当前工作树（含 `.workbuddy/` 记忆文件），命中明文即失败。历史泄露的飞书 Secret 已无法靠删文件撤销，须到飞书开放平台轮换。

## 4. 建云端定时任务

1. 进入「海洋AI日报」项目 → 定时任务 → 新建。
2. 填写：
   - **任务名称**：海洋AI日报
   - **提示词**：粘贴 `CLOUD_PROMPT.md` 第一节的 prompt
   - **模型/专家/技能/连接器**：挂 `ocean-daily-report` 技能（唯一权威流程源，prompt 纯委托）+ GitHub 授权；**不挂飞书**
   - **来源/工作空间**：选「项目」下的工作空间
   - **权限**：完全访问（无人值守免确认）
   - **重复**：每天 09:00
   - **推送到企业微信**：打开（若已配企微机器人）
3. 保存启用。

## 5. 试跑验证（关键，别跳过）

1. 定时任务卡片 → 立即运行，跑 1 期。
2. 对照检查：
   - 完整走完 6 阶段，产物含 `daily_reports/海洋AI简报_YYYY-MM-DD.html`、`posts/YYYY-MM-DD.html`、当日记忆（**飞书文档不属必需产出物**）
   - `tools/quality.py` 五审通过（期刊占比 ≥40%、0 死链、三路去重 0）
   - `tools/credential_gate.py` 输出 `CREDENTIAL GATE OK`
   - `tools/push_verify.py` 判 `synced`（sha 与本地一致；若判 `behind`/`diverged` 须先 `git pull --rebase`，**禁止强推**）
   - `tools/notify.py --dry-run` 输出 `DISABLED`（飞书暂停属正常状态，**不作为失败项**）
   - 命令前缀用 `python3`，不得照抄本地文档的 `py -3`

## 6. 必须实测的 6 项边界（本次部署的诚实前提）

> 这 6 项不实测，「规划」就无法确认「方案可行」。建议在试跑时一并验证：

| # | 实测项 | 验证方法 | 通过标准 |
|---|---|---|---|
| 1 | 云端 Python 环境 | `python3 --version` / `python3 -m pip list` | ≥3.9，`requests` 可用或可 pip install |
| 2 | 云端 git 能力 | 试跑第一步 clone + push | HTTPS + `GITHUB_TOKEN` 能 clone/push |
| 3 | 云端文件持久化 | 连续跑 2 次看中间文件 | 若每次全新环境，确认「每次 clone/pull+push」模式成立 |
| 4 | GitHub 授权 / token | 试跑时 `push_verify.py` 回读 | 判 `synced`，不出现 `behind`/`diverged` |
| 5 | 外网可达性 | 试跑时 OpenAlex / Crossref / GitHub API | 三路直连可达（飞书 API 已暂停，不再测） |
| 6 | library.db 重建成本 | 试跑 screen 阶段 | 由 28 个池 jsonl 重建 db 耗时可接受 |

## 7. 双轨过渡（防云端首期静默出错）

1. 云端与本地**并行出报 2–3 期**，比对结果一致。
2. 期间**本地定时任务保持禁用**（避免双侧同时触发冲突）。
3. 确认云端产物稳定后，再停用本地手动流程。

---

## 附：回退方案

| 失败点 | 回退 |
|---|---|
| 云端 git 不可用 | 回到本地定时任务（改回 ACTIVE），或路径 B（GitHub Actions + LLM API） |
| 连接器云端失效 | 直接走 HTTPS + `GITHUB_TOKEN` 环境变量（`push_verify.py` 已适配），prompt 写清读取优先级 |
| 云端首期出错 | 双轨过渡兜底，本地立即补一期 |
