# 海洋 AI 日报 · 云端定时任务 Prompt（自足版）

> 用途：粘贴到 WorkBuddy 项目内「定时任务」的提示词输入框，来源选「项目」或「云端」。
> 原则：**自足、零本地路径、以 GitHub 仓库为唯一状态源**。运行环境看不到本机文件，一切状态与代码均从 GitHub 拉取、执行后回推。
>
> **2026-12-06 更新**：① 飞书发布（云文档 / 机器人 / 邮件）全局暂停；
> ② prompt 不再内联流程规则，一律引用 skill（消除第三份流程副本）；
> ③ 云端为 Linux，命令用 `python3`；④ GitHub push 支持 `GITHUB_TOKEN`。

---

## 一、粘贴用 Prompt（可直接复制）

```
你是「海洋AI研究日报」的自动生成 Agent。请生成今日的日报。

【第一步：准备环境】
1. 用 git 把仓库克隆/拉取到当前工作目录：
   - 若目录中已有该仓库，执行 git pull origin main；
   - 否则执行 git clone https://github.com/tianyunsu/ocean-data-daily-report.git
2. 在仓库内配置仓库级 git 身份（勿用 --global）：
   - git config user.email sutiany@163.com
   - git config user.name tianyunsu
3. 命令前缀：本环境为 Linux，一律用 python3（本地文档里的 py -3 是 Windows 写法，勿照抄）。
4. 加载 .workbuddy/skills/ocean-daily-report/SKILL.md 作为唯一权威流程；
   若项目内已上传同名技能，则以项目技能为准。
   6 阶段、9 方向、质量标准、去重口径、时效规则全部以该技能及其 references/ 为准，
   不得凭本 prompt 自行推断或简化。

【第二步：执行日报（严格按技能 6 阶段）】
按 skill「工程化执行入口」映射表执行，把表中的 py -3 换成 python3：
- 阶段0：git pull 最新 + 同步技能副本一致
- 阶段1：顶会/IEEE 初筛（IEEE 组必须跑 Crossref created 通道）
- 阶段2：harvest + screen + 来源矩阵打卡
- 阶段3：tools/daily.py build + render
- 阶段4：tools/daily.py publish（+ notify 留痕）
- 阶段5：tools/quality.py review（五审）
- 阶段6：记忆写入 + tools/daily.py finish（提交并回读 sha，必做）

【第三步：发布范围（2026-12-06 苏老师决定）】
- 只发布到 GitHub Pages（posts/ + index.html + archive.html）。
- 飞书云文档 / 飞书机器人 / 邮件一律暂停：不得执行 feishu_write_doc.py、
  run_daily_report.py 或任何邮件发送脚本。
  feishu_write_doc.py 仅作为 tools/daily.py build 注入 SECTIONS 的数据载体。
- tools/notify.py 默认 OCEAN_CHANNELS=off，输出 DISABLED 并留痕即可；
  非经明确指令不得设为 on。
- 飞书发布暂停属正常状态，不要记为失败。

【第四步：凭证读取】
- OpenAlex key：优先读环境变量 OPENALEX_API_KEY；无则回退 page= 翻页（降级可用）。
- GitHub push：优先读环境变量 GITHUB_TOKEN（tools/push_verify.py 以
  http.extraheader 方式使用，不写入 remote URL、不落盘、不进日志）；
  无则由 GitHub 连接器授权。
- 禁止硬编码任何凭证；凭证一律从环境变量或连接器读取。
- 不再读取任何飞书凭证。

【第五步：输出与回推】
- 产出 daily_reports/海洋AI简报_YYYY-MM-DD.html 与 posts/YYYY-MM-DD.html。
- git commit + push 回 GitHub（用 tools/push_verify.py 的 sha 回读判据，禁止重复补推；
  若提示远端领先，先 git pull --rebase 再重试，不得强推）。

【第六步：异常处置】
- 凭证缺失 → 记录 DISABLED，继续主流程。
- 外网不可达 → 记录失败原因，绝不臆造内容。
- 任何阶段失败 → 在记忆里留痕，保证已完成的提交不丢失。
```

---

## 二、设计说明（给苏老师看，不必粘进任务）

| 设计点 | 说明 |
|---|---|
| 以 GitHub 为状态源 | 云端沙箱文件持久化未知，故每次运行 clone/pull → 出报 → push，去重基准、记忆、数据池始终以 GitHub 为准 |
| 零本地路径 | 全文无 `C:\Users\...` 等本机路径，符合云端沙箱「访问不了本机文件」的约束 |
| skill 是唯一权威源 | prompt 不内联任何流程规则，避免与 SKILL.md / MEMORY.md 形成第三份副本产生漂移；skill 从 clone 的仓库或项目资料加载 |
| python3 | 云端为 Linux，`py -3` 是 Windows Python Launcher，不可用 |
| 飞书发布暂停 | 2026-12-06 决定；`notify.py` 默认 off，恢复须显式 `OCEAN_CHANNELS=on` + 配齐凭证 |
| 凭证两段式降级 | OpenAlex 无 key 可 page= 降级；GitHub 用 `GITHUB_TOKEN` 或连接器 |
| 推送到查看端 | 项目来源可开启「消息推送到企业微信」，结果自动推群 + 交付物进项目资料库 |

## 三、定时规则（在界面里配，不放 prompt）

- 频率示例：每天 09:00（`FREQ=DAILY;BYHOUR=9;BYMINUTE=0`）
  - ⚠️ **出刊节奏与 ≤14 天时效窗口仍冻结**（苏老师 12-05 决定：非每天使用电脑）。云端是否启用日更属**待拍板事项**，本轮未改；未拍板前保持手动触发，勿直接启用。
- 来源：选「项目」（推荐，可推企微）或「云端」（不能推企微、不能访问本机文件）
- 权限：完全访问（无人值守免确认）
- 挂载：`ocean-daily-report` 技能 + GitHub 授权 / `GITHUB_TOKEN`（**飞书连接器因发布暂停不再需要**）
- 注：项目级「推送到企业微信」是 WorkBuddy 平台自带的任务结果通知，与已暂停的飞书云文档 / 飞书机器人 / 邮件三条发布通道无关；`tools/notify.py` 仍应输出 `DISABLED`。
