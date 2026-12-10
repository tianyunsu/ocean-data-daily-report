# RUNBOOK · 海洋AI日报工程运维手册

> 本文件是**工程侧**权威说明；内容规则、9 方向定义、检索策略、质量标准仍以
> `.workbuddy/skills/ocean-daily-report/SKILL.md` 为唯一权威源。
> 2026-12-05 工程化改造落地：统一 CLI、数据外置、幂等发布、白名单 CI、推送闭环、质量工具。
> **出刊节奏与 ≤14 天时效窗口按苏老师决定保持原样，本手册不作任何调整。**

---

## 一、环境准备

| 项 | 值 |
|---|---|
| Python | 3.9+；Windows 用 `py -3`，Linux / macOS / 云端沙箱用 `python3`（等价，`tools/` 内部用 `sys.executable`） |
| 第三方依赖 | `requests>=2.28`（采集/筛选/通知）；`tools/` 与 `tests/` **只用标准库** |
| 安装 | `py -3 -m pip install -r requirements.txt` |
| 凭证 | `_openalex_key.txt`、`_feishu_credentials.env` 均为**本地文件、gitignore、绝不入库**；飞书凭证统一走 `_feishu_auth.get_app_credentials()` |
| git 身份 | 仓库级 `git config user.email sutiany@163.com` / `user.name tianyunsu`（勿用 `--global`） |
| 仓库 | `https://github.com/tianyunsu/ocean-data-daily-report` |
| 站点 | `https://tianyunsu.github.io/ocean-data-daily-report/` |

新机器首次配置见 `SETUP_NEW_MACHINE.md`。

---

## 二、统一 CLI（`tools/daily.py`）

数据源是唯一的 `data/sections/YYYY-MM-DD.json`（9 方向 `sections`，每方向 3–5 条），
HTML 模板是唯一的 `tools/_template_gen_html.py`。**不要再复制 `build_daily_MMDD.py`。**

| 命令 | 作用 |
|---|---|
| `init --date …` | 生成 9 方向空骨架 JSON |
| `build --date …` | 用 AST 定位赋值区间，把 `SECTIONS` 注入 `feishu_write_doc.py`（禁用跨节正则，11-05 事故） |
| `render --date …` | build + 用模板生成 `daily_reports/海洋AI简报_YYYY-MM-DD.html`；断言无 `'badge':` 源码污染、页眉日期/星期正确 |
| `publish --date …` | 复制 `posts/YYYY-MM-DD.html`，**幂等**收敛 `index.html` / `archive.html` 每期恰好一次 |
| `review --date …` | 委派 `tools/quality.py review`（五审独立复算） |
| `index --date …` | 委派 `tools/quality.py index`（去重索引 + 趋势看板） |
| `finish --date …` | **执行完成即提交更新**：`git add -A` + commit + `push_verify.py` 回读 sha |
| `run --date …` | 串联 build → render → publish → review → index → finish |
| `--no-push` | `finish` 只提交不推送（网络中断时保住本地提交） |
| `--message "…"` | **工程改造提交**（skill / 工具 / 记忆 / 文档类改动）：自定义 commit message，**无需当期 `data/sections/YYYY-MM-DD.json`**，跳过日报质量闸门 |

规模与质量闸门在 `summary()` 里硬断言：27–45 条、每方向 3–5 条、期刊/会议占比 ≥40%。
**日报提交**（`finish` 不带 `--message`）强制校验；**工程改造提交**（带 `--message`）不走该闸门——
12-06 修复了此前「改一个工具脚本也必须伪造当期 sections 才能提交」的问题，单测 `TestFinish` 覆盖两种路径。

### 幂等发布说明

旧 `publish_MMDD.py` 有 `if 卡片已存在: SystemExit`，改内容重跑前必须
`git checkout HEAD -- index.html archive.html`。新版 `publish` 用 `_dedup_blocks()`
先按 marker 切块收敛重复，再判断是否插入，**任意次重跑结果一致**，无需回滚。

---

## 三、质量工具（`tools/quality.py`）

| 命令 | 产出 |
|---|---|
| `--date … review` | `tmp/review_DATE.txt`：时效、归类、三路去重、相似标题提示、首页 URL、源码污染；不通过返回 1 |
| `--date … index` | `data/items.jsonl`（全量条目：规范化 URL / DOI / 标题指纹）、`data/metrics.jsonl`（逐期条数/占比/日期范围）、`metrics.html`（近 30 期趋势看板） |
| `--date … check` | 只做去重预检，快速判断候选是否重复 |

三路去重：URL 集合差（规范化后）、DOI 尾段、纯中文连续段 `[一-龥]{8,}`。
另加 `difflib` 相似标题提示（阈值 0.62），用于人工识别「同一项目换报道链接」
和「同一波官方发布多期报道」——这类语义重复机器三路查不到（11-30 实证 3 例）。

> `data/items.jsonl` 是跨机器共用的结构化去重索引，随仓库提交；
> 也可用 `quality.py index` 从 `posts/` 全量幂等重建。

---

## 四、通知链路（`tools/notify.py`）

> **2026-12-06 苏老师决定：飞书发布（云文档 / 机器人 / 邮件）全局暂停。**
> 日报仍照常发布到 GitHub Pages；本节记录的是「暂停后仍保留、需显式开启才恢复」的通道，
> **不是每期必做步骤**。暂停属正常状态，不得在当日日志记为「飞书推送失败」。

阶段四只需运行 `py -3 tools/notify.py --date …` 输出 `DISABLED` 留痕，
**不得执行** `feishu_write_doc.py`、`run_daily_report.py` 或任何邮件发送脚本。
`feishu_write_doc.py` 仅作为 `tools/daily.py build` 注入 `SECTIONS` 的数据载体保留。

| 通道 | 凭证（仅恢复时相关） | 当前状态 |
|---|---|---|
| 飞书云文档 | `FEISHU_APP_ID` + `FEISHU_APP_SECRET`，或本地 `_feishu_credentials.env` | 暂停 |
| 飞书机器人 | `FEISHU_WEBHOOK_URL` | 暂停 |
| 邮件 | `REPORT_EMAIL_SENDER` + `REPORT_EMAIL_PASSWORD` | 暂停 |

- `OCEAN_CHANNELS=off`（**默认**）：全部 `DISABLED`，exit 0，写 `tmp/channels_DATE.txt` 留痕，**不阻断 Pages 发布**。
- `OCEAN_CHANNELS=auto`：按凭证自动判定，仅作恢复前过渡。
- `OCEAN_CHANNELS=on`：强制启用，缺凭证报 `MISSING`（exit 2）；**须苏老师显式指令 + 配齐凭证**。
- 恢复时才有凭证才委派 `run_daily_report.py`（已改为按仓库根解析 HTML 路径，去掉旧机器硬编码）。
- ⚠️ 飞书 App Secret 曾在公开仓库历史中以明文出现（12-06 `066ab60` 已删当前文件），
  **恢复推送前必须先在飞书开放平台轮换该 Secret**；历史无法抹除，删文件不等于撤销泄露。

---

## 五、GitHub Pages 白名单发布

`.github/workflows/deploy-main.yml` 在 push 到 `main` 时：

1. checkout `main`；
2. 从 `gh-pages` **稀疏检出** `supplement/` 的 HTML（补充日报子站只存在于该分支）；
3. `python3 tools/build_site.py --out _site --preserve _ghp` 构建白名单目录；
4. `peaceiris/actions-gh-pages@v4` 以 `keep_files: false` **全量替换** `gh-pages`。

白名单只允许：根级 `*.html/*.css/*.xml` + `robots.txt` + `.nojekyll`、
`posts/**/*.html`、`weekly/**/*.html`、`supplement/**/*.html`。
`build_site.py --verify` 终检 `_site` 内不得出现 `.py/.js/.json/.jsonl/.md/.log/.env` 或隐藏目录。

> **为什么必须全量替换**：旧 workflow 用 `publish_dir: .` + `exclude_assets` 黑名单，
> 实测 gh-pages 累计公开 1588 个文件，含 `.workbuddy/memory/*.md` 记忆、309 个 `.py`、
> 22 个 `.jsonl`、`node_modules` 353 个文件、`_feishu_auth.py`。黑名单永远追不上新增类型。
> `keep_files: false` 会在首次新 workflow 运行时一次性清掉全部历史污染。
> 本地预演：`py -3 tools/build_site.py --out _site`（`_site/`、`_ghp/` 已 gitignore）。

补充日报导航链接由 `build_site.py` 幂等注入（仅当 `supplement/index.html` 存在），
替代原先 CI 里的 `sed -i` 硬注入。

---

## 六、推送闭环（`tools/push_verify.py`）

11-24 / 11-30 两次事故固化为代码：

- `git push` 或 `ls-remote` 报 TLS EOF / 502 / `Empty reply` **既不等于失败也不等于成功**；
- 判据唯一：只读 `GET api.github.com/repos/tianyunsu/ocean-data-daily-report/commits/main`
  回读远端 sha，与本地 `HEAD` 比对，一致即已同步，**禁止重复补推**；
- 不一致且重推仍落后 → 判「真实推送失败」，保住本地提交，输出「待补推」并返回 1；
- Windows TLS 后端与本地代理不兼容时，push 必须同时带
  `-c http.version=HTTP/1.1 -c http.sslBackend=openssl`（单独任一均失败）。

```bash
py -3 tools/push_verify.py --date YYYY-MM-DD
py -3 tools/push_verify.py --no-push          # 仅比对，不推送
```

**第三种形态（2026-12-05 实证）**：首轮 3 次 push 均报 `OpenSSL unexpected eof` /
`CONNECT tunnel 502`，API 回读远端落后 → 判真实失败，保住本地提交、不重复补推。
第二轮第 1 次 push `exit=0`（`247dc8b..f32f4ba main -> main`），**但紧接着的 API 回读
仍显示旧 sha**（缓存 / 限流滞后）；第 2 次 push 又报 502，随后回读与本地 HEAD 一致
→ 结论「推送成功」。教训：**push 的 exit code 与单次回读结果都不能单独作结论**，
必须循环回读直到 sha 一致或耗尽重试；`push_verify.py` 已内置该循环，并在 API 限流时
自动回退 `git ls-remote` 只读通道。

**2026-12-06 升级：三态判定 + token 适配**。原先只分「相等 / 不等」，会把
「远端领先（另一台机器已提交）」误判成「待补推」，随后 `git push` 被
non-fast-forward 拒绝、重试到底又误报「真实推送失败」。现在用
`git merge-base --is-ancestor` 判 `synced / ahead / behind / diverged / unknown`：
`behind` 或 `diverged` **直接拒绝 push** 并提示 `git pull --rebase`；
主通道改为实时的 `git ls-remote`（API 回退，因 12-05 实证 API 有缓存滞后）。
云端可设 `GITHUB_TOKEN`，脚本以 `http.extraheader` 传递，
不写入 remote URL、不落盘、输出自动脱敏。

**每次执行完成由 `daily.py finish` 自动调用**，无需手工记忆判据。

---

## 七、回归测试

```bash
py -3 -m unittest discover -s tests -v
```

覆盖：外置 JSON 与 `legacy/build_daily_1130.py` 的 `SECTIONS` 逐字一致（信息零丢失）、
质量闸门、幂等发布不改变 `index/archive`、五审复算通过、索引 schema、`tools/` 无硬编码凭证、
白名单构建无敏感文件。仅标准库，可离线运行。

---

## 八、目录职责

| 路径 | 职责 |
|---|---|
| `data/sections/` | **当期唯一数据源**（入库，跨机器复用） |
| `data/pool/YYYY-MM-DD.jsonl` | L0 全量采集池（正式文件入库，保证跨机器同池） |
| `data/items.jsonl` / `data/metrics.jsonl` | 结构化去重索引 / 跨期指标（入库，可重建） |
| `posts/` | **全量 91 期存档，去重脚本必扫全量** |
| `daily_reports/` | 阶段三源文件 |
| `legacy/` | 103 个历史按期脚本，**只读归档，禁止执行** |
| `tmp/` | 临时产物（gitignore，根目录不再散落） |
| `tools/` | 统一 CLI 与质量/发布/通知/推送工具 |
| `.workbuddy/memory/` | `MEMORY.md`（每日必需）、`ARCHIVE.md`（历史台账）、当日日志、双路径自动化摘要 |
| `.workbuddy/skills/` | skill 仓库副本（`sync_skills.py` 双向同步） |

---

## 九、标准执行顺序（手动与自动完全一致）

```powershell
# 阶段零：若已装守卫（git config --global core.hooksPath 含 .repo-guard/hooks）先自检，再 pull + install
if ((git config --global core.hooksPath) -match '\.repo-guard/hooks') { powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.repo-guard\repo-guard.ps1" -Mode preflight -Repos (Get-Location).Path -Pipeline }
git pull origin main && py -3 sync_skills.py install

# 阶段一 / 二：检索、harvest、screen、来源矩阵打卡（规则见 SKILL.md）

# 阶段三 / 四 / 五 / 六（写完记忆后）
py -3 tools/daily.py run --date YYYY-MM-DD
```

`run` 会自动完成 build → render → publish → review → index → finish（含提交 + 推送 + sha 回读）。
飞书/邮件通道用 `py -3 tools/notify.py --date …` 单独执行（缺凭证自动 DISABLED）。
周报触发规则不变：周日或距上期 ≥7 天。

> 执行完成后**远端仓库即为最新完整状态**（代码 + 经验 + 记忆），
> 其他电脑先 `git pull` 查看仓库，即可接着执行下一期。
