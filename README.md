# 海洋AI研究日报 · Ocean AI Research Daily Report

面向海洋 AI / 海洋数据科学领域的精选研究简报，覆盖 **9 个方向**，产出 HTML 日报并发布到 GitHub Pages。

- **站点**：https://tianyunsu.github.io/ocean-data-daily-report/
- **仓库**：https://github.com/tianyunsu/ocean-data-daily-report
- **存档**：`posts/` 共 91 期全量存档；最近一期 `2026-11-30`（35 条 / 9 方向 / 期刊会议 18 条 51.4%）
- **运行方式**：**手动触发**（苏老师并非每天使用电脑）；WorkBuddy 自动化 `ai` 自 2026-10-18 起 `PAUSED`，定义保留在 `automations/ai/definition.json`，改回 `ACTIVE` 即恢复调度

> ⚠️ 本仓库**不是**「每日自动生成的一键部署脚本」。内容采集、9 方向归类、跨期去重、
> 五审与记忆写入由 `ocean-daily-report` skill 驱动，手动与自动执行共用完全相同的 6 阶段流程。

---

## 快速接入（其他电脑）

```bash
git clone https://github.com/tianyunsu/ocean-data-daily-report.git
cd ocean-data-daily-report
py -3 -m pip install -r requirements.txt
py -3 sync_skills.py install          # 仓库 -> 用户级 ~/.workbuddy/skills/
py -3 sync_skills.py status           # 应输出两个 [一致]
```

> **命令前缀**：`py -3` 是 Windows 写法；Linux / macOS / 云端沙箱一律换成 `python3`。
> `tools/` 内部用 `sys.executable`，无需改动。

> **2026-12-06 起**：飞书发布（云文档 / 机器人 / 邮件）已全局暂停，
> 日报仍照常发布到 GitHub Pages；恢复须显式指令。详见 [RUNBOOK.md](RUNBOOK.md)。

在 WorkBuddy 中把工作目录设为仓库根目录，然后说 **「执行今天的海洋AI简报」**。
新会话会命中 `ocean-daily-report` skill，按 6 阶段执行。

完整说明：[SETUP_NEW_MACHINE.md](SETUP_NEW_MACHINE.md)（首次配置 / 跨机器一致性 / 定时任务恢复）、
[RUNBOOK.md](RUNBOOK.md)（统一 CLI / 白名单发布 / 推送闭环 / 故障判据）。

---

## 每期标准命令

```powershell
# 执行前：若已装守卫（git config --global core.hooksPath 含 .repo-guard/hooks）先自检，再拉取最新记忆；未装守卫直接 pull + install
if ((git config --global core.hooksPath) -match '\.repo-guard/hooks') { powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.repo-guard\repo-guard.ps1" -Mode preflight -Repos (Get-Location).Path -Pipeline }
git pull origin main && py -3 sync_skills.py install

# 阶段一/二：检索 + 全量池（规则见 skill），填好 data/sections/YYYY-MM-DD.json 后：
py -3 tools/daily.py run --date YYYY-MM-DD
```

`run` 串联 `build → render → publish → review → index → finish`，
最后一步**自动提交并推送**（含远端 sha 回读校验），保证其他电脑看到的仓库始终是最新完整状态。

单独步骤与全部参数见 [RUNBOOK.md](RUNBOOK.md) 第二节。

---

## 工程要点

| 主题 | 做法 |
|---|---|
| 数据源 | `data/sections/YYYY-MM-DD.json` 单一来源；`legacy/` 中 103 个历史按期脚本**只读归档，禁止执行** |
| 发布 | `tools/daily.py publish` **幂等**，重跑不会重复插入首页卡片 |
| 去重 | `posts/` 全量存档为基线，三路机器去重（URL / DOI / 中文片段）+ 相似标题人工复核；索引 `data/items.jsonl` |
| 五审 | `tools/quality.py review` 独立复算；看板 `metrics.html` |
| 站点安全 | CI 用 `tools/build_site.py` **白名单重建** gh-pages（`keep_files: false`），公开面只含 HTML/CSS/页面目录，不含源码、记忆、池数据、凭证 |
| 推送 | `tools/push_verify.py` 用只读 GitHub API 回读 sha 判定，避免 TLS EOF / 502 造成的误判与重复补推 |
| 通知 | `tools/notify.py` 把「未配置凭证」显式建模为 `DISABLED`，不阻断 Pages 发布 |
| 记忆 | `.workbuddy/memory/MEMORY.md`（每日必需）、`ARCHIVE.md`（历史台账）、当日日志、双路径自动化摘要 |

**内容规则不变**：≤14 天优先（>60 天删除，arXiv 按 v1 首发日）、每方向 3–5 条、
合计 27–45 条、期刊/会议占比 ≥40%、arXiv ≤50%、宁缺不凑数。
出刊节奏与时效窗口冲突按苏老师决定**暂不调整**。

---

## 目录结构

```
├── tools/              统一 CLI、质量工具、白名单发布、推送校验、通知
├── data/sections/      当期唯一数据源（入库）
├── data/pool/          L0 全量采集池 jsonl（正式文件入库）
├── data/items.jsonl    结构化去重索引（可幂等重建）
├── posts/              全量 91 期日报存档（去重基线）
├── daily_reports/      阶段三源文件
├── weekly/             L3 前沿周报
├── legacy/             历史按期脚本（只读）
├── tmp/                临时产物（gitignore）
├── .workbuddy/memory/  记忆体系（日志 / MEMORY / ARCHIVE / 自动化摘要）
├── .workbuddy/skills/  skill 仓库副本
├── .github/workflows/  main → gh-pages 白名单部署
├── RUNBOOK.md          工程运维手册
└── SETUP_NEW_MACHINE.md 跨机器接入指南
```

---

## 测试

```bash
py -3 -m unittest discover -s tests -v
```

仅标准库，覆盖数据源一致性、质量闸门、幂等发布、五审复算、索引 schema、
凭证扫描、白名单构建。

---

**最后更新**：2026-12-05（工程化改造）
