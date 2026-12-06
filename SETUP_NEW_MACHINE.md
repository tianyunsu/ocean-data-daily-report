# 在另一台电脑执行海洋AI研究日报

目标：在任意一台电脑上手动生成日报，效果与主力机（含定时自动化）完全一致——同一套流程、同一套记忆、同一份去重基准。

> **命令前缀**：本文 `py -3` 为 Windows 写法；Linux / macOS / 云端沙箱换成 `python3`。
> **2026-12-06 起**：飞书发布（云文档 / 机器人 / 邮件）全局暂停，Pages 发布照常。
**2026-12-05 更新**：工程化改造后执行入口统一为 `tools/daily.py`，执行完成自动提交更新，
其他电脑只要先 `git pull` 查看仓库，即可接着执行下一期。

---

## 一、原理：三类资产分别在哪

| 资产 | 位置 | 跨机器同步方式 |
|------|------|----------------|
| 记忆文件（每日日志、去重基准、自动化执行摘要） | 仓库内 `.workbuddy/memory/`、`.workbuddy/automations/` | **随 git 仓库同步**（已纳入版本控制） |
| 结构化去重索引 / 跨期指标 | `data/items.jsonl`、`data/metrics.jsonl` | 随 git 同步；也可 `quality.py index` 幂等重建 |
| 当期数据源 | `data/sections/YYYY-MM-DD.json` | **唯一数据源**，随 git 同步 |
| skill（唯一权威指令源） | 用户级 `~/.workbuddy/skills/` | **不随仓库**，需用 `sync_skills.py install` 安装 |
| 生成与发布脚本 | `tools/`（统一 CLI）、`harvest.py`、`screen.py` 等 | 随 git 仓库同步 |
| 历史按期脚本 | `legacy/` | 随 git 同步，**只读归档，禁止执行** |
| 历史日报 | `posts/`、`daily_reports/`、`weekly/` | 随 git 仓库同步（`posts/` 是全量去重基线） |
| 定时任务定义（云端快照） | `automations/ai/definition.json` | **只读快照**；运行时状态仍以 WorkBuddy 自动化服务为准 |

一句话：**仓库负责代码 + 经验 + 记忆 + 去重基准，`sync_skills.py` 负责补上 skill。**

---

## 二、新电脑首次配置（一次性）

### 1. 克隆仓库

```bash
git clone https://github.com/tianyunsu/ocean-data-daily-report.git
cd ocean-data-daily-report
# 若该机已配置 SSH key，也可用 git@github.com:tianyunsu/ocean-data-daily-report.git
```

### 2. 安装依赖

```bash
py -3 -m pip install -r requirements.txt
```

`tools/` 与 `tests/` 只用标准库；`requests` 供采集 / 筛选 / 飞书通知使用。

### 3. 安装 skill 到用户级目录

```bash
py -3 sync_skills.py install
py -3 sync_skills.py status
```

输出两个 `[一致]` 即配置完成：

- `ocean-daily-report` —— 日报生成的唯一权威指令源（6 阶段流程、9 方向、23 个顶会清单、质量标准）
- `automation-consistency` —— 手动/自动执行一致性方法论

### 4. 配置 git 身份（该机未配置过时）

```bash
git config user.email sutiany@163.com
git config user.name tianyunsu
```

用**仓库级**配置，不要用 `--global`，避免影响其他项目。

### 5. 本地凭证（可选，不配置也能出刊）

| 文件 / 环境变量 | 用途 | 是否入库 |
|---|---|---|
| `_openalex_key.txt` 或 `OPENALEX_API_KEY` | OpenAlex 有 key 走 cursor 翻页，无 key 回退 `page=` | **否** |
| `_feishu_credentials.env` 或 `FEISHU_APP_ID` / `FEISHU_APP_SECRET` | 飞书云文档 | **否** |
| `FEISHU_WEBHOOK_URL` | 飞书机器人 | **否** |
| `REPORT_EMAIL_SENDER` / `REPORT_EMAIL_PASSWORD` | 邮件通知 | **否** |

均为本地文件 / 环境变量，`.gitignore` 已覆盖。
**2026-12-06 起飞书发布（云文档 / 机器人 / 邮件）全局暂停**：`tools/notify.py` 默认
`OCEAN_CHANNELS=off`，输出 `DISABLED` 即正常，Pages 照常发布。**不要执行** `feishu_write_doc.py`、
`run_daily_report.py` 或邮件脚本；恢复须苏老师显式指令并先轮换飞书 App Secret。
凭证一律走 `_feishu_auth.get_app_credentials()` / 环境变量，禁止硬编码。

### 6. 跑一次回归测试（可选但推荐）

```bash
py -3 -m unittest discover -s tests -v
```

---

## 三、每次手动执行日报的标准动作

```bash
# 第 1 步：拉取最新记忆 + 代码（关键，否则去重基准过期会出重复条目）
cd ocean-data-daily-report
git pull origin main

# 第 2 步：同步 skill（主力机若更新过 skill，这一步会带过来）
py -3 sync_skills.py install
```

第 3 步：在 WorkBuddy 里新建任务，**工作目录选到这个 clone 出来的仓库根目录**，然后说：

> 执行今天的海洋AI简报

触发词命中 `ocean-daily-report` skill，按 6 阶段执行（阶段零同步 → 一/二检索采集 →
三编写 → 四发布 → 五质检 → 六记忆写入）。

第 4 步：完成阶段一/二检索、填好 `data/sections/YYYY-MM-DD.json` 后，执行：

```bash
py -3 tools/daily.py run --date YYYY-MM-DD
```

`run` 串联 build → render → publish → review → index → **finish**：
最后一步自动 `git add -A` + commit + push，并用 `tools/push_verify.py` 回读远端 sha 校验。
**执行完成远端仓库即为最新完整状态（代码 + 经验 + 记忆）**，无需再手工补提交。

若只想提交不推送（网络中断）：

```bash
py -3 tools/daily.py run --date YYYY-MM-DD --no-push
# 网络恢复后：
py -3 tools/push_verify.py --date YYYY-MM-DD
```

> `publish` 是**幂等**的：中途改内容可直接重跑，不会重复插入首页卡片，
> 不需要旧流程的 `git checkout HEAD -- index.html archive.html`。
> 但**改内容仍须重跑 build → render → publish**，不要直接改已发布 HTML。

第 5 步：通知链路留痕（**飞书发布已暂停，此步只输出 `DISABLED`，不发送任何内容**）

```bash
py -3 tools/notify.py --date YYYY-MM-DD
```

缺凭证或暂停时输出 `DISABLED` 属正常状态，不视为失败；恢复须苏老师显式指令。

---

## 四、若在该机修改了 skill

skill 改动不会自动进仓库，需要回收后推送，否则主力机拿不到：

```bash
py -3 sync_skills.py collect     # 用户目录 -> 仓库
git add -A .workbuddy/skills
git commit -m "chore: 更新 skill"
git push origin main
```

主力机下次 `git pull` + `py -3 sync_skills.py install` 即可同步。
**流程要改先改 skill，不要在对话里临时口头改流程**（skill 是唯一权威源）。

---

## 五、一致性铁律（两台机器都适用）

1. **执行前必须 `git pull`**，否则去重基准落后，会重复收录已发布内容。
2. **执行后 `daily.py finish` 自动提交更新**，否则另一台机器的下一次执行会漏掉本期条目。
3. **手动执行 ≠ 简化执行**：必须走完 skill 的 6 个阶段，尤其阶段五质检与阶段六记忆写入不可跳过。
4. **skill 是唯一权威源**：流程要改先改 skill，再 `collect` 回收进仓库。
5. **不要在两台机器同时执行同一天的日报**，会造成 git 冲突和内容重复。
6. **`legacy/` 只读**：历史按期脚本路径已失效，禁止执行、禁止再复制新的 `build_daily_MMDD.py`。
7. **推送判据只认 `tools/push_verify.py`**：`ls-remote` / push 报 TLS EOF / 502 不等于失败也不等于成功，
   必须用只读 GitHub API 回读 sha 与本地 HEAD 比对，一致即已同步，**禁止重复补推**。

---

## 六、定时任务定义（云端快照）与恢复

`automations/ai/definition.json` 是 WorkBuddy 自动化 `ai`「海洋AI研究日报」定义的**只读快照**，
于 2026-11-14 从云端任务定义导出并纳入版本控制，用于跨机器复原与灾备。
它**不是运行时配置**：改这个文件不会改变调度，真正生效的是 WorkBuddy 自动化服务里的任务。

### 当前定义要点

| 字段 | 值 |
|------|-----|
| id / name | `ai` / 海洋AI研究日报 |
| status | **PAUSED**（2026-10-18 起暂停，日常靠手动触发；改回 ACTIVE 才恢复调度） |
| scheduleType / rrule | `recurring` / `FREQ=DAILY;BYHOUR=9;BYMINUTE=0` |
| cwds | 主力机绝对路径 `C:\Users\Administrator\WorkBuddy\Claw` |
| workspaceScope | `workspace` |
| prompt | 纯委托层：只加载 `ocean-daily-report` skill 并委托 6 阶段，**不内联流程细节** |

### 在另一台机器恢复定时任务

1. 打开 WorkBuddy 自动化管理界面（或让 WorkBuddy 用 `automation_update(mode=create)`），按上表字段新建任务，
   `prompt` 直接取 `definition.json` 的 `automation.prompt`（`py -3 -m json.tool automations/ai/definition.json` 查看）。
2. **`cwds` 必须改成该机的工作区绝对路径**，否则阶段零的 `git pull` 会落在错误目录。
3. **恢复前先停用或删除同名旧任务**：两份任务都在 09:00 触发会造成同日并行执行（违反铁律第 5 条）。
4. 是否把 `status` 设为 `ACTIVE` 需单独决定；仅导入快照不会恢复自动调度。
5. 流程细节以 `.workbuddy/skills/ocean-daily-report/SKILL.md` 为准，禁止把阶段细节写回 prompt。

### 两个必须避开的坑

- ⚠️ **不要用本机 `%APPDATA%\WorkBuddy\automations\automations.db` 恢复**：该库里的 `ai` 仍是旧定义
  （`ACTIVE` + 内联九方向细节），属双源漂移残留。一律以云端服务 + 本快照为准。
- ⚠️ 云端定义一有改动（改 prompt / 频率 / 状态 / 工作目录），须重新导出 `definition.json` 并 push，
  否则仓库快照与线上任务再次漂移。

---

## 七、站点发布说明（白名单）

`.github/workflows/deploy-main.yml` 在 push 到 `main` 后自动用
`tools/build_site.py` 白名单重建 `gh-pages`（`keep_files: false`）：
只发布根级 HTML/CSS/XML、`posts/`、`weekly/`、`supplement/` 的 HTML。

**公开站点上不应出现** `.workbuddy/memory/`、`data/pool/*.jsonl`、`*.py`、`legacy/`、`tmp/`、
`node_modules/`、`_feishu_credentials.env` 等。可用
`py -3 tools/build_site.py --out _site` 本地预演并校验。

---

## 八、常见问题

| 问题 | 处理 |
|------|------|
| 新会话没有加载 skill | 确认工作目录是仓库根目录；显式说「加载 ocean-daily-report skill，执行今天的日报」 |
| `sync_skills.py install` 报找不到目录 | 确认在仓库根目录下运行；确认 `.workbuddy/skills/` 已随仓库拉取 |
| push 被 TLS/代理拦截 | 用 `tools/push_verify.py`（已内置 `-c http.version=HTTP/1.1 -c http.sslBackend=openssl`）；`git config --unset http.sslbackend` 亦可尝试 |
| push 报 502 / EOF，不确定是否成功 | **不要重复补推**；跑 `py -3 tools/push_verify.py --no-push` 回读远端 sha 比对 |
| HTTPS push 超时 | 切 SSH：`git remote set-url origin git@github.com:tianyunsu/ocean-data-daily-report.git` |
| 两台机器记忆冲突 | 以时间较新的每日日志为准；`MEMORY.md` 去重基准需手动合并两侧条目，不要直接取一侧覆盖 |
| 该机 Python 编码报错 | 先设 `PYTHONUTF8=1` 再运行脚本 |
| `git commit` 报 Author identity unknown | `git config user.email sutiany@163.com` / `git config user.name tianyunsu`（仓库级） |
| 缺 `_openalex_key.txt` | 不影响运行，harvest 自动回退 `page=` 分页 |
| 飞书 / 邮件没有推送 | **2026-12-06 起全局暂停**，`DISABLED` 属正常状态；恢复须苏老师显式指令，且先轮换飞书 App Secret |
| 定时任务定义与线上不一致 | 以 WorkBuddy 自动化服务为准；重新导出 `definition.json` 并 push，不要改本地 `automations.db` |

工程侧命令、故障判据与回归测试见 [RUNBOOK.md](RUNBOOK.md)。
