# 海洋 AI 日报 · 迁云端定时任务 迁移清单

> 版本 v1.1 · 2026-12-06 · 状态：规划稿，待苏老师拍板后执行
> 目标：把「海洋 AI 日报」从「本地 WorkBuddy 定时任务（PAUSED）」迁到「WorkBuddy 云端定时任务」，实现关机/离线也能按时出报。
> **12-06 修订**：飞书发布（云文档 / 机器人 / 邮件）**全局暂停**，本清单不再把飞书连接器、飞书凭证、飞书 API 列为迁移项；GitHub push 改为 `GITHUB_TOKEN` 环境变量 + `tools/push_verify.py` 五态判定；云端 Linux 命令前缀一律 `python3`。
> **出刊节奏与 ≤14 天窗口仍冻结**（苏老师 12-05 决定：非每天使用电脑）。下文「每天 09:00」仅为技术配置示例，是否启用日更属待拍板事项（P2），本轮未改。

---

## 一、结论先行

**可行，但属于「工作区上云 + 凭证改造」的一次性迁移，不是改个开关。** 核心障碍只有一个：

> WorkBuddy 云端执行（「云电脑」模式 / 云端沙箱）**拿不到本机文件**，而日报任务强依赖本地 git 仓库（去重基准、数据源、凭证）。

因此迁移的本质是：**把「本地 git 工作流」换成「云端项目 + GitHub 承载状态」的工作流**。

---

## 二、前置确认（第 0 步，先做，决定后续所有步骤）

| # | 核查项 | 方法 | 通过标准 | 不通过时的替代 |
|---|---|---|---|---|
| 0.1 | 账号是否已开通「云电脑」模式 | 桌面端左上角「这台电脑 / 云电脑」切换入口是否可见 | 可见且可选 | 能力仍灰测，等开放或走本地定时任务 |
| 0.2 | 「定时任务」是否支持云端来源 | 定时任务新建页是否出现「云端」/「项目」来源选项 | 有云端/项目来源 | 同上 |
| 0.3 | 云端沙箱能否跑 `git` 与 `python3` | 建一个云端任务，试跑 `git --version`、`python3 --version`、`python3 -m pip list` | git 与 Python 3.9+ 可用 | 记入「待实测」，见第六节；**勿照抄 Windows 的 `py -3`** |
| 0.4 | 云端沙箱能否访问外网（OpenAlex / Crossref / GitHub） | 试跑 `curl -sI https://api.openalex.org/works?per-page=1` 等 | 各域可达 | 判断是否需走连接器代理（飞书 API 已暂停，不再测） |

> ⚠️ 第 0 步没做完前，不要投入后续改造。0.3 / 0.4 是硬门槛——如果云端沙箱既无 Python 又无外网，整个方案要重估。

---

## 三、迁移步骤（分阶段，每步含动作 / 风险 / 验证）

### 阶段 1 · 仓库与资料上云

| 步骤 | 动作 | 风险 | 验证 |
|---|---|---|---|
| 1.1 | 建 WorkBuddy 项目（如「海洋AI日报」），成员=苏老师本人 | — | 项目创建成功，资产库可用 |
| 1.2 | 把 git 仓库（`posts/` 91 期、`.workbuddy/memory/`、`data/sections/`、`data/pool/` 28 个、`tools/`、`skill`）上传/关联到项目资产库 | 5GB 配额；`.git` 目录不要上传（避免泄露历史） | 资产库文件数 ≈ 仓库正式产物数 |
| 1.3 | 确认 `data/library.db`（SQLite，不入库）的处置 | 云端无本地 db，需由池 jsonl 重建 | 试跑 `screen.py` 能重建 db |

**关键决策**：云端沙箱的**文件持久化机制未知**（每次运行是否为全新环境）。因此推荐采用「**GitHub 为状态源**」模式，不依赖云端沙箱保留文件：
每次运行 = `git clone/pull 仓库` → 执行日报 → `git commit + push` 回 GitHub。这样去重基准、数据源、记忆始终以 GitHub 为准，与现有跨机器协同机制完全一致。

### 阶段 2 · 凭证改造（安全最关键）

| 步骤 | 现状 | 云端改法 | 风险 | 验证 |
|---|---|---|---|---|
| 2.1 OpenAlex key | 本地 `_openalex_key.txt`（gitignore） | 环境变量 `OPENALEX_API_KEY`；绝不写进 prompt/仓库 | 明文泄露 | `harvest.py` 能读到 key，`git check-ignore` 复验未入库 |
| 2.2 ~~飞书凭证~~ | 本地 `_feishu_credentials.env` | ❌ **12-06 起全局暂停**：不配置、不迁移；`notify.py` 默认 `off` 判 `DISABLED` | — | 恢复须显式指令 + `OCEAN_CHANNELS=on` + **先轮换 App Secret** |
| 2.3 GitHub push | `git@github.com`（SSH） | 改为 HTTPS + `GITHUB_TOKEN` 环境变量；`tools/push_verify.py` 以 `http.extraheader` 传递，**不写 remote URL、不落盘、不进日志** | token 泄露 | `push_verify.py` 判 `synced` |

> 铁律沿用：**公开仓库禁硬编码凭证**。云端凭证统一走环境变量，prompt 与仓库里不得出现任何 secret；`tools/credential_gate.py` 已接入 CI + `tests/test_core.py`，扫描当前工作树（含 `.workbuddy/` 记忆文件），命中即失败。
> ⚠️ 12-06 复盘：飞书 App Secret 自 2026-03-30 起就在 git 历史中，**删除当前文件不能撤销泄露，必须到飞书开放平台轮换**。本清单不再使用该凭证。

### 阶段 3 · git 协同改造

| 步骤 | 动作 | 风险 | 验证 |
|---|---|---|---|
| 3.1 | 云端环境配 git 身份（仓库级 `user.email`/`user.name`） | 沿用 11-14 经验，勿用 --global | commit 成功、author 正确 |
| 3.2 | push 走 `tools/push_verify.py`：五态 `synced/ahead/behind/diverged/unknown`，`ls-remote` 主通道 + 只读 API 回退（禁重复补推、禁强推） | 云端网络与本地代理行为不同 | 判 `synced`；`behind`/`diverged` 先 `git pull --rebase` |

### 阶段 4 · 技能与定时任务配置

| 步骤 | 动作 | 风险 | 验证 |
|---|---|---|---|
| 4.1 | `ocean-daily-report` skill 上传到云端项目（云电脑模式会自动上传本地技能） | 技能套件云端不支持；本 skill 为普通技能，应可用 | skill 在云端任务可命中 |
| 4.2 | 定时任务 prompt **纯委托 `ocean-daily-report` skill**（`CLOUD_PROMPT.md` 已去内联规则，不再形成第三份流程副本）：自足、不含本地路径、写明 `python3` / `GITHUB_TOKEN` / 飞书暂停 | prompt 内联规则会与 skill 漂移；引用本地路径会导致云端失败 | 试跑一次全流程通过 |
| 4.3 | 定时规则示例：每天 09:00（`FREQ=DAILY;BYHOUR=9;BYMINUTE=0`），来源选「云端」或「项目」 | **与冻结的手动出刊节奏冲突，待苏老师拍板（P2）** | 卡片带云端标识；启用前须确认节奏 |

### 阶段 5 · 试跑与双轨过渡

| 步骤 | 动作 | 验证 |
|---|---|---|
| 5.1 | 云端任务「立即运行」试跑 1 期 | 完整走完 6 阶段，产物含 `daily_reports/海洋AI简报_YYYY-MM-DD.html`、`posts/`、记忆（**飞书文档不属必需产出物**） |
| 5.2 | 五审独立复算 + `credential_gate.py` + `push_verify.py` 回读 sha | 与本地执行同标准通过；通知链 `DISABLED` 属正常 |
| 5.3 | **双轨过渡 2–3 期**：本地与云端并行出报，比对结果一致后，再停掉本地 | 防止云端首期静默出错 |
| 5.4 | 确认 GitHub Pages 站点可访问 | `https://tianyunsu.github.io/ocean-data-daily-report/` 返回 200，新一期可见（**飞书/邮件已暂停，不再验收推送到达**） |

---

## 四、风险清单与回退

| 风险 | 等级 | 缓解 / 回退 |
|---|---|---|
| 「云电脑」仍 Beta 灰测，能力不稳 | 高 | 前置确认 0.1 不通过则整体暂停 |
| 云端沙箱无 Python / 外网 | 高 | 0.3/0.4 不通过则方案重估 |
| 云端文件不持久化，去重基准丢失 | 高 | 采用「GitHub 为状态源」模式，每次 clone/pull + push |
| 凭证在云端泄露 | 高 | 只走连接器/环境变量；prompt 与仓库零 secret |
| 云端首期静默出错（空日报/重复收录） | 中 | 双轨过渡 2–3 期 + 五审 + sha 回读 |
| GitHub 连接器授权票据本地化，云端失效 | 中 | 直接改用 HTTPS + `GITHUB_TOKEN`（`push_verify.py` 已适配），阶段 2 实测 |
| 本地这套 git 协同被云端覆盖冲突 | 中 | 过渡期禁用本地定时任务，只允许单侧触发 |

---

## 五、工作量估算（供排期）

| 阶段 | 预估耗时 | 依赖 |
|---|---|---|
| 0 前置确认 | 0.5 天 | 苏老师账号配合 |
| 1 仓库上云 | 0.5 天 | 资产库上传/关联 |
| 2 凭证改造 | 1 天 | 连接器授权 |
| 3 git 协同 | 0.5 天 | 阶段 2 |
| 4 技能+prompt | 0.5 天 | 阶段 1 |
| 5 试跑+双轨 | 2–3 天（跨 2–3 期） | 全部 |

---

## 六、待实测清单（写清单时无法确证，执行时必须逐条落地）

1. **云端沙箱 Python 环境**：`python3 --version` 是否 ≥3.9，`requests` 是否已装或可 `python3 -m pip install`（`tools/` 只用标准库，但 `harvest.py`/`screen.py` 依赖 `requests`）。
2. **云端沙箱 git 能力**：是否有 git CLI；能否用 HTTPS + `GITHUB_TOKEN` `git clone/push`；`push_verify.py` 五态判定是否正常。
3. **云端文件持久化**：跨运行期文件是否保留；若不保留，确认「每次 clone/pull + push」模式可落地。
4. **GitHub 授权 / token**：云端任务中 `GITHUB_TOKEN` 是否可读入且不落盘、不进日志（文档提示「个人授权连接器的票据仅保存在成员本地」，故默认走 token 而非连接器）。
5. **外网可达性**：OpenAlex（key 校验）、Crossref、GitHub API 三路在云端是否直连可达，还是需代理（飞书 API 已暂停，不再测）。
6. **`library.db` 重建成本**：云端每次由 28 个池 jsonl 重建 db 的耗时是否可接受。

> 第六节 6 项是**本次规划的诚实边界**：这些必须实测后才能把清单从「规划稿」升级为「可执行方案」。建议先花 0.5 天做完第 0 步 + 第六节 1–4 项，拿到结果再决定是否推进阶段 1–5。
