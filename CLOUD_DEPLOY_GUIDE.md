# 海洋 AI 日报 · 上云部署操作手册

> 版本 v1.2 · 2026-12-06 · 状态：待苏老师按步骤操作
> 前置：云电脑已开通（已确认）。本手册把「CLOUD_MIGRATION_PLAN.md」的规划落地为可照做的界面操作。
> **12-06 修订**：①飞书发布（云文档 / 机器人 / 邮件）**全局暂停**，不再配置飞书连接器，不推送、不验收；②云端为 Linux，命令前缀一律 `python3`；③GitHub push 用 `GITHUB_TOKEN`（`http.extraheader`）；④`tools/credential_gate.py` 已接入 CI 与单测。
> **P2-3 决策（苏老师批准）：出刊节奏保持手动触发，不启用日更。** 云端任务 `cloud:11801839` 已改为
> **每周一 09:00 只读巡检**（`FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0`），**不生成日报、不写记忆、不产生提交**，
> 状态 **PAUSED** 待单独拍板启用。本手册下文按「巡检任务」口径描述；日报仍按 `SKILL.md` 手动执行。

---

## 0. 先厘清一个关键选择

WorkBuddy 定时任务有**两种**「关机也能跑」的来源，能力不同：

| 来源 | 执行环境 | 能否访问本机文件 | 能否推企微 | 适合 |
|---|---|---|---|---|
| **云端** | 云端沙箱 | ❌ 不能 | ❌ 不支持 | 轻量自足任务 |
| **项目** | 云端项目环境 | 用项目资料/连接器 | ✅ 支持 | **日报这种重状态任务** |

**结论**：日报本身仍由苏老师**手动触发**；云端只承载「项目」来源下的**只读巡检任务**（官方推荐路径：本地调好 → 打包 → 建项目 → 项目内建定时 → 推企微）。「云电脑已开通」是第 0 步门槛通过。巡检任务不产出日报，因此不存在「云端与本地并行出报」的冲突。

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
| 文档 `RUNBOOK.md` / `CLOUD_PROMPT.md` | 同上 | 执行手册 + **周巡检 prompt**（第一节） |

> **注意**：仓库 `.git` 目录、凭证文件（`_openalex_key.txt` / `_feishu_credentials.env`）、`legacy/` 103 个冻结脚本、`library.db` **不要上传**。代码与状态以 GitHub 为准，云端运行时会自动 clone。

## 3. 配置连接器

| 连接器 | 用途 | 是否必需 |
|---|---|---|
| GitHub | 云端 clone/push 仓库 | ✅ 必需；**推荐直接用 `GITHUB_TOKEN` 环境变量**（HTTPS + `http.extraheader`），比连接器更可控 |
| ~~飞书~~ | ~~日报推送飞书文档 + 机器人~~ | ❌ **12-06 起全局暂停**：不配置、不推送、不验收。恢复须苏老师显式指令 + `OCEAN_CHANNELS=on` + **先轮换飞书 App Secret** |
| OpenAlex | 文献检索 key | 无官方连接器，走环境变量 `OPENALEX_API_KEY` |

> ⚠️ 待实测：GitHub 连接器在**云端项目环境**的授权是否生效（文档提示「个人授权连接器票据仅存本地」）。若失效，直接用 HTTPS + `GITHUB_TOKEN` 即可，无需连接器。
> ⚠️ **公开仓库禁硬编码凭证**：token 只能在环境变量里，`tools/credential_gate.py` 会扫描当前工作树（含 `.workbuddy/` 记忆文件），命中明文即失败。历史泄露的飞书 Secret 已无法靠删文件撤销，须到飞书开放平台轮换。

## 4. 云端任务 · 周巡检配置

> 任务 `cloud:11801839` 已在云端定义好（名称仍为「海洋AI日报（云端）」，**status = PAUSED**）。
> 本节是核对/重建时的填写口径，**不是新建第二个出报任务**。

1. 进入「海洋AI日报」项目 → 定时任务 → 找到该卡片。
2. 核对以下配置：
   - **提示词**：粘贴 `CLOUD_PROMPT.md` **第一节（周巡检版）**；**切勿**粘贴第二节的日报备用 prompt
   - **模型/专家/技能/连接器**：挂 `ocean-daily-report` 技能（口径参考）+ GitHub 授权 / `GITHUB_TOKEN`；**不挂飞书**
   - **来源/工作空间**：选「项目」下的工作空间
   - **权限**：完全访问（无人值守免确认；巡检为只读）
   - **重复**：**每周一 09:00**（`FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0`）
   - **推送到企业微信**：可选（平台级任务结果通知，与已暂停的飞书发布无关）
3. **状态保持 PAUSED**；是否启用由苏老师单独决定，建议先「立即运行」试跑巡检通过再启用。

## 5. 试跑验证（关键，别跳过）

1. 定时任务卡片 → 「立即运行」，跑一次**巡检**（不产生日报）。
2. 对照检查巡检报告的 7 项：
   - `tools/credential_gate.py` → `CREDENTIAL GATE OK`
   - `python3 -m unittest discover -s tests` → 全部 OK
   - `tools/quality.py --date <最近一期> review` → 五审通过（期刊占比 ≥40%、0 死链、三路去重 0）
   - `tools/build_site.py --out _site` → `VERIFY OK` 且 `root=9`（P2-1 白名单）
   - `tools/push_verify.py --no-push` → `synced`；若 `behind`/`diverged` 须先 `git pull --rebase`，**禁止强推**
   - `sync_skills.py status` → 双副本一致
   - Pages `index.html` / `archive.html` / 最近一期 `posts/*.html` → 200
   - 命令前缀用 `python3`，不得照抄本地文档的 `py -3`
3. **负向检查（同样关键）**：仓库工作树应**无新增提交、无新日报 HTML、无记忆写入**；
   若巡检产生了日报或提交，说明 prompt 粘错（误用了日报备用版），须立即纠正。

## 6. 必须实测的 6 项边界（本次部署的诚实前提）

> 这 6 项不实测，「规划」就无法确认「方案可行」。建议在试跑时一并验证：

| # | 实测项 | 验证方法 | 通过标准 |
|---|---|---|---|
| 1 | 云端 Python 环境 | `python3 --version` / `python3 -m pip list` | ≥3.9，`requests` 可用或可 pip install |
| 2 | 云端 git 能力 | 巡检第一步 `git clone/pull` | 能 clone 公开仓库（巡检**不 push**） |
| 3 | 云端文件持久化 | 连续跑 2 次看中间文件 | 若每次全新环境，确认「每次 clone/pull」模式成立 |
| 4 | GitHub 授权 / token | 巡检 `push_verify.py --no-push` 只读回读 | 判 `synced`，不出现 `behind`/`diverged` |
| 5 | 外网可达性 | 巡检时 OpenAlex / Crossref / GitHub API / Pages | 四路直连可达（飞书 API 已暂停，不再测） |
| 6 | library.db 重建成本 | 未来若批准自动出报再测 `screen` | 由 28 个池 jsonl 重建 db 耗时可接受（**本轮巡检不涉及**） |

## 7. 与手动出报的关系（P2-3 后的新口径）

1. 云端**只巡检、不出报**，因此不存在「双轨并行出报」；日报始终由苏老师手动触发。
2. 巡检为纯只读，不会改动 `posts/index/archive` 或记忆，**不会造成跨机器去重基准漂移**。
3. 本地 `ai` 自动化与云端任务均保持 PAUSED，作为回退通道；启用云端周巡检不影响本地。
4. 若未来明确批准恢复自动出报，才需要重新启用双轨过渡 2–3 期并比对产物 —— 本轮**未批准**。

---

## 附：回退方案

| 失败点 | 回退 |
|---|---|
| 云端 git 不可用 | 巡检只报告 FAIL，不影响日报；日报仍按本地手动流程执行 |
| 连接器云端失效 | 直接走 HTTPS + `GITHUB_TOKEN` 环境变量（`push_verify.py` 已适配），prompt 写清读取优先级 |
| 巡检误产出日报 / 提交 | 说明粘错 prompt（用了日报备用版）；立即停用任务并核对 `CLOUD_PROMPT.md` 第一节 |
| 巡检任务误启用日更 | 把 status 改回 PAUSED 并复核 rrule 为 `FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0` |
