---
name: ocean-daily-report
description: >
  海洋AI研究日报生成技能。当用户要求"执行海洋AI研究日报"、"生成海洋日报"、"出今天的日报"
  或类似表达时使用。该技能覆盖 9大方向（海洋AI、数字孪生、可视化、数据质量、数据处理、
  数据管理与共享、航次科考、数据中心、工具资源）的内容搜集、去重、HTML生成、GitHub Pages发布、
  以及质量审查（链接验证+时效性审计）的完整流程。新用户首次使用时须先建立路径映射
  （见 references/file_locations.md），技能本身不依赖硬编码路径。
  另含 **L3 前沿周报（含综述板块）**：当用户说"生成前沿周报"、"跑周报综述"、"出本周综述"、
  "注入综述"、"更新周报" 时使用同一条流水线（`weekly_report.py`），详见「L3 前沿周报与综述板块」。
agent_created: true
---

# 海洋AI研究日报生成技能

## 概述

本技能为"海洋AI研究日报"任务提供完整的可重复工作流：从内容搜集到质量审查。日报覆盖 9 大方向，
**每方向 3-5 条**精选动态，**全日报 27-45 条**（某方向确无新内容时可为 0，见「常见陷阱 1」宁缺不凑数）。
产出物为 HTML 简报，发布到 GitHub Pages。

> **2026-12-06 苏老师决定：飞书发布（云文档 / 机器人 / 邮件）全局暂停**，Pages 发布不受影响。
> 阶段四不得执行 `feishu_write_doc.py` / `run_daily_report.py` / 邮件脚本；恢复须显式开启，见「工程化执行入口」。

## 前置条件

首次使用前，在 workspace MEMORY.md 中记录以下角色的实际路径（参见 `references/file_locations.md`）：

- `$DATA_SOURCE` — 日报数据源文件（`feishu_write_doc.py`，含 `SECTIONS = [...]` 占位）
- `$GH_REPO` — GitHub Pages 仓库根目录
- `$PYTHON` — Python 解释器路径

不需要预置 `build_daily.py` 和 `gen_html.py`，这些脚本可在生成时动态创建。

### 新用户初始化（三步走）

**Step 1 — 获取技能**：将技能目录复制到 `~/.workbuddy/skills/ocean-daily-report/`。

**Step 2 — 建立映射**：在 workspace MEMORY.md 中填写角色→路径映射。

**Step 3 — 初始化骨架文件**：

```
① 复制数据源模板：
   cp assets/template_feishu_write_doc.py → $DATA_SOURCE 路径
   （此文件含 9 方向 SECTIONS 占位 + feishu/docx 辅助函数）

② 初始化 GitHub Pages 仓库：
   python scripts/init_gh_repo.py $GH_REPO
   （自动创建 posts/、index.html、archive.html、style.css、.gitignore）

③ 关联远程仓库并首次推送：
   cd $GH_REPO
   git remote add origin <你的GitHub仓库URL>
   git add . && git commit -m "init: 海洋AI日报站点骨架"
   git push -u origin main

④ 在 GitHub repo 的 Settings → Pages 中：
   Source: Deploy from a branch
   Branch: main / (root)
```

完成后即可正常执行日报生成任务。

## 重要：本技能为手动/自动共享指令源（权威唯一来源）

本 skill 是**手动执行和自动化执行共用的唯一权威指令源**。无论以何种方式触发日报生成，都必须：
- 加载本 skill（自动化：阶段0强制加载；手动：对话开始时加载）
- 读取 `$WORKSPACE/.workbuddy/memory/MEMORY.md` 获取去重基准
- 执行完成后**严格按阶段六写入以下全部记忆文件**（手动与自动完全一致，不可因触发方式不同而产生差异）
- 如发现有新经验/新规则，同步更新本 skill 和 MEMORY.md

⚠️ **一致性铁律**：手动执行 ≠ 简化执行。手动触发的日报必须产出与自动化定时运行**完全相同**的工件与记忆文件，包括 `daily_reports/海洋AI简报_YYYY-MM-DD.html`、`posts/YYYY-MM-DD.html`、`.workbuddy/memory/YYYY-MM-DD.md`、以及 `MEMORY.md` 去重基准更新。任何"跳过某步"的做法都会造成记忆断层，必须避免。**飞书文档自 2026-12-06 起暂停，不属必需产出物**。

⚠️ **跨机器铁律**（多台电脑执行时必须遵守）：记忆随 git 仓库同步，skill 随 `sync_skills.py` 同步。

1. **阶段零（执行前置，每次必做）**：① 若 `git config --global core.hooksPath` 的输出包含 `.repo-guard/hooks`，先在仓库根目录运行 `powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.repo-guard\repo-guard.ps1" -Mode preflight -Repos (Get-Location).Path -Pipeline`。出现 `[FAIL]` 就停下报告 TY；出现同日 `[WARN]`，按 `%USERPROFILE%\.repo-guard\注意事项.md` 第六节处理。② 再运行 `git pull origin main` 和 `py -3 sync_skills.py install`。③ 没有装守卫的情况（包括云端环境）跳过 ①，直接执行 ②；云端助理提交时，末尾要写 `Machine: cloud-assistant`。**未拉取最新记忆就开始检索 = 去重基准过期 = 必然重复收录**。
2. **阶段六收尾**：记忆写入后必须 `git push origin main`，否则另一台机器下次执行会漏掉本期条目。
3. **禁止两台机器同一天并行执行**，会造成 git 冲突与内容重复。
4. skill 若在非主力机上被修改，需 `python sync_skills.py collect` 回收进仓库后 push，否则改动丢失。
5. 新机器完整配置步骤见仓库根目录 `SETUP_NEW_MACHINE.md`。
6. **跨午夜重检**：若流水线运行跨过午夜，在阶段六 `finish` 之前重新跑一次第 ① 步的开工自检（守卫只认当天的自检记录）。

## 工作流总览

完整的日报生成分为 **6 个阶段**，按顺序执行，不得跳过：

### 工程化执行入口（2026-12-05 起生效，命令以此节为准）

> 本节由苏老师 2026-12-05「按照你的建议修改」落地。**6 个阶段、9 方向、内容质量规则、
> ≤14 天时效窗口、出刊节奏一律不变**（出刊节奏与时效窗口冲突按苏老师决定暂不修改），
> 只把「每期复制脚本 + 人工守规则」固化为统一 CLI 与幂等流程。下文各阶段中
> `build_daily_MMDD.py` / `gen_html_MMDD.py` / `publish_MMDD.py` 的描述保留作语义参考，
> **实际命令以本节映射表为准**。完整工程细节见仓库根目录 `RUNBOOK.md`。

| 阶段 | 统一入口 | 说明 |
|---|---|---|
| 阶段零 | 先自检（若 `git config --global core.hooksPath` 含 `.repo-guard/hooks`）：`powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.repo-guard\repo-guard.ps1" -Mode preflight -Repos (Get-Location).Path -Pipeline`，再 `git pull origin main` + `py -3 sync_skills.py install` | 未装守卫（含云端环境）跳过自检直接 pull/install；未拉取即检索 = 去重基准过期 |
| 阶段一/二 | `py -3 harvest.py --date YYYY-MM-DD --days 14`、`py -3 screen.py`、`py -3 stage1_ieee_crossref.py --start … --end …` | 检索与池采集逻辑不变，IEEE 必走 Crossref created 通道 |
| 阶段三 | `py -3 tools/daily.py build --date …` → `render --date …` | 数据源统一为 `data/sections/YYYY-MM-DD.json`；`build` 用 AST 定位 `SECTIONS` 赋值区间注入 `feishu_write_doc.py`，禁用跨节正则 |
| 阶段四 | `py -3 tools/daily.py publish --date …`、`py -3 tools/notify.py --date …`（仅留痕） | `publish` 幂等（重跑不重复插卡，无需 `git checkout` 回滚）；**飞书发布 2026-12-06 起暂停**，`notify.py` 默认 off 输出 `DISABLED`，不得执行飞书/邮件脚本 |
| 阶段五 | `py -3 tools/quality.py --date … review`、`py -3 tools/quality.py --date … index` | 五审独立复算 + 结构化去重索引 `data/items.jsonl` + 跨期看板 `metrics.html` |
| 阶段六 | 记忆写完并执行核对后 `py -3 tools/daily.py finish --date …` | **执行完成即提交更新**：`git add -A` + commit + `tools/push_verify.py` 回读远端 sha（苏老师 2026-12-05 要求，便于其他电脑先查看仓库再执行） |

一键串联：`py -3 tools/daily.py run --date YYYY-MM-DD`
（build → render → publish → review → index → finish）；`--no-push` 只提交不推送。

**新增铁律**：

1. 历史按期脚本已冻结在 `legacy/`，**只读归档，禁止执行**，禁止再复制新的 `build_daily_MMDD.py`。
2. `tools/push_verify.py` 是推送判据唯一实现：`ls-remote` / push 报 TLS EOF / 502 既不等于失败也不等于成功，
   必须用只读 `GET api.github.com/repos/tianyunsu/ocean-data-daily-report/commits/main`
   回读远端 sha 与本地 HEAD 比对，一致即已同步，**禁止重复补推**（11-24 / 11-30 实证）。
3. 公开站点发布走 `.github/workflows/deploy-main.yml` 的**白名单重建**（`tools/build_site.py`）：
   只有根级 `*.html/*.css/*.xml`、`posts/`、`weekly/`、`supplement/` 的 HTML 会被发布；
   `.workbuddy/memory/`、`data/pool/*.jsonl`、`*.py`、`legacy/`、`tmp/` 一律不得出现在 gh-pages。
4. 出刊节奏与 ≤14 天窗口**保持原样**；期刊占比 ≥40%、待拍板事项不擅自改动。
5. 换机器执行前先 `git pull` + `sync_skills.py install`，执行后 `finish` 自动提交更新；
   新机器完整配置见 `SETUP_NEW_MACHINE.md`。
6. **飞书发布 2026-12-06 起全局暂停**：阶段四只做 `publish`，`notify.py` 默认 off 判 `DISABLED`；
   不得执行 `feishu_write_doc.py` / `run_daily_report.py` / 邮件脚本；恢复须苏老师显式指令 +
   `OCEAN_CHANNELS=on` + 配齐凭证 + **先轮换飞书 App Secret**（历史明文泄露无法靠删文件撤销）。
   暂停不得记为失败。详见 `RUNBOOK.md` 第四节。
7. **命令前缀跨平台**：`py -3` 为 Windows 写法，Linux/macOS/云端一律用 `python3`；
   下文与 RUNBOOK 中的 `py -3` 按平台等价替换，`tools/` 内部已用 `sys.executable` 无需改。


### 阶段一：顶会论文与 IEEE 期刊检索（强制，不可跳过）

⚠️ **此阶段是 2026-07-31 质检后发现的最大盲区，必须在所有常规检索之前执行。**

**必须检索以下 23 个顶级会议 + IEEE 学术期刊**中与海洋/地球科学相关的 2026 年论文：

**第一梯队（高相关，10个）**：CVPR、ICCV、ECCV、NeurIPS、ICML、ICLR、AAAI、IJCAI、CoRL、MICCAI
**第二梯队（中相关，7个）**：ACL、EMNLP、NAACL、COLM、UAI、COLT、MLSYS
**第三梯队（低相关但纳入，6个）**：INTERSPEECH、IWSLT、NDSS、USENIX-Fast、USENIX-Sec、OSDI
**IEEE 学术期刊（强制，每期必查）**：JOE、TGRS、GRSL、JSTARS、GRSM（高相关）；T-RO、RA-L、TNNLS、TIP（方法迁移）。详见下文"IEEE 学术期刊清单"。

> ⚠️ **IEEE 期刊必须走 Crossref created-date 通道（2026-11-04 新增，堵住结构性盲区）**
> OpenAlex 对 IEEE 期刊的 `publication_date` 做了**年份塌缩**——TGRS 2026 全部记录的
> `publication_date` 都是 `2026-01-01`（`created_date`/`updated_date` 也不等于首发日）。
> 后果是**任何基于 `from_publication_date` 的窗口检索对 IEEE 期刊恒返 0**，
> 这些刊的论文结构性无法进入日报（10-21 / 11-02 / 11-04 三期 IEEE 组全 0 均源于此，
> 此前一直误记为"日期塌缩导致 count=0"，未意识到是**永久漏检**）。
>
> **强制做法**：先跑
> ```bash
> py -3 stage1_ieee_crossref.py --start <窗口起> --end <窗口止>
> ```
> 该脚本按 `filter=issn:<issn>,from-created-date:...,until-created-date:...` 拉 Crossref
> （`created` = DOI 注册日 ≈ 首发日），再按海洋关键词筛标题、用 OpenAlex 按 DOI 补摘要。
> 实测 2026-10-21~11-04 窗口：9 刊 `total=473 / ocean_hits=38`，而 OpenAlex 日期窗口为 **0**。
> 佐证案例：`10.1109/TGRS.2026.3708338`（KunPeng 全球海洋环境模型，首发 2026-06-30、
> 有完整摘要）就是这样被漏掉的——苏老师 2026-11-04 抽查时发现，见 `MEMORY.md`
> 「漏检核查与已知盲区」。

检索方法（每种都必须使用）：
1. **OpenReview**: `"ocean" OR "marine" OR "underwater" site:openreview.net`
2. **CVF Open Access**: https://openaccess.thecvf.com/search (搜索 underwater, marine, ocean)
3. **ACL Anthology**: https://aclanthology.org/search
4. **DBLP**: https://dblp.org/search?q=ocean+marine+underwater
5. **Papers with Code**: https://paperswithcode.com/search?q=ocean+marine+underwater
6. **Google Scholar**: `"<CONFERENCE> 2026" ocean OR marine OR underwater`
7. **WebSearch 通用**: 针对每个会议搜索 `CVPR 2026 underwater marine ocean` 等
8. **IEEE Xplore**: https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=ocean%20marine%20underwater （或 `site:ieeexplore.ieee.org ocean marine 2026`），按期刊筛选最近 1-2 期

筛选标准：方法应用型 > 方法可迁移型 > 纯方法型。Workshop/Tutorial 中涉及海洋的也收录。
日期以首次公开可访问日期为准（arXiv v1、OpenReview 公开日、**IEEE Xplore Early Access 日**）。

**此阶段必须产出 ≥5 条初筛结果**，如不足 5 条则扩大关键词（bathymetry, sea surface temperature, ocean current, plankton, coral, seafloor, AUV, ROV, sonar, acoustics, climate, remote sensing, **sea ice, Arctic, polar**）。

> ⚠️ **来源限定（2026-09-20 新增，堵住"arXiv 顶数"漏洞）**：
> 这 ≥5 条中**至少 2 条必须来自会议论文或 IEEE 期刊**（可为 OpenAlex `type:proceedings-article`、
> OpenReview、CVF/ACL Anthology、IEEE Xplore Early Access），**arXiv 预印本不得全额顶数**。
> 若某期确实检索不到会议论文（如 9 月中旬处于顶会周期空档：CVPR 6 月、ICCV 10 月、NeurIPS 12 月、
> IGARSS 7 月、OCEANS 9 月底），**必须用 `harvest.py` 的 `type:proceedings-article` 结果举证**，
> 并在日志写明"本期会议论文确为 0，已举证"。
> 历史教训：2026-09-20 期 IEEE Xplore 零覆盖的同时 arXiv 占比冲到 63%，即此漏洞所致。

常见陷阱：顶会论文日期歧义——以首次公开可访问日期为准，非会议召开日。详见 `references/quality_standards.md` 的"顶会论文日期规则"。

### 阶段二：常规来源检索

1. **读取历史日报**：从 `$GH_REPO/posts/` 读取**最近 12 期**日报（不是只看 5 份或 14 天），解析出已报道的事件/论文/产品，
   构建去重黑名单（同时参考 `$WORKSPACE/.workbuddy/memory/MEMORY.md` 的去重基准）。
   - `supplement` 分支自 2026-06-14 起已停更（最新提交 `4638ad5`），**当前不再纳入去重范围**；
     若该分支将来恢复更新，须重新纳入检查。
2. **逐方向搜索**：对 9 大方向逐一执行 WebSearch/WebFetch，搜索近两周（≤14天）的新内容。
   **每方向目标 3-5 条**；同一方向内若候选多于 5 条，**优先取近 7 天内发布的**（排序权重见
   `references/quality_standards.md` 的"近 7 天优先权重"）。
   预印本优先：arXiv physics.ao-ph, cs.CV, cs.LG；EarthArXiv；ESSOAr。
   ⚠️ **必须同时按下方「来源覆盖矩阵」逐项打卡**——9 方向表只给"主要来源"提示，
   不等于完整来源清单；仅按 9 方向表检索会长期漏掉长尾来源（见该节历史教训）。
   **打卡留痕（强制）**：每检索一组来源，就地记录"来源组 + 用过的关键词 + 命中条数"，
   阶段五据此复核覆盖率。**不得只在事后补写"已全覆盖"。**
3. **时效性预检**：**在搜集阶段**即标记每条素材的发布日期，
   剔除不满足条件的条目（规则见阶段六的 `references/quality_standards.md`）。
   ⚠️ **日期核实**：搜索引擎显示的日期可能是网页索引/修改日期，非原始发布日期。
   对于政策文件、战略计划、国际会议文档等，必须通过内容交叉验证（如摘要中提及的会议年份）
   或多源比对（如 AGRIS、OceanExpert）确认真实发布日期。详见 `references/quality_standards.md` 的"日期核实规则"。
4. **去重确认**：对比历史黑名单 + MEMORY.md 去重基准，剔除重复条目。

### 来源覆盖矩阵（每期必查 · 强制，不得遗漏）

> ⚠️ **历史教训（2026-07-31 迁移丢失，2026-09-15 复盘确认）**
> 2026-07-31 将自动化 prompt 重构为对本 skill 的"**纯委托**"（单一权威源，消除双源漂移）时，
> 原 prompt 中「**检索来源（每次执行必须全覆盖以下所有来源类型，不得遗漏）**」整节
> **没有被迁移进 skill**（初始版本 `3514a0b` 已实测：ProQuest/Semantic Scholar/DOAJ/CNKI/DockerHub/SeaDataNet/ISO/OGC 命中数均为 0）。
> 此后每期（手动+自动）都只在"9 大方向表"的"主要搜索来源"提示下检索，实际收敛为
> **arXiv / MDPI / CMEMS / NOAA / 国内政府网站** 五家，长尾来源连续 12 期零覆盖。
> **本节即为该约束的正式归宿。阶段二必须逐项打卡，阶段五必须复核覆盖率。**
>
> 迁移类教训通用规则：**把一份自包含提示词收敛为"纯委托 skill"时，必须逐条 diff 原提示词的约束清单，
> 确认每一条都在 skill 中有归宿——"精简"不等于"可以丢约束"。**

#### A 组 · 可直接检索（每期必须实际发起检索）

| 来源组 | 具体来源 | 检索方式 |
|--------|---------|---------|
| 预印本 | arXiv（physics.ao-ph / cs.CV / cs.LG）、EarthArXiv、ESSOAr | arXiv API 按 `submittedDate` 倒序；EarthArXiv/ESSOAr 走 `site:` 检索 |
| 学术索引 | Google Scholar、OpenAlex、Semantic Scholar、Crossref | OpenAlex/Crossref 用 API（`verify_paper.py` 已内置）；Scholar/Semantic 用 WebSearch |
| 开放获取聚合 | DOAJ | `site:doaj.org <关键词>` |
| 出版商（可直连） | EGU/Copernicus（Ocean Science、Biogeosciences、GMD、ESSD）、Frontiers、MDPI（RS/JMSE）、Springer Nature 及 Nature 子刊（Nat. Commun./Nat. Clim. Change/Sci. Rep.） | WebSearch + WebFetch；MDPI/Springer 遇 403 改用 `verify_paper.py` |
| 代码与发布 | GitHub Releases、PyPI、conda-forge、DockerHub | `site:github.com/<org>/releases`；PyPI JSON API `https://pypi.org/pypi/<pkg>/json` |
| 数据服务 | Copernicus Marine (CMEMS)、NOAA（NCEI / IOOS / CoastWatch / OceanReports / Okeanos）、PANGAEA、Argo GDAC、SeaDataNet、IODE/IOC-UNESCO、Euro-Argo ERIC、SEANOE | 各站 news / product / dataset 页 WebFetch |
| 标准与治理 | W3C、ISO、OGC、CF Conventions、OceanBestPractices、RDA | WebSearch + 站点 news |
| 中文平台 | 知网 CNKI、万方、维普；中科院/自然资源部/教育部高校发布 | `site:cnki.net`、`site:wanfangdata.com.cn`、`site:cqvip.com`；院所新闻巡检见「补充检索」节 |
| 科技媒体 | 国内：搜狐、腾讯、光明日报、科技日报、中国海洋报、中国科学报、新华网；国际：Eos（AGU）、Oceanography Magazine、MTS Journal | WebSearch |

#### B 组 · 需 API/间接访问（不能直爬，须走替代路径，并在日志注明"经 API 核实"）

| 来源 | 障碍 | 替代路径 |
|------|------|---------|
| Elsevier（ScienceDirect） | 403 反爬 | `verify_paper.py`（Crossref+OpenAlex）+ WebSearch 标题检索 |
| Wiley / AGU（JGR-Oceans、GRL、Earth's Future） | 403 反爬 | 同上；AGU/Eos 新闻稿作补充入口 |
| IEEE Xplore（JOE/TGRS/GRSL/JSTARS/GRSM/RA-L/T-RO/TNNLS/TIP） | 403 反爬 | `verify_paper.py` + `site:ieeexplore.ieee.org`（IEEE 期刊为**阶段一强制项**） |
| Taylor & Francis（J. Operational Oceanography） | 反爬 | `site:tandfonline.com` + `verify_paper.py` |
| SAGE（Progress in Oceanography） | 订阅 | 同上 |
| ACS（ES&T、ACS Earth Space Chem.）/ RSC（ES: Processes & Impacts） | 反爬 | 同上 |
| Science / AAAS | 订阅 + 反爬 | `site:science.org` + `verify_paper.py` |
| ACM Digital Library | 反爬 | `site:dl.acm.org` |
| IOP（Environmental Research Letters） | 反爬 | `site:iopscience.iop.org` |
| **ProQuest** | **商业数据库，无公开入口** | **不可直接检索**；学位论文/灰色文献改由 DOAJ + Google Scholar + 万方 覆盖，并在日志注明"ProQuest 无公开入口，已用 Scholar/DOAJ 替代" |

> B 组的正确用法：**发现 → 用 WebSearch 标题检索定位 → 用 `verify_paper.py` 核实元数据 → 用 WebFetch 复核**。
> 不要因为站点 403 就把整组来源从检索计划里划掉；也不要因为"点不开"就伪造链接（见「常见陷阱 10」）。

#### C 组 · 覆盖自检（阶段五新增，强制）

生成 HTML 后，除链接验证与时效审计外，**必须**执行来源覆盖自检：

1. **统计本期实际来源**：
   ```bash
   grep -oE 'https?://[a-zA-Z0-9._-]+' posts/YYYY-MM-DD.html | sed 's|https\?://||' | sort | uniq -c | sort -rn
   ```
2. **与近 12 期做覆盖率比对**，列出本期**零覆盖的来源组**（A 组 + B 组 + 阶段一的 23 会议/IEEE 期刊）。
3. 对零覆盖组逐条归因，只能落成三类之一：
   - `本期确无新内容`（须已实际检索过）
   - `检索无结果`（须给出用过的关键词）
   - `未检索` → **必须当场补检，不得留到下期**
4. 把覆盖率小结（含零覆盖组与归因）写入当日 `.workbuddy/memory/YYYY-MM-DD.md`。
5. **页脚声明必须与实际来源一致**：HTML 页脚不得硬编码未实际使用的来源
   （历史遗留 `Data sources: arXiv, GitHub, CMEMS, NOAA, CNKI and more` 中的 CNKI 实测从未使用过——
   `gen_html_*.py` 应改为按本期实际域名动态生成页脚，或至少删去未使用的来源名）。
6. **打卡留痕模板**（建议原样复制到当日日志，逐组填写后再写"已覆盖"）：
   ```text
   | 来源组 | 是否检索 | 关键词 | 命中 |
   |--------|---------|--------|------|
   | 预印本 arXiv/EarthArXiv/ESSOAr | Y/N | ... | n |
   | 学术索引 OpenAlex/Crossref/Scholar | ... | ... | n |
   | 出版商（Elsevier/Springer/Wiley/IEEE/T&F/SAGE/ACS/RSC/Science/IOP/MDPI/Frontiers/EGU/ACM） | ... | ... | n |
   | 开放获取 DOAJ | ... | ... | n |
   | 中文平台 CNKI/万方/维普 + 院所官网 | ... | ... | n |
   | 代码与发布 GitHub/PyPI/conda-forge/DockerHub | ... | ... | n |
   | 标准与治理 W3C/ISO/OGC/CF/OceanBestPractices/RDA | ... | ... | n |
   | 数据服务 CMEMS/NOAA/PANGAEA/Argo/SeaDataNet/IODE/SEANOE/Euro-Argo | ... | ... | n |
   | 科技媒体（国内官媒 + Eos/Oceanography/MTS） | ... | ... | n |
   | 阶段一：23 会议 + IEEE 期刊 | ... | ... | n |
   ```
   **判定门槛**：零覆盖组超过 **6 组** 即视为本轮检索不足，须回到阶段二补检后再收尾。

---

## 前沿跟踪四层架构（2026-09-20 苏老师拍板 · 新增）

> **背景**：日报是"精选摘要"，不是"跟踪工具"。实测近 14 天窗口内全海洋类期刊论文约 **2,249 篇**，
> 与海洋AI/数字孪生/数据类相关的约 **350 篇**，而日报只呈现 27–45 条（留存率约 10%）。
> 若只用日报一个出口，必然"看得到近的、看不到全的"。故增设 L0/L1 两层采集与承载，
> **日报（L2）质量红线不降级**：池内条目允许只有元数据，进日报的仍必须逐条核链、核时效、核摘要一致。

| 层 | 职责 | 产出物 | 工具 |
|----|------|--------|------|
| **L0 采集** | 9 方向查询模板 × OpenAlex/arXiv 全量抓取（T+1） | `data/pool/YYYY-MM-DD.jsonl` | `harvest.py` |
| **L1 文献池** | 去重（DOI/arXiv ID/标题指纹）+ 期刊分级 + 相关度打分 + 历史比对 | `data/library.db`、`data/pool_index.json` | `screen.py`、`tier_engine.py`、`source_metrics.py` |
| **L2 日报** | 从 S/A 级池中精选，逐条核实（现有流程，不变） | `daily_reports/`、`posts/` | `build_daily_*.py`、`gen_html_*.py` |
| **L3 新出口** | ① 前沿看板：全池可检索（方向/分级/时间/关键词/**海洋契合度**）② 周报：池内统计驱动的趋势综述 | `frontier.html`、`weekly/` | 静态 JSON + 前端筛选 |

**L3 看板外壳生成（2026-10-05 补建 `gen_frontier.py`）**：`frontier.html` 是**静态外壳**，
前端 `fetch('data/pool_index.json')` 动态渲染，故每期**数据自动更新、外壳无需改动**。
但外壳此前仅有 2026-09-20 一次手工落地、**无生成脚本**（丢失即不可复现，苏老师 2026-10-05 指出并要求补建）。
现由 `gen_frontier.py` 负责：读取 `pool_index.json` 的 `window_days/total_pool/board_count/generated`，
把它们同步进外壳的「近 N 天」标题、时间窗下拉首项与页脚署名行，然后**幂等写盘**（内容不变则不写）。
- 用法：`py -3 gen_frontier.py`（默认 `--index data/pool_index.json --out frontier.html`）。
- **外壳内含四处导航**（首页 / 前沿跟踪 / 前沿周报 / 全部归档）；**新增页面时须同步**（见陷阱「导航栏」）。
- 依赖的是 `pool_index.json`，不是 `library.db`；`pool_index.json` **已入库**（`library.db` 不入库）。
- 排查提示：若看板空白，先确认 `data/pool_index.json` 存在且为当日（`screen.py` 产出），再跑本脚本重生成外壳。

**跨机器复用池文件（2026-10-05 苏老师要求）**：`data/pool/YYYY-MM-DD.jsonl`（L0 全量池）
**正式入库**（`.gitignore` 仅忽略 `data/pool/_*.jsonl` 备份/临时文件）；`data/library.db` 仍不入库（可由池 jsonl 重建）。
故 `git pull` 后另一台机器可直接复算池与看板，无需重新采集。

**L1 海洋契合度分档（决定看板可读性，2026-09-20 新增）**：池内噪声主因是**把海水当实验介质**的
材料/化学/医学/农学论文（海水电解、MXene 催化剂、铀吸附、水凝胶、溢油吸附剂…），它们靠 A 级期刊权重挤进前列。
判据区分**海洋"对象"**与**海洋"介质"**：标题含 `ocean/marine/coastal/sea-ice/bathymetry/seabed/fisheries/Arctic…`
＝研究海洋（+10）；仅含 `seawater/water/wave/polar/tide` 且同时出现非海洋领域词
（`catalyst/battery/clinical/crop/hydrogel/uranium…`）＝**用海而非研究海**（−150，标 `off`）。
**降权不删除**：看板默认"排除降权项"，可切"仅被降权项（复核用）"，保持可审计。

**执行顺序**：阶段二开始时**先跑 `harvest.py` + `screen.py`**，用池结果指导方向检索（池内已有的一律不重复找），
再补 A/B 组的人工检索（媒体、政策、代码发布等池覆盖不到的来源）。

```bash
py -3 harvest.py --date YYYY-MM-DD --days 14     # L0：约 3,000+ 条/14 天（期刊 + 预印本 + 会议）
py -3 harvest.py --date YYYY-MM-DD --days 14 --preprint-only   # 仅补预印本通道（arXiv 被拦截时用）
py -3 source_metrics.py --limit 400              # 期刊指标缓存（首次可分批）
py -3 screen.py --date YYYY-MM-DD                # L1：分级+打分 → 约 180-300 条入池
```

**预印本通道（务必确认有产出）**：`harvest.py` 的预印本走 **OpenAlex 索引的 arXiv 记录**
（`filter=locations.source.id:S4306400194`），**不要依赖 `export.arxiv.org/api/query`** ——
该端点 2026-09-20 起对本机**全部 User-Agent 返回 406**（此前 429），而 `arxiv.org/abs/*` 网页正常，
属端点级 WAF 拦截。**但该端点会间歇恢复**（2026-09-24 实测已恢复 200 并正常返回结果）：
`harvest.py` 已同时保留两条通道，**官方 API 可用时以其为主、OpenAlex 作补充**，两者互为备份，
不要因为一次 406 就永久废弃某条通道。预印本通道正常产出时每期应有 **300–500 条**；若为 0，说明通道失败，
须用 `--preprint-only` 补跑并在日志记录。OpenAlex 的 `locations` 还会附带**期刊版本**信息，
直接驱动"预印本按所属期刊等级排序"（见分级口径规则 4）。

**分批失败后的补跑（2026-09-24 实测踩坑，务必按此操作）**：OpenAlex 限流时 `harvest.py` 会出现
「部分方向成功、部分方向 429」的混合状态（本期 9 方向中 4/6/7/8/9 失败，且失败的 4/6/7/8 仍产出了预印本条目）。
- **`--dirs` 补跑会覆盖池文件**（写模式为 `"w"`），只跑失败方向会把已成功方向的结果**整文件丢掉**。
  正确做法：先 `cp data/pool/YYYY-MM-DD.jsonl data/pool/_bak_YYYY-MM-DD.jsonl` 备份 →
  `harvest.py --dirs <失败方向>` 补跑 → 用脚本按 `direction_id` 合并（成功方向取备份、失败方向取补跑结果）并去重。
- **`--resume` 不适用于此场景**：它把「池文件里已有任意条目」的方向视为已完成，
  而失败的 4/6/7/8 恰好都有预印本条目，会被整体跳过，补跑等于没跑。`--resume` 只适合「整轮中断、方向完全没跑」的情况。
- 补跑前先做一次连通性探测（单条 `/works?per-page=1` 请求），避免在限流期内空跑。

**OpenAlex API key（2026-10-16 起必备 · 苏老师已提供）**：OpenAlex 于 **2026-10-15** 变更策略——
① **cursor 翻页（第 2 页起）必须持免费 API key**，否则返回 `401 API key required for cursor paging`；
② 无 key 请求按**共享 IP 日预算**计费（$0.10/天），预算耗尽后**重查询返回 429**（轻查询可能仍可）。
- **配置方式（三脚本共用，勿把 key 写进代码）**：读取顺序 **环境变量 `OPENALEX_API_KEY` > 本地文件 `_openalex_key.txt`**。
  - `_openalex_key.txt` 位于仓库根目录，**已加入 `.gitignore`，绝不入库**（仓库是公开的）。
  - 已打补丁的脚本：`harvest.py`（`_oa_key()` + `_oa_pages()`）、`verify_paper.py`（`OA_SUFFIX`）、`source_metrics.py`（`oa_key()`）。
- **分页行为**：有 key → **cursor 翻页**（页数上限 `max_pages*5`，不再受 401 限制）；无 key → 回退 `page=` 基础分页（上限 10,000 条）。
- **获取/更换 key**：https://openalex.org/settings/api （免费，约 1 分钟；每个 key 独立 $1/天额度）。
- **验收**：`py -3 -c "import harvest; print(harvest._oa_key())"` 应打印 key；实测单次重查询应 **200 而非 429**。

### L3 前沿周报与综述板块（2026-09-20 新增）

**访问入口（三处，缺一用户就找不到）**

| 位置 | 说明 |
|------|------|
| 导航栏「前沿周报」 | `index.html` / `archive.html` / `frontier.html` 三个页面顶部导航均已加 `<a href="weekly/index.html">前沿周报</a>`，**新增页面时须同步此导航** |
| 首页顶部横幅 | `index.html` 的 `</header>` 与 `<main class="container">` 之间有一段周报入口卡片（放在 `<main>` 之外，避免被每日插入的新 post-card 往下顶） |
| 索引页 | `weekly/index.html` —— 由 `weekly_report.py` 在每次运行时**自动重建**（扫描 `weekly/*.json`），列出全部期次、池量、分级分布、是否含深度综述 |

线上地址：`https://tianyunsu.github.io/ocean-data-daily-report/weekly/index.html`

**综述板块（两层，缺任一层页面仍可用）**

1. **自动综述（始终生成）**：`weekly_report.py` 逐方向输出 **主题簇（标题关键词聚类）+ 代表文献（带链接）+ 主要期刊**，
   并单列"其他单篇进展"。聚类口径：`TERM_CN` 词典做中文簇名映射（近义词合并、同条目去重），
   只显示出现 ≥2 篇的簇；新领域词若频繁出现应补进 `TERM_CN`，未收录词直接以英文词作簇名。
   综述样本口径 = 池内条目 **剔除 D 级预警/受限刊 + 剔除"已降权"（海洋介质型/弱相关）项**；
   被剔除的数量在页面统计区与逐方向注脚中单列，**不删除、可审计**。
2. **深度综述（人工/模型撰写，推荐每周做）**：写 `weekly/synth/YYYY-Www.md`，再运行脚本即自动注入页面顶部
   （标题「本期综述 · 各领域主要进展」）。建议结构：
   ① 本期总体判断（3–5 条跨方向主线）② 逐方向主要进展（每方向 2–4 句 + 2–3 条代表文献链接）
   ③ 值得跟进的 3–5 条线索 ④ 口径说明。Markdown 支持 `#/##/###`、`- ` 列表、`> ` 引用块、`**加粗**`、`[文字](链接)`。
3. **写作草稿（必读）**：脚本同时产出 `weekly/synth/YYYY-Www.draft.md`，含各方向期刊分布、主题簇、Top5 代表文献，
   **撰写深度综述必须以草稿为依据**，不要凭空回忆。

```bash
py -3 weekly_report.py --end 2026-09-20 --days 14                     # 周报（含自动综述）+ 索引页 + 写作草稿
py -3 weekly_report.py --end 2026-09-20 --days 14 --synth weekly/synth/2026-W38.md   # 指定注入某份综述（默认自动找同名文件）
```

⚠️ **铁律：综述里的每一条链接必须回查池内真实 URL，严禁凭 DOI 规则拼写。**
2026-09-20 实测发生两处臆造（Pattern Recognition 的水下偏振重建、Frontiers 的滑翔机 QC 管线），
被"逐条比对 `library.db` 的 `url` 字段"脚本抓出。核验命令模板：

```bash
py -3 -c "
import sqlite3,re
d={r[0]:r[1] for r in sqlite3.connect('data/library.db').execute('select title,url from works')}
s=open('weekly/synth/2026-W38.md',encoding='utf-8').read()
for m in re.finditer(r'\[([^\]]+)\]\((https?://[^)]+)\)', s):
    t=m.group(1).strip(); hit=[k for k in d if t.lower()[:45] in k.lower()]
    if not (hit and d[hit[0]]==m.group(2)): print('CHECK', m.group(2), d.get(hit[0] if hit else ''))
"
```

**如何触发（自动层 vs 深度层，务必分清）**

| 层 | 需要人/模型介入吗 | 触发方式 |
|----|------------------|----------|
| **自动综述** | 不需要 | 跑 `weekly_report.py` 即有，无人值守 |
| **深度综述** | **需要**——要有人读草稿并写解读 | ① 无人值守：每周日随当日日报流程执行（阶段四第 7 步），由 AI 读 `*.draft.md` 代笔；② 手动：苏老师说一句指令即可（见下表） |

**手动指令对照（任意一句都能命中，无需指定脚本路径）**

| 苏老师说 | 应执行的动作 |
|----------|--------------|
| 「生成本周前沿周报综述」/「跑周报综述」/「出本周综述」 | 跑脚本出草稿 → 读草稿写 `weekly/synth/YYYY-Www.md` → **跑链接核验（异常须 0）** → 再跑脚本注入 → `git add weekly/ && push` |
| 「生成周报综述，重点看 X（如海浪与海冰）」 | 同上，但综述的内容组织按指定重点倾斜（总体判断与线索部分体现） |
| 「周报只更新统计，不要深度综述」 | 只跑 `py -3 weekly_report.py --end <日期> --days 14`（自动综述层），不撰写、不覆盖已有 synth md |
| 「注入综述」（苏老师已自行编辑 `weekly/synth/*.md`） | 只跑脚本渲染该 md + 推送，**不得改写其内容** |
| 「周报综述写好了吗 / 周报在哪」 | 查 `weekly/YYYY-Www.html` 是否含 `synth/` 深稿（页面统计区会标注"深度综述/自动综述"） |

**降级行为（不会出错）**：`weekly/synth/YYYY-Www.md` 不存在时，页面顶部显示"本期未提供人工/模型撰写的深度综述"，
仅呈现自动综述层 —— 不会空白、不会报错，可随时补写后重跑脚本注入。

**口径区分（对外解释时务必说清）**：日报是**排版口径**（每方向 3–5 条），周报/看板是**覆盖口径**（全池条目）。
周报综述回答"本周各领域主要进展是什么"，日报回答"今天最值得看的几条是什么"。


### 期刊分级口径（2026-09-20 苏老师拍板，权威）

判定顺序：**预印本升级 → 人工登记表 → 最新一期预警/剔除名单 → 出版集团规则 → 指标自动评级 → 待确认**

| 等级 | 含义 | 举例 |
|------|------|------|
| **S** | Science / Nature / PNAS **正刊及顶级子刊**（最高优先级） | Nature, Science, PNAS, Nature Climate Change, Nature Geoscience, Nature Sustainability, Nature Communications, Communications Earth & Environment, Science Advances, npj Ocean Sustainability |
| **A** | 领域权威期刊（学会旗舰刊、高影响力子刊） | JGR: Oceans, GRL, RSE, IEEE TGRS, IEEE JOE, Ocean Modelling, Progress in Oceanography, ESSD, Ocean Science, GMD, Biogeosciences, ICES JMS, JPO, **Scientific Reports**（2026-09-20 确认）、**Ocean Engineering**（确认）、**npj Heritage Science**（由 S 下调，确认） |
| **B** | 主流 SCI 期刊；**中文刊按各学科影响因子排名前 25%** | Marine Pollution Bulletin, Applied Ocean Research, Ocean Dynamics, Marine Geology, Marine Policy, Acta Oceanologica Sinica, **海洋学报**、**遥感学报** |
| **C** | 一般期刊 / 新刊 / 开放获取集团刊；中文普通核心 | **Frontiers 全集团**、PLOS ONE、Heliyon、PeerJ、**海洋科学**、**中国海洋大学学报**、热带海洋学报 |
| **P** | 预印本**无期刊版本**时独立标记，排序低于 S/A 期刊论文 | arXiv, EarthArXiv, ESSOar |
| **D** | **预警 / 受限期刊（强制标注，不删除，供人工取舍）** | MDPI 全集团刊（JMSE/Remote Sensing/Water/Sensors/Sustainability/Fishes/Oceans…）、Hindawi 系、中科院与中信所预警名单刊、**SCI(SCIE)/EI 剔除刊** |

**四条硬规则**：
1. **期刊质量优先于一切**：同等相关度下 S > A > B > C > P > D，D 级强制置底。
2. **预警刊不得静默剔除**：必须保留 + 在标题处标注原因（哪个名单、哪一年），由苏老师取舍；
   标注不是论文评价，不否定该刊全部成果。
3. **预警/剔除名单只用最新一期**：中科院官方明确"不应把多年累积列表合并使用"，整改移出后即不再预警。
   名单数据存于 `data/journal_tiers.json` 的 `warning_lists`，`active` 字段控制是否生效。
4. **预印本升级（时效优先，2026-09-20 苏老师新增）**：预印本若**已对应期刊论文**，按**所属期刊等级**排序
   （不再一律压到 P 之下），并保留"预印本"标注。匹配依据依次为：① 同一 DOI 的期刊记录 →
   ② 同一标题（归一化指纹）的期刊记录 → ③ arXiv `journal_ref` 解析出的刊名。均未命中才归 P。
   理由：预印本是最快的时效渠道，不应因其形态被降级；发现新成果的时间点以预印本首发日计。

**中文期刊口径（2026-09-20 确认）**：按**各学科影响因子排名**分档（《中国学术期刊影响因子年报》学科分区 /
CNKI 学科排名）——学科前 25% → B，其余 → C 并标注。已确认：海洋学报 B、遥感学报 B、海洋科学 C、
中国海洋大学学报 C、热带海洋学报 C。

**指标自动评级阈值（2026-09-20 整体下调，海洋/地学类 h-index 普遍低于生物医学）**：
| 等级 | 条件 |
|------|------|
| A | `h ≥ 90 且 两年均被引 ≥ 2.5`，或 `h ≥ 200` |
| B | `h ≥ 35 且 两年均被引 ≥ 1.2`，或 `h ≥ 90`，或 `两年均被引 ≥ 4.0` |
| C | `h ≥ 8` 或 `两年均被引 ≥ 0.5`；低于此线仍归 C 但标注「指标偏低，建议复核」 |

- 由 **OR 改为双条件**，避免巨型综合刊（年发文 > 2500）指标虚高误判；该类刊自动降一级并标注。
- 自动评级结果一律带「未登记，待校准」标记，进入问答式校准流程。实现在 `tier_engine.py::auto_tier`。

**已知名单（2026-09-20 核实）**：
- 中科院文献情报中心 2025 年（2025-03-19 发布，5 本）：Wireless Personal Communications、Natural Resources Forum、
  Computers & Electrical Engineering、Numerical Heat Transfer Part A-Applications、Scalable Computing-Practice and Experience
- 中信所 2025 年（2025-12-07 发布，103 本；本表仅录入已核实条目）：Agronomy、Coatings、Genes、Chemosphere、
  Computers in Biology and Medicine、IEEE Transactions on Intelligent Vehicles、Environmental Toxicology、
  Bioengineered、Cureus、Frontiers in Microbiology/Endocrinology/Energy Research/Cell and Developmental Biology 等
- **EI Compendex DISCONTINUED（2026-07-09 更新，全表 228 条）**：本表录入 `Final Coverage ≥2022` 的 **19 条近期剔除刊**
  （Scalable Computing、Computational Intelligence and Neuroscience、Computer Systems Science and Engineering、
  Waves in Random and Complex Media、Neutrosophic Sets and Systems、Data and Metadata 等）；早年已停检的 209 条归 `EI剔除存档`
  （不生效，仅备查）。数据源：`https://www.ei-cn.com/News/309.html`
- **Web of Science 核心合集剔除（Clarivate 2025-12 ～ 2026-07 月度更新，SCIE/SSCI 部分）**：本表录入已核实的 **16 条**，
  含本领域相关的 **Sea Technology（2026-02 Cease）**、Ingegneria Sismica、Traitement du Signal、
  Mechanics of Advanced Materials and Structures 等。ESCI 变动量过大未全录，需按需补录。
- **待办**：中信所完整 103 本名单、WoS ESCI 剔除完整名单需继续导入 `data/journal_tiers.json`

### 期刊分级问答式校准（每期可执行）

自动评级无法覆盖所有期刊。**未登记期刊自动进入待确认清单**，由苏老师用问答方式确认后入库，
不需要苏老师手工整理样例：

1. 每期筛选后查看清单：`py -3 tier_engine.py --pending`，或读 `data/pending_journals.txt`（按命中篇数降序）
2. 在日报交付时**只挑命中 ≥2 篇的期刊**（通常 5–10 本）向苏老师提问，格式：
   > 「《Ocean Engineering》命中 3 篇，当前自动评级为 A。请确认：维持 A / 升为 S / 降为 B？」
3. 苏老师回复后写入 `data/journal_tiers.json` 的 `journals` 段（登记表优先于自动评级），并记入日志。

### 每期必报的覆盖指标（写入当日日志）

| 指标 | 口径 | 目标 |
|------|------|------|
| 采集量 | `harvest.py` 原始条数 | 记录即可 |
| 池内量 | `screen.py` 池内条数 | 记录即可 |
| 日报收录 | 本期有效条数 | 27–45 |
| 留存率 | 日报 / 池内 | 记录即可（透明化，不设阈值） |
| **arXiv 占比** | arXiv 条数 / 日报条数 | **≤ 50%** |
| **期刊来源占比** | 期刊条数 / 日报条数 | **≥ 40%** |
| 零覆盖来源组 | C 组自检 | ≤ 6 组 |

### 阶段三：编写数据

1. 构建 sections 数据结构，格式如下：
   ```python
   {
       "title": "一、海洋人工智能",
       "en": "Ocean AI / Marine Artificial Intelligence",
       "items": [
           {
               "title": "条目标题（含来源和日期）",
               "badge": "[论文]",  # [论文]/[要闻]/[动态]/[工具]/[数据]/[报告]/[政策]/[航次]/[开源]/[关注]
               "abstract": "2-4句摘要",
               "source": "期刊/机构",
               "url": "https://...",
               "date": "2026-06-XX"
           }
       ]
   }
   ```
2. **用 Write 工具**将 sections 数据写入 `$WORKSPACE/build_daily.py`。
   ⚠️ **不要用 bash heredoc**：中文内容会乱码。
   ⚠️ **字符串值统一用单引号**，避免双引号嵌套导致 SyntaxError。
3. **归类自检（写入文件前必须执行）**：对每条内容逐条回答"这条内容的核心主题是否与所在方向的定义匹配？"
   不匹配的要么移到正确方向，要么删除。判定标准见 `references/quality_standards.md` 的「方向归类严格规则」。
   自检结果（改归/删除了几条）记入当日日志。
4. 执行 `$PYTHON $WORKSPACE/build_daily.py`，通过正则替换将 SECTIONS 写入 `$DATA_SOURCE` 第18行。
5. 生成 HTML 脚本 `$WORKSPACE/gen_html.py`（读取 DATA_SOURCE → 生成 `海洋AI简报_YYYY-MM-DD.html`）
   并执行。

### 阶段四：发布

1. 复制 HTML 到 `$GH_REPO/posts/YYYY-MM-DD.html`
2. 更新 `$GH_REPO/index.html`：在最新 post-card `<div>` 之前插入新卡片
3. 更新 `$GH_REPO/archive.html`：在 `<ul>` 列表顶部插入新条目
4. Git 操作：
   ```bash
   cd $GH_REPO
   git pull --rebase origin main
   git add posts/YYYY-MM-DD.html index.html archive.html
   git commit -m "publish: YYYY年MM月DD日 海洋AI技术日报"
   git push origin main
   ```
   - **git push 必须在 Bash 中执行且 `dangerouslyDisableSandbox: true`**（Windows 下 PowerShell 编码问题会导致失败）。
   - rebase 冲突时：`GIT_EDITOR=true git rebase --continue`
   - ⚠️ **先 commit+push，再做任何本地 HTML 预览**（预览会注入 `data-page-node-id` 属性污染文件，见「常见陷阱」）。
5. **飞书发布（2026-12-06 苏老师决定暂停，不得执行）**：不执行 `feishu_write_doc.py`、
   `run_daily_report.py` 或任何邮件发送脚本，也不得在阶段四之外另行调用。
   - `feishu_write_doc.py` 仅作为 `tools/daily.py build` 注入 `SECTIONS` 的**数据载体**保留。
   - `tools/notify.py` 默认 `OCEAN_CHANNELS=off`，运行后输出 `DISABLED` 并留痕即可；
     恢复须苏老师显式指令 + 显式 `OCEAN_CHANNELS=on` + 配齐凭证 + **先轮换飞书 App Secret**。
   - 暂停属正常状态，**当日日志不得记为「飞书推送失败」**，应写「飞书发布暂停（DISABLED）」。
   - 历史教训（陷阱 31、32 及 11-30 三链路留痕）保留作取证，但当前不触发执行。
7. **前沿周报（每周日随当日流程一起产出）**：
   ```bash
   py -3 weekly_report.py --end YYYY-MM-DD --days 14        # 生成 weekly/YYYY-Www.html + 索引页 + 写作草稿
   # 读 weekly/synth/YYYY-Www.draft.md → 撰写 weekly/synth/YYYY-Www.md（深度综述，结构见下）
   # 跑链接核验脚本（异常须为 0）→ 再跑一次注入：
   py -3 weekly_report.py --end YYYY-MM-DD --days 14
   git add weekly/ && git commit -m "weekly: YYYY-Www 前沿周报（池内 N 条 + 各领域综述）" && git push origin main
   ```
   - 深度综述结构：① 本期总体判断 ② 逐方向主要进展 ③ 值得跟进的 3–5 条线索 ④ 口径说明。
   - 见「L3 前沿周报与综述板块」，含链接核验铁律与写作口径。

> **关于 `deploy_report.py`**：旧流程用它发布到 GitHub Pages，现已由第 4 步的直接 `git push` 取代
> （更可控、可 review diff）。该脚本**已废弃，不再调用**；若保留在仓库中仅作历史参考。

### 阶段五：质量审查

加载 `references/quality_standards.md` 执行**五项审查**（缺一不可）：

1. **链接有效性与摘要一致性**：
   - **有效性**：逐条验证所有 href 是否返回 200。失效链接须搜索替代来源，修复后重新生成 HTML + 重新 push。
   - **一致性（易漏）**：逐条核对简报摘要与原文内容是否相符——摘要须准确反映原文核心观点，
     **不得出现与原文不符的表述，也不得把相邻条目的事实张冠李戴**。摘要里的关键数字（精度、天数、分辨率、
     样本量、金额、台站名）必须在原文中能找到出处。
   - ⚠️ 部分中国学术期刊网站（如 jao.org.cn）会返回 403 Forbidden（反爬虫机制），
     此时通过搜索引擎确认文章存在且内容一致即可判定链接有效。
   - ⚡ **MDPI / ScienceDirect / Wiley / IEEE 等反爬站点：优先用 `verify_paper.py`（Crossref + OpenAlex 官方 API）核实元数据**，
     一次拿到标题/期刊/作者/发表日期/摘要，不受 403 影响、比 WebFetch 更快更准。详见 `references/quality_standards.md` 的"反爬站点核实规则"。
2. **时效性审计**：用 Python 提取所有条目日期，计算距今天数，
   标出 >7天 / >14天 / >60天 的条目。不合格条目须替换或标注豁免理由。
   **同方向内若有 >7 天的条目与 ≤7 天的条目并存，须优先保留近 7 天的**（排序权重规则）。
   `verify_paper.py` 已内置时效判定（OK / 需豁免 / 超期），可直接复用。
   > **2026-12-10 苏老师拍板（超期≤7天高级别期刊特例）**：S/A 级期刊论文，库里未收录的，超期 7 天内（首发 15–21 天）可收录，关键是期刊级别与研究方向相关性；条目带 `exemption` 字段，`tools/quality.py::timeliness_ok` 独立核验级别。**2026-12-13 苏老师拍板扩至 B/C 级**（同窗口同条件，D 级仍不放行）。详见 `references/quality_standards.md`「超期≤7天高级别期刊特例」。14–60 天豁免的其他情形（如 DITTO 峰会 27 天、非期刊论文）仍待拍板。
3. **来源覆盖自检**：按上文「来源覆盖矩阵 · C 组」统计本期实际来源域名，
   与近 12 期比对，列出零覆盖来源组并逐条归因（确无新内容 / 检索无结果 / 未检索→当场补检）。
   ⚠️ **不得只在日志里写"已全覆盖"**——跨机器接手时对方日志的质检自述不可采信（见「常见陷阱 12」），
   必须给出域名清单或命令输出作为证据。
4. **归类与条目数终检**：对照 `references/quality_standards.md` 的「方向归类严格规则」复核每条归属；
   统计各方向条数，**目标每方向 3-5 条**（某方向确无新内容时可为 0，不得凑数）。
5. **去重复核**：URL 集合差（本期 vs 近 12 期）+ 关键词/DOI/卷期号 grep，确认 0 重复。

### 阶段六：记忆写入（不可跳过，手动与自动完全一致）

任务完成后**必须**写入以下全部记忆工件，手动触发与自动化定时运行写入**完全相同**的文件、相同的内容结构：

1. **每日工作日志** `$WORKSPACE/.workbuddy/memory/YYYY-MM-DD.md`
   - 追加（不覆盖）执行日志：条目数、覆盖方向、关键发现、异常说明（如飞书API 404、WEBHOOK 未配置、git冲突解决等）
   - **必含三项留痕**：① 阶段二的来源检索打卡（来源组 + 关键词 + 命中数）；
     ② 阶段三的归类自检结果（改归/删除几条、原因）；③ 阶段五的来源覆盖率小结（零覆盖组 + 归因）。
   - 若文件不存在则创建
2. **去重基准** `$WORKSPACE/.workbuddy/memory/MEMORY.md`
   - 在本期"去重基准（滚动更新）"小节中追加本期核心条目（标题 + 日期 + 方向），供未来去重检索
   - ⚠️ **MEMORY.md 只承载「每日必需 + 决策判据」**（2026-11-04 起分层压缩，约 16 KB / 10,000 字符，超出会在注入时被截断）。历史台账、已结案事故叙述、滚出 3 期窗口的去重标识符、**勿再收完整名单**、待拍板事项都在同目录的 **`ARCHIVE.md`**：
     - 核查「某篇是否收录」、查询更早期次的去重标识符、新增「勿再收」条目时，**必须同时查 ARCHIVE.md**（`grep -n "关键词" .workbuddy/memory/ARCHIVE.md`）；
     - MEMORY 超 16 KB 时，把滚出 3 期的去重标识符与已结案叙述迁入 ARCHIVE 对应章节，**只搬不删改**，并在 MEMORY 留指针。
3. **经验沉淀**
   - 如发现本 skill、quality_standards 或 MEMORY.md 中有遗漏的规则/新经验，立即更新
4. **（可选但推荐）自动化执行摘要** 双路径同步
   - `$WORKSPACE/.workbuddy/automations/ai/memory.md` 与 `$WORKSPACE/.workbuddy/memory/automations/ai/memory.md`
   - 手动执行同样追加本期高层面执行摘要（条目数、是否部署、异常），使"手动 vs 自动"回顾时有统一视图
5. **执行完成即提交更新（苏老师 2026-12-05 明确要求，不可跳过）**
   - 以上 1–4 全部写完并核对后，执行 `py -3 tools/daily.py finish --date YYYY-MM-DD`
   - 一次性提交本期日报产物、记忆、去重索引与看板，并由 `tools/push_verify.py` 回读远端 sha 校验
   - **其他电脑下次执行前先 `git pull`，看到的仓库即为最新完整状态**（代码 + 经验 + 记忆）
   - 网络中断时用 `--no-push` 保住本地提交，恢复后重跑 `py -3 tools/push_verify.py` 补推并回读

⚠️ 手工执行**不得**省略以上任一步骤。阶段六与阶段三是保证"记忆一致"的两道关卡：阶段三确保 `daily_reports/海洋AI简报_YYYY-MM-DD.html` 源文件落盘，阶段六确保记忆落盘并提交到远端。

## 9大方向与搜索策略

> **规模口径**：每方向目标 **3-5 条**（全日报 27-45 条）；某方向确无新内容时**可为 0，不得凑数**。
> 本表只给"主要来源"**提示**，**不等于完整来源清单**——每期必须同时按上文「来源覆盖矩阵」逐组打卡。

| # | 方向 | 主要搜索来源 | 搜索关键词示例 |
|---|------|-------------|---------------|
| 1 | 海洋人工智能 | arXiv physics.ao-ph, **顶会论文(强制检索23个会议)**, **IEEE期刊(JOE/TGRS/GRSM)**, Nature, npj 系列, 国内新闻 | "ocean AI deep learning 2026", `"CVPR 2026" underwater marine`, "海洋大模型 2026", **"Arctic sea ice deep learning", "北极海冰 AI 遥感", "sea ice remote sensing review 2026"** |
| 2 | 海洋数字孪生 | CMEMS, NOAA, 国内政策, **顶会论文(MLSys/NeurIPS)** | "digital twin ocean 2026", "海洋数字孪生 最新" |
| 3 | 海洋可视化 | CMEMS MyOcean, GitHub, 学术工具, **顶会论文(CVPR/ICCV/ECCV)** | `"CVPR 2026" ocean visualization`, "ocean visualization tool 2026" |
| 4 | 海洋数据质量 | Springer, Argo, GOOS, **顶会论文(ICML/NeurIPS)**, **IEEE期刊(TGRS/GRSL)** | `"ICML 2026" ocean data quality`, "Argo quality control machine learning 2026" |
| 5 | 海洋数据处理 | arXiv, Nature Sci Data, **顶会论文(NeurIPS/ICLR)**, J. Oceanography, **IEEE期刊(TGRS/JSTARS)** | `"NeurIPS 2026" ocean data`, "ocean data processing AI 2026", "SST super-resolution sea ice dataset 2026" |
| 6 | 数据管理与共享（**含地质样品共享**、数据共享平台） | IOC, EMODnet, 信通院, CMEMS | "ocean data sharing FAIR policy 2026", "geological sample sharing", "海洋地质样品 共享" |
| 7 | 开放航次与科考（**含船时共享**） | NOAA Ocean Exploration, 高校科考新闻, **顶会论文(CoRL/ICRA)** | "NOAA Okeanos Explorer 2026", "海洋科考 2026", "ship time sharing", "船时共享" |
| 8 | 海洋数据中心 | GEBCO, ECCO, 国内海洋数据中心 | "GEBCO 2026", "ECCO update" |
| 9 | 工具与代码资源 | PyPI, GitHub, **顶会论文开源代码**, 学术工具论文 | `"ICLR 2026" ocean code release`, "oceanography Python package release 2026" |

### 补充检索：国内海洋所新闻巡检（每期必查）

国内主要海洋研究机构官网"科研进展"栏目常发布**顶刊论文新闻稿**（重磅综述/里程碑论文），搜索引擎关键词不易覆盖，**每期必须主动巡检**：

| 机构 | 官网路径 | 巡检内容 |
|------|---------|---------|
| 中科院海洋研究所（青岛） | `qdio.cas.cn/2019Ver/News/kyjz/` | 海洋AI、遥感、海冰/极地、数据方向论文新闻 |
| 中科院南海海洋研究所（广州） | `gzb.cas.cn/kyj/` | 南海/热带海洋研究动态 |
| 自然资源部第一/第二/第三海洋研究所 | 官网"科研动态" | 海洋遥感、数据处理、极地 |
| 中国极地研究中心 | `chinare.org.cn` 新闻 | 极地/海冰遥感与AI |

> ⚠️ **教训案例（2026-08-31）**：中科院海洋所 08-26 发布《Deep Learning Applications in Arctic Sea Ice Remote Sensing: A Review》（IEEE GRSM, IF 13.7, 任沂斌一作/李晓峰通讯）新闻稿，三期日报（08-25/08-26/08-31）均因**检索关键词未覆盖"海冰/极地"主题**而遗漏。该文完全符合收录条件（顶级期刊综述+发布5天内）。**此后每期检索必须包含 "Arctic sea ice" / "北极海冰" / "极地遥感" 关键词，并巡检上表国内机构新闻栏目。**

### 顶级期刊综述检查（每期必查）

**IEEE GRSM / RSE / Reviews of Geophysics / Nature Reviews Earth & Environment / OLAR 等期刊的重磅综述**属于"顶级来源"，即使发布超过14天，只要 ≤60 天且不与历史重复，可按重要性豁免收录。检索时对以下期刊单独查询最近1-2期目录或新闻稿：
- IEEE Geoscience and Remote Sensing Magazine（GRSM, IF≈13.7）
- Remote Sensing of Environment（RSE）
- Nature Reviews Earth & Environment
- 中文顶刊综述（《海洋学报》《海洋科学进展》等）

## 顶会论文与期刊检索

在阶段一搜索时，除 arXiv 和新闻来源外，**必须检索以下顶级会议与 IEEE 期刊**中与海洋/地球科学相关的论文。
这些会议与期刊涵盖了计算机视觉、机器学习、NLP、机器人、系统安全等领域中可能应用于海洋AI的方法论和工作。

### 会议清单（按相关度分组）

#### 第一梯队：高相关（海洋AI直接受益）

| 会议缩写 | 全称 | 领域 | 海洋相关切入点 |
|---------|------|------|---------------|
| CVPR | IEEE/CVF Conference on Computer Vision and Pattern Recognition | 计算机视觉 | 水下图像增强/恢复、海洋生物分割与检测、遥感海洋观测 |
| ICCV | International Conference on Computer Vision | 计算机视觉 | 同 CVPR，水下场景理解、海洋遥感 |
| ECCV | European Conference on Computer Vision | 计算机视觉 | 同 CVPR |
| NeurIPS | Conference on Neural Information Processing Systems | 机器学习 | 海洋预报模型、气候建模、物理启发的神经网络 |
| ICML | International Conference on Machine Learning | 机器学习 | 海洋数据同化、时空预测、科学机器学习 |
| ICLR | International Conference on Learning Representations | 深度学习 | 表征学习在海洋/气候中的应用 |
| AAAI | AAAI Conference on Artificial Intelligence | 人工智能 | 海洋环境智能监测、AI在海洋的应用 |
| IJCAI | International Joint Conference on Artificial Intelligence | 人工智能 | 同 AAAI |
| CoRL | Conference on Robot Learning | 机器人学习 | 水下机器人自主学习、AUV/ROV 控制 |
| MICCAI | Medical Image Computing and Computer Assisted Intervention | 医学影像 | 分割/检测方法可迁移至海洋生物影像 |

#### 第二梯队：中相关（方法迁移与交叉应用）

| 会议缩写 | 全称 | 领域 | 海洋相关切入点 |
|---------|------|------|---------------|
| ACL | Annual Meeting of the Association for Computational Linguistics | 自然语言处理 | 海洋科学文献挖掘、科学LLM |
| EMNLP | Conference on Empirical Methods in Natural Language Processing | 自然语言处理 | 同 ACL |
| NAACL | North American Chapter of the Association for Computational Linguistics | 自然语言处理 | 同 ACL |
| COLM | Conference on Language Modeling | 语言模型 | 海洋领域大语言模型 |
| UAI | Conference on Uncertainty in Artificial Intelligence | 不确定性量化 | 海洋预报不确定性、贝叶斯海洋建模 |
| COLT | Conference on Learning Theory | 学习理论 | 理论保证（较少直接应用但提供基础） |
| MLSYS | Conference on Machine Learning and Systems | ML系统 | 海洋大数据处理管道、分布式训练 |

#### 第三梯队：低相关但纳入检索

| 会议缩写 | 全称 | 领域 | 海洋相关切入点 |
|---------|------|------|---------------|
| INTERSPEECH | Annual Conference of the International Speech Communication Association | 语音处理 | 海洋科考语音数据、声学海洋学 |
| IWSLT | International Conference on Spoken Language Translation | 语音翻译 | 多语言海洋科考协作 |
| NDSS | Network and Distributed System Security Symposium | 网络安全 | 海洋观测网络安全、数据基础设施安全 |
| USENIX-Fast | USENIX Conference on File and Storage Technologies | 存储系统 | 海洋大数据存储架构 |
| USENIX-Sec | USENIX Security Symposium | 安全 | 同 NDSS |
| OSDI | USENIX Symposium on Operating Systems Design and Implementation | 操作系统 | 海洋数据基础设施系统设计 |

### 检索方法

1. **OpenReview 检索**（覆盖 ICLR, NeurIPS, COLM, UAI 等）：
   - 搜索 `"ocean" OR "marine" OR "underwater" site:openreview.net`
   - 或访问 `https://openreview.net/search?term=ocean+marine&group=<会议group>`

2. **会议官网/论文集检索**（覆盖 CVPR, ICCV, ECCV, ACL, EMNLP 等）：
   - 搜索 `"<CONFERENCE> 2026" ocean OR marine OR underwater OR "sea surface" OR bathymetry`
   - CVPR/ICCV/ECCV 可用 `CVF Open Access` 搜索：`https://openaccess.thecvf.com/search`
   - ACL/EMNLP/NAACL 可用 `ACL Anthology` 搜索：`https://aclanthology.org/search`

3. **DBLP 检索**（全会议覆盖）：
   - 访问 `https://dblp.org/search?q=ocean+marine+underwater`
   - 可按会议筛选结果

4. **Papers with Code 检索**（寻找带开源代码的论文）：
   - 访问 `https://paperswithcode.com/search?q=ocean+marine+underwater`

5. **Google Scholar 定向检索**：
   - `"<CONFERENCE> 2026" "ocean" OR "marine" OR "underwater"`
   - 可叠加关键词：`bathymetry`, `sea surface temperature`, `ocean current`, `plankton`, `coral`, `seafloor`

6. **IEEE Xplore 期刊检索**（覆盖全部 IEEE 期刊，每期必查）：
   - 访问 `https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=ocean%20marine%20underwater`
   - 或搜索 `site:ieeexplore.ieee.org ocean marine 2026`
   - 建议按期刊筛选（见下方 IEEE 学术期刊清单），优先查看**最近 1-2 期**的 Early Access / 最新论文
   - 论文日期以 **IEEE Xplore 上的出版日期**为准（Early Access 日期即为首发日，按此判定时效）

### IEEE 学术期刊清单（每期必查）

IEEE 旗下期刊是海洋AI/遥感方向的重要来源，与顶会论文同等优先级。按相关度分组：

#### 高相关（海洋/遥感直接对口）

| 期刊缩写 | 全称 | 领域 | 海洋相关切入点 |
|---------|------|------|---------------|
| JOE | IEEE Journal of Oceanic Engineering | 海洋工程 | 海洋观测系统、水下声学、AUV/ROV、海洋仪器 |
| TGRS | IEEE Transactions on Geoscience and Remote Sensing | 遥感 | 海表温度/盐度反演、海冰遥感、SAR海洋应用、遥感深度学习 |
| GRSL | IEEE Geoscience and Remote Sensing Letters | 遥感（快报） | 同 TGRS，短篇快讯时效更高 |
| JSTARS | IEEE J. Sel. Topics in Applied Earth Obs. & Remote Sensing | 遥感应用 | 海洋遥感应用、数据立方体、深度学习遥感 |
| GRSM | IEEE Geoscience and Remote Sensing Magazine | 遥感（综述/顶刊, IF≈13.7） | **重磅综述**（如北极海冰深度学习综述）、应用综述 |

#### 中相关（机器人/AI 方法迁移）

| 期刊缩写 | 全称 | 领域 | 海洋相关切入点 |
|---------|------|------|---------------|
| T-RO | IEEE Transactions on Robotics | 机器人 | 水下机器人规划、自主导航 |
| RA-L | IEEE Robotics and Automation Letters | 机器人快报 | AUV/ROV 感知与控制、水下抓取 |
| TNNLS | IEEE Trans. on Neural Networks and Learning Systems | 神经网络 | 海洋时序预测、时空深度学习 |
| TIP | IEEE Transactions on Image Processing | 图像处理 | 水下图像增强/恢复 |
| TGRS 系列同源 | IEEE Trans. on Computational Imaging / Instrumentation & Measurement | 成像/测量 | 海洋传感器数据处理 |

#### 检索提醒
- **GRSM 综述优先**：GRSM 每期 1-2 篇重磅综述，属于"顶级来源"豁免范畴（≤60 天可收录），是本期遗漏教训的直接对策（见 2026-08-31 复盘）
- **TGRS/GRSL 海冰主题**：检索时叠加 `sea ice`、`Arctic`、`polar` 关键词（与 8/31 教训联动）
- **Early Access 日期即首发日**：IEEE 论文以 Xplore 上线日为 `date` 字段，非正式卷期日

### 筛选标准

- **方法应用型**：顶会论文中直接将AI方法应用于海洋/水下场景的——优先收录
- **方法可迁移型**：方法本身通用但在论文中使用了海洋数据集验证的——次优先收录
- **纯方法型**：方法未涉及海洋但可明显迁移的（如时空预测、遥感分割）——仅在对应方向无直接海洋论文时酌情收录，需在摘要中说明迁移路径
- 会议 workshop/tutorial 中涉及海洋AI的也值得关注

## 技术注意事项

### 跨平台兼容
- Python 路径：优先用 `$PYTHON`（workspace MEMORY.md 中记录）
- 中文编码：bash heredoc 不兼容中文，始终用 Write 工具写 `.py` 文件
- Git push：Windows 下必须 Bash + `dangerouslyDisableSandbox: true`

### 新用户接入
首次使用技能时：
1. 加载 `references/file_locations.md` 了解角色定义
2. 在工作区定位关键文件，在 workspace MEMORY.md 中建立角色→路径映射
3. 确保 `$DATA_SOURCE` 中存在 `SECTIONS = [...]` 占位行（第18行附近）

## 常见陷阱

1. **凑数思维**：某方向无新内容时不要填充旧素材，减少条目或标注"本周暂无明显进展"
2. **跳过时效性检查**：搜集时就要标记日期，不要在最后才审计——那时已浪费了大量时间写入旧内容
3. **忘记去重**：必须先读历史日报做黑名单，不要在已写完后才发现重复
4. **链接不验证**：每次 push 后必须验证，失效链接损害读者信任
5. **搜索引擎日期误用**：搜索引擎旁显示的日期可能是网页索引日期而非发布日期，导致旧内容以"近期"日期混入日报。对政策/战略/会议类文档必须交叉验证实际发布年份
6. **工具版本号未核实**：搜索到的PyPI包版本可能不是最新版。工具类条目（第9方向）需在PyPI或pyrank.org确认最新版本号后再写入日报，避免报告已过时的版本
7. **中国学术期刊反爬虫403**：jao.org.cn等中国学术期刊网站对WebFetch返回403 Forbidden。此时通过搜索引擎确认文章存在且内容（DOI、标题、作者、数据）一致即可判定链接有效
8. **顶会论文日期歧义**：会议论文有多个日期——投稿日、录用日、arXiv预印本日、OpenReview公开日、会议召开日、正式出版日。默认以**首次公开可访问日期**为准（arXiv v1 或 OpenReview 公开日）。**例外**：当以"顶会录用/召开"为新闻时点时，可用会议接收/举办日期作为条目 `date`（标题标注会议来源，且摘要须注明预印本原始公开日）；纯预印本（无会议录用）不得套用会议日期。详见 `references/quality_standards.md` 的"顶会论文日期规则"
9. **用户指定条目与去重规则冲突**：用户可能点名要求把某篇论文/新闻加入当天日报，而它其实已在往期收录。处理流程（**不做默默照做，也不做默默拒绝**）：
   1. 先 `grep` 历史 `posts/*.html` 确认是否收录、收录在哪一期、用的是什么链接；
   2. 再检索原文（期刊页/DOI/IEEE Xplore）确认往期之后**是否出现新进展**（正式卷期上线、修订、撤稿、数据更新、获奖等）；
   3. 把结论连同三个选项交给用户拍板：① 不重复收录（遵守去重铁律）② 以新信源/新进展标注"更新"补录 ③ 原样重复收录；
   4. 用户确认后，必须在本期日志与 `MEMORY.md` 去重基准中写明"**该条目永久归属 YYYY-MM-DD 期，后续不再收录**"，形成闭环，避免同一问题反复提出。
   > 案例：IEEE GRSM 北极海冰综述（doi:10.1109/MGRS.2026.3720616）原始发布 08-26，09-02 期已补录；09-04 用户再次要求加入，核实无新进展后经确认维持不收录，已在 MEMORY.md 标注永久归属 09-02。

10. **臆造 URL（按模式猜测）**：**严禁凭 URL 模式推断链接**。2026-09-14 期出现两条 `mnr.gov.cn/dt/hy/202609/t20260911_2830895.html` / `_2830896.html`，是按自然资源部既有 URL 规则拼出来的，实测**双 404**，该栏目真实 ID 段为 2938xxx（非 2830xxx），站内根本没有对应稿件。
    - **铁律**：每条 `url` 必须实测返回 200 才可入库（阶段五不可省）。
    - 当检索结果里只有转载稿、找不到原始媒体直链时，**改用可访问的权威转载源并如实标注转载关系**（如"新华社（记者温竞华）· 经川观新闻转载"），**绝不"造"URL**。

11. **批量抓同一期刊整期导致跨期重复**：按 MDPI 某一期（如 JMSE 14(16)）批量取稿极易撞历史条目。2026-09-14 期从 JMSE 14(16) 取了 1453/1462 两条，**分别已在 08-18 期与 08-10 期收录**，且 08-21、08-31 两期还在"暂无新增"占位里明确写过"DTF-Net 已收录"。
    - **铁律**：期刊整期批量取稿时，**每个 DOI 尾号都要单独 `grep posts/`**，不能只对新取到的 URL 做一次集合比对——集合比对能发现同 URL 重复，但挡不住"同一期不同文章此前已各自收录过"这种情况。
    - 更稳的做法：比对时不只比 `href`，同时用**论文标题关键词 + 期刊卷期号 + 作者**三路 grep。

12. **轻信其他机器的质检自述**：跨机器接手时，对方日志里的质检结论不可直接采信。2026-09-14 另一台机器日志自称"`grep -rl posts/` 跨期去重：无重复""所有条目 ≥2026-08-31（≤14 天）"，**实测两项均不成立**（3 处跨期重复；2 条为 08-07 / 08-08）。
    - **铁律**：跨机器接手必须**独立复算**——URL 集合差（本期 vs 近 12 期）+ 时效差（逐条 `datetime` 差值）。
    - 接手发现缺陷时，按"改数据源 → 重新生成 HTML → 同步 index/archive → 重新质检 → commit+push"完整闭环修复，不要在已发布 HTML 上做散点修补（会与 `build_daily_*.py` 源文件脱钩）。

13. **链接指向站点首页**：条目 `url` 不得用机构/平台首页（如 `emodnet.ec.europa.eu/en/`），必须给到**承载该条内容的页面**（数据产品页、文章页、release 页）。阶段五质检应专门扫一遍"是否有点向首页的 URL"。

14. **"纯委托"重构时静默丢失约束**：把自包含 prompt 收敛为"唯一权威源 skill"能消除双源漂移，但**收敛过程本身会丢约束**。2026-07-31 的改造就丢掉了整节「来源全覆盖清单」，直到 2026-09-15 才被发现——期间每期都少检索了 10+ 组来源，且因为 skill 是唯一权威源，**缺口被自动继承、无人再提**。
    - **铁律**：任何"prompt → skill"或"skill A → skill B"的迁移，**必须逐条 diff 原文本的约束清单**，并逐条确认在新载体中有归宿；无法迁移的条目要显式记录"已废弃 + 原因"，不得静默消失。
    - 同理，**页脚/README 里的来源声明要与实际使用一致**（见「常见陷阱 13 / 覆盖矩阵 C 组第 5 条」）。

15. **skill 双副本漂移（仓库版 vs 用户级目录）**：仓库 `.workbuddy/skills/ocean-daily-report/` 与 `~/.workbuddy/skills/ocean-daily-report/` 是**两份文件**，靠 `sync_skills.py` 手动对齐。2026-09-15 实测两份 `SKILL.md` md5 不同（仓库版停留在 09-08，用户版已更新到 09-14，差 4 条陷阱），意味着**非主力机加载的是缺 4 条规则的旧版**。
    - **铁律**：每次修改 skill 后，主力机执行 `python sync_skills.py collect`（用户目录 → 仓库）并 `git push`；其他机器执行前用 `python sync_skills.py install`（仓库 → 用户目录）。
    - **阶段五自检**：`python sync_skills.py status`，两份不一致即视为质检不合格，当场对齐后再收尾。
    - **⚠️ 方向不能搞错（2026-09-20 实测踩坑）**：`collect` 是**用户目录 → 仓库**，会**覆盖仓库侧尚未同步的改动**。
      本次直接改了仓库副本后再跑 `collect`，两处新增内容被旧版覆盖、需重做。
      **口诀：改用户目录 → `collect`；改仓库副本 → `install`。改完必须 `md5` 或 `status` 复核，别只看命令是否报成功。**

16. **量化口径散落多处导致漂移**：时效（7/14/60 天）、去重窗口（5 份 / 12 期 / 14 天）、条目数（2-3 / 3-5）等数字曾散落在 `SKILL.md`、`references/quality_standards.md`、`MEMORY.md`、automation prompt 四处且互不一致——2026-09-15 核对实测：`quality_standards.md` 写"最近 **5 份**"、`SKILL.md` 写"最近 **14 天**"，而实践用"近 **12 期**"，三者并存。
    - **铁律**：任何口径变更必须**一次性同步全部载体**，并 grep 全库（含 `~/.workbuddy/skills/`、`$GH_REPO/.workbuddy/skills/`、自动化 prompt）确认无残留旧值。

17. **放宽口径 → 检索轮次减少 → 长尾来源被"合法"漏掉**：2026-07-31 起时效放宽到 14/60 天、条目数下调到每方向 2-3 条后，检索强度随之下降，近 14 期里 arXiv 独占 49/111 个链接，27 组来源中 11 组零覆盖（含 IEEE Xplore 零命中）。
    - **用户 2026-09-15 拍板口径**：时效维持 **≤14 天**，但**近 7 天作为同方向内的排序优先权重**；条目数**回到每方向 3-5 条**。
    - **原则**：口径与检索强度必须联动评估——放宽时效或减少条数时，不会自动减少检索义务，来源覆盖矩阵照旧逐组打卡。

18. **只依赖 arXiv 导致期刊进展整体漏检**：2026-09-20 期 arXiv 占比冲到 **63%（17/27）**，为近 9 期最高（区间 6%–54%）。反证实测（OpenAlex 官方 API，同一 14 天窗口）：
    全海洋类期刊论文 **2,249 篇**，其中海洋+深度学习 **225 篇**、海洋数字孪生/同化/数值模式 **80 篇**——**期刊侧从不空窗**。
    漏检实例：`10.1016/j.oceaneng.2026.128203`（Ocean Engineering，深海采矿立管损伤识别，大连海事大学，在线首发 09-18）、
    `10.1016/j.marpolbul.2026.120317`（Marine Pollution Bulletin，语义子原型遥感溢油检测，09-18）均未被收录。
    - **根因**：来源覆盖矩阵 A 组把 OpenAlex/Crossref 的检索方式写成"用 API（`verify_paper.py` 已内置）"，
      **角色被定义为"核验工具"而非"发现工具"**，实战中只用于事后核实，从未用于主动发现。
    - **铁律**：每期**必须**执行 `harvest.py`（L0 全量采集）→ `screen.py`（L1 筛选），用池结果驱动方向检索；
      arXiv 占比 > 50% 视为检索结构异常，须在日志举证原因。
    - **区分客观因素**：顶会周期确有空档（9 月中旬 CVPR/ICCV/NeurIPS/IGARSS/OCEANS 均不在出版期），
      会议论文少属实；但**期刊不存在空档**，"只剩 arXiv"不能归因于客观空窗。

19. **期刊"在线首发"与"期号日"混用导致误判**：Elsevier/Wiley 等期刊的 Crossref 记录返回的是**期号日**，
    OpenAlex 返回的是**在线首发日**，二者可差数月。2026-09-20 实测同一篇论文：Crossref = 2026-10-01 / 2026-12-01，
    OpenAlex = 2026-09-18。
    - **铁律**：**时效判定以 OpenAlex `publication_date`（在线首发日）为准**，Crossref 期号日仅作参考；
      若只信 Crossref，会把最新在线论文判成"未来出版"或"超期"而错误剔除。
    - 同理，`verify_paper.py` 输出中若出现"两源日期不一致"，须人工判断以在线首发日为准。

20. **预警期刊被静默剔除**：MDPI 等预警刊、中科院/中信所预警名单刊内容被直接丢弃，会导致"高质量内容未收录、低质量内容看不见"的双重不透明。
    - **铁律**：预警/受限期刊**保留在池内、强制置底、标题标注原因（名单 + 年份）**，由苏老师取舍；
      标注不是论文评价，不否定该刊全部成果。
    - 预警名单**只用最新一期**（中科院官方规则：不累积使用，整改移出后即不再预警），
      原始数据存于 `data/journal_tiers.json` 的 `warning_lists`，用 `active` 字段控制生效。

21. **预印本"一刀切压级"造成时效损失**：原口径把预印本一律压到 S/A 期刊论文之下（P 权重 2.5 vs A 5）。
    但预印本是**最快的时效渠道**——同一成果常常先上 arXiv、数月后才见刊；若其已发表/被期刊接受，仍按 P 排序，
    等于用"形态"惩罚"速度"，与"尽可能及时掌握前沿"的目标冲突。
    - **铁律（2026-09-20 苏老师拍板）**：预印本**若已对应期刊论文**，按**所属期刊等级**排序并保留"预印本"标注；
      匹配依据依次为 ① 同 DOI 的期刊记录 → ② 同标题（归一化指纹）的期刊记录 → ③ arXiv `journal_ref` 解析刊名。
      均未命中才归 P。实现见 `screen.py` 第一阶段索引 + `tier_engine.classify(preprint_journal=...)`。
    - **注意**：升级后仍保留"预印本"标记，避免把关口径被误解为"预印本=同行评审成果"。

22. **只看 SCI 而漏掉 EI / 剔除刊**：苏老师 2026-09-20 指出 SCI 与 EI **都有预警期刊和定期剔除的期刊**，
    这些刊也应归 D 级或排除检索。此前只录入了中科院/中信所预警名单，**未覆盖数据库剔除维度**。
    - **已补名单**：`EI剔除2026`（EI Compendex DISCONTINUED，2026-07-09 更新，全表 228 条，录入 Final Coverage ≥2022 的 19 条）、
      `WoS剔除2026`（Clarivate 2025-12～2026-07 月度更新，SCIE/SSCI 剔除 16 条，含海洋领域相关的 Sea Technology）。
    - **铁律**：名单按"是否可能出现在当期检索中"筛选——**终检年份早于窗口的条目归存档（`active: false`）**，
      不参与实时判定，避免把早已停检的刊误报为预警。名单支持 `{"name","issn","reason"}` 结构化条目，ISSN 亦可命中。
    - **遗留**：中信所 103 本全表、WoS **ESCI** 剔除全表（量级大）待补录。

23. **周报综述里臆造链接（2026-09-20 实测发生）**：撰写 `weekly/synth/*.md` 深度综述时，凭"期刊+年份+流水号"的
    DOI 规则手写链接，会产出**不存在或指向他文**的 URL。实测两处：Pattern Recognition 的水下偏振重建写成
    `10.1016/j.patcog.2026.113548`（真实 `…114827`）、Frontiers 滑翔机 QC 管线写成 `fmars.2026.1922361`
    （真实 `…1905807`，且 1922361 是另一篇台风论文的 DOI）。
    - **铁律**：综述中每条链接必须**回查 `data/library.db` 的 `url` 字段**，禁止手写；核验脚本见
      「L3 前沿周报与综述板块」小节，交付前必须跑一遍且异常数为 0。
    - 同理，综述中的数字（条数、S/A 数、样本数）应从 `weekly/YYYY-Www.json` 或草稿中取，不得目测估计。

24. **周报只写统计、不写进展**：周报若只有分级分布、期刊频次、Top15 这类统计表，苏老师仍需自己逐条读完才能知道
   "本周发生了什么"。**周报必须包含综述板块**（自动综述 + 深度综述两层，见「L3 前沿周报与综述板块」），
   综述要回答"各领域主要进展是什么"，而不只是给出可检索的清单。

25. **`harvest.py` 分批失败后用 `--dirs` 补跑会静默丢掉已成功方向（2026-09-24 实测）**：OpenAlex 限流时会出现
    「部分方向成功、部分方向 429」的混合状态（本期 9 方向中 4/6/7/8/9 失败，且失败的 4/6/7/8 因预印本通道仍产出了条目）。
    此时若直接 `harvest.py --dirs 4,6,7,8,9` 补跑，**写模式为 `"w"` 会覆盖整个池文件**，已成功的 1/2/3/5 方向全部丢失；
    而 `--resume` 又因「该方向已有条目」把它们判为已完成而跳过——两种直觉做法都会导致数据缺失且不报错。
    - **铁律**：补跑前先 `cp data/pool/YYYY-MM-DD.jsonl data/pool/_bak_YYYY-MM-DD.jsonl`，
      补跑后按 `direction_id` 合并（成功方向取备份、失败方向取补跑结果）并去重，最后核对「合并总数 = 备份中保留方向数 + 补跑方向数」。
    - 补跑前先做连通性探测（单条 `/works?per-page=1`），避免在限流期空跑；
      OpenAlex/Crossref 限流期（503/429）**不要并发调用**，阶段五的举证与核验应串行并留间隔，必要时延后重试。

26. **飞书链路状态会变化，不要在日志里沿用上期结论**：文档 API 与机器人 webhook 是**两条独立链路**，
    token 也会被更换。2026-09-24 实测：机器人 webhook **首次发送成功**（`StatusCode: 0`），
    而文档 API 换成新 token `I0dGdyOwkoo9xQxebq3c3Lw9nrh` 后**仍 404**。
    - **铁律**：每期都要**实际执行**两条链路并**分别记录**结果（成功/失败 + 状态码），
      不得因为"上期 404"就跳过执行或直接写失败；二者均不阻断 GitHub Pages 发布。

27. **去重不能只比 URL：同一成果"往期用新闻稿链接、本期用 DOI 链接"会整条漏判（2026-09-24 实测）**：
    09-15 期收录了中科院海洋所「LeadNet 泛北极冬季冰间水道数据集」，用的是 **qdio 新闻页 URL**；
    09-24 期候选用了 **DOI 链接**（`10.1080/17538947.2026.2728309`），因此「本期 URL 与近 12 期 URL 求交集」
    的结果为 0，去重检查"通过"，但内容实为重复。
    - **铁律**：阶段五去重必须**双路并行**——① URL 集合差；② **成果名/标题关键词 + DOI 尾号**（如 `17538947.2026.2728309`、
      `120317`）在 `posts/` 全量 grep。两条都干净才可判定"无重复"。
    - 反之亦然：本期用新闻页、往期用 DOI 时同样漏判。**凡是"新闻稿 + DOI"并存的成果，两个标识符都要查。**

28. **`gen_html_*.py` 模板里的星期是硬编码的，必须按当日改写**：既有模板由 09-20（周日）派生，
    `date-line` 写死"· 周日"。2026-09-24 为**周四**，若不改写会直接对外发布错误星期。
    - **铁律**：复制上一期 `gen_html_*.py` 时，必须同时改写 `TODAY`、`TODAY_CN`、**星期**与页脚来源，
      并在阶段五增加一项肉眼核对：`date-line` 的日期与星期是否与当日一致。
    - 同类风险：模板中的 `item-badge`、来源声明、条目计数（"本期共 N 条动态"）均由数据驱动或硬编码，
      硬编码项一律列入复制后必改清单。

29. **OpenAlex 2026-10-15 政策变更：无 key 直接瘫痪（2026-10-16 实测）**：变更前 `harvest.py` 用 cursor 翻页稳定取数；
    变更后 **cursor 翻页第 2 页起返回 `401 API key required for cursor paging`**，本次首跑仅得 **454 条**（正常应 3,000+）。
    临时改用 `page=` 基础分页可免 key 跑通，但**同一天内重查询又把共享 IP 日预算（$0.10）耗尽**，
    方向 8/9 及后续重查询全部 `429 Insufficient budget`（`error: 轻查询仍 200`），只能人工补检。
    - **铁律**：本机**必须配置 OpenAlex 免费 API key**（`_openalex_key.txt` 或环境变量 `OPENALEX_API_KEY`），
      `harvest.py` / `verify_paper.py` / `source_metrics.py` 三处均已按此读取；key 有独立 $1/天额度，可同时消除 401 与 429。
    - **安全铁律**：仓库是**公开仓库**，key **严禁**写进任何被 git 跟踪的文件（含脚本、README、MEMORY.md）。
      只允许放本地 `_openalex_key.txt`（已在 `.gitignore`）或环境变量。提交前用 `git check-ignore -v _openalex_key.txt` 复核。
    - 若 401/429 再次出现，先 `py -3 -c "import harvest; print(harvest._oa_key())"` 确认 key 是否被读到，
      再判断是否为额度耗尽（响应含 `dailyRemainingUsd`）或 key 失效。

30. **OpenAlex 会议论文类型值已变更，旧值对任意年份静默返回 0（2026-10-18 实测）**：`type:proceedings-article` 在
    2026-10-18 检索时对**所有年份**均返回 0（阳性对照：2025 全年同样是 0），会议通道长期空转但**不报错**，
    池内"会议论文"实为 0 条却毫无异常提示。正确类型值为 **`type:conference-paper`**
    （2025 全年 8,313 条；2026-10-04~2026-10-18 叠加 OCEAN_TERMS 后 240 条）。
    - **已修**：`harvest.py` 的 `fetch_openalex(want_conf=True)` 分支改用 `conference-paper`。修复后补跑
      `_conf_1018.py` 追加 42 条会议论文（池 6,597 → 6,639），本期据池内新增采纳 ECML PKDD 2026、
      ION GNSS+ 2026 各 1 条。
    - **铁律**：凡依赖外部词表的过滤器（work type、concept、license、OA status 等）都可能被上游静默改值，
      每条检索通道都要有**阳性对照**——用一个"必然能命中"的已知样本定期验证，命中为 0 时先怀疑词表而非"确实没有新论文"。
    - 排查口径：`type:X` 返回 0 时，先跑同条件**全量年份**计数（去掉时间窗）；若全量仍为 0，即可判定为词表失效。

31. **飞书 docx 写入链路的两个隐蔽坑（2026-10-18 定位并修复）**：此前多期把「文档 API 404」误判为
    **token 反复失效**，实际 token 一直正常（`auth/v3/tenant_access_token/internal` 实测 code=0），
    文档 GET 也正常。真正的问题是 `feishu_write_doc.py` 写错了 API：
    - **坑一（报 404）**：写入端点写成 `POST .../docx/v1/documents/{doc_id}/blocks`，该路径不存在。
      正确为 `POST .../docx/v1/documents/{doc_id}/blocks/{doc_id}/children`，
      body 用 `{"children": [...]}`（**不是** `{"blocks": [...]}`）。`{doc_id}` 即页面根块 block_id，追加到文档末尾。
    - **坑二（静默生效失败）**：加粗与超链接必须写在 `text_run.text_element_style` 里
      （`{"bold": true}` / `{"link": {"url": ...}}`）。旧写法 `text_run.style` / `text_run.link` 是非法字段，
      飞书**不报错、返回 200**，但回读时加粗与链接全部丢失——本期回读发现 27 条链接一条都没进去。
    - **坑三（上层信号缺失）**：`run_daily_report.py` 依赖「stdout 含 `SUCCESS`」与 `feishu_doc_url.txt`
      两个信号判定文档链路成败，旧脚本两者都不输出 → 上层永远报「文档写入异常」。已在 main() 补上。
    - **铁律（通用）**：第三方 API 接入后必须 ①校验响应体业务码（`code != 0` 即失败，不能只 `raise_for_status`）
      ②**回读落库结果**核对（数量/链接/样式），本次两条隐蔽坑都是靠回读才发现的。
    - 删除块用 `DELETE .../documents/{doc_id}/blocks/{block_id}/children/batch_delete`，body `{"start_index":0,"end_index":N}`（半开区间，按索引而非 block_id）。

32. **公开仓库严禁硬编码第三方凭证（2026-10-18 苏老师决定整改）**：此前 `feishu_write_doc.py`、
    `run_daily_report.py` 等 **14 个脚本 + `FEISHU_UPLOAD_GUIDE.md`** 把飞书 `APP_ID` / `APP_SECRET`
    明文写在被 git 跟踪的文件里。仓库是公开的，任何拿到 secret 的人都能以该应用身份创建/读取文档。
    - **整改后写法**：一律 `import _feishu_auth` 后 `APP_ID, APP_SECRET = _feishu_auth.get_app_credentials()`。
      `_feishu_auth.py` 读取顺序为「环境变量 `FEISHU_APP_ID`/`FEISHU_APP_SECRET` > 本地 `_feishu_credentials.env`」，
      该 env 文件已加入 `.gitignore`，**绝不入库**。与 OpenAlex key（`_openalex_key.txt`）同一套纪律。
    - **新增脚本铁律**：任何新的第三方 API 凭证，禁止在代码里写字面量；先问「这个仓库公开吗」，
      公开则必须走本地 env 文件通道。提交前用 `grep -rn "<secret>" --include="*.py" --include="*.md" .` 自查。
    - **重要提醒**：删除当前文件的明文只是止血——**secret 已留在 git 历史里，必须去飞书开放平台轮换**
      （重置 App Secret 后同步更新本地 `_feishu_credentials.env`）。
    - **教训**：这次是苏老师主动点出的「安全提醒」才发现的，属于流程盲区。**阶段五五审应增加一项：
      本批改动的文件里是否新增了硬编码凭证。**

33. **飞书日报文档「同日复用」与空壳文档（2026-10-18）**：云空间曾堆积 **137 个日报文档、其中 89 个同日重复**，
    根因是 `feishu_write_doc.py` 每次运行都新建文档、从不复用（历史调试又加重）。
    - **已改**：`create_document_and_write()` 先按「`海洋AI技术日报 YYYY-MM-DD`」标题在云空间精确匹配，
      命中则**清空正文后重写**（`DELETE .../blocks/{doc}/children/batch_delete` + 重新 POST children），
      未命中才新建。实测复用当天文档、重写 137 块、文档总数不增。
    - **铁律**：凡「按天产出、写远程文档」的任务，一律**幂等复用一个固定标识的文档**，禁止每次新建；
      否则重跑/调试会静默堆积，且用户侧看到一堆同名空文档。
    - **空壳文档识别**：块数 = 1（只有页面根块）即为空壳。本次实测 **2026-04-15 ~ 2026-10-16 的飞书日报全是空壳**
      （docx 写入端点失效期只建文档写不进内容），仅 3 月及更早与修复后的 10-18 有真实内容。
      **教训：文档「创建成功」≠ 内容写进去了，必须回读块数。**

34. **Zenodo 概念 DOI 必查 Tombstone（含 410 Gone）（2026-11-14 实测）**：仅凭 OpenAlex 摘要入库会产生死链——
    两条 CS-MACH1 记录 `10.5281/zenodo.23963496`、`10.5281/zenodo.23962620` 实测返回 **HTTP 410 + Tombstone**
    「Test upload of a record / Removed by Owner / 2026-11-04」，均为测试上传后被删；概念 DOI（`/records/` 父记录）
    与版本 DOI 尾号常**差 1**（Tombstone 页引用 DOI 为 `23963497` / `23962621`，即「尾号 +1 规则」第四次复验）。
    - **铁律**：每条 Zenodo 概念 DOI 一律 WebFetch 查 Tombstone（**410 Gone 也须查**，不是只有 404 才算死），
      不能只信 OpenAlex 摘要就入库；去重时按 DOI 尾段数字 grep（概念与版本尾号差 1，不可只比对整串）。
    - 同标题可能存在多条不同 DOI 的测试记录，须逐一 WebFetch 确认，不能看到一条 live 就放行整组。

35. **链接复核须多通道交叉，不可单凭一次结果判死（2026-11-14 实测）**：三类假死/误配会混入或误杀条目：
    - **搜索引擎把旧文日期误配为今年**：观海新闻 `m.guanhai.com.cn/p/31170.html`「海洋所大数据中心新上线 5 套数据集」
      被呈现为 11 月 14 日「日讯」，WebFetch 落地页证实实为 **2020-11-14** 旧文 → 按「事件日 ≠ 报道日」剔除。
      **新闻页必须 WebFetch 读落地页发布时间**，不能采信搜索摘要里的日期。
    - **GitHub 网页 502 ≠ 死链**：沙箱代理对 github.com 网页间歇 `Tunnel connection failed: 502`，
      但 GitHub Releases API 与 WebFetch 均可取到完整 release notes → 改用 Releases API 或 WebFetch 复核，勿判死链。
    - **工具仓库名要核对**：Parcels 官方仓库是 `Parcels-code/Parcels`，不是 `OceanParcels/parcels`（后者会重定向）；
      工具链接以 WebFetch 落地仓库为准。

36. **publish 一律 AST 抽条目，禁用正则（2026-11-05 实测）**：11-04 的 publish 脚本用**正则**从
    `build_daily_1104.py` 抽条目，正则要求 `'source'…'url'…'date'` 连续匹配；而「补录」板块的 `[备注]` 条目
    **没有 `url` 字段**，非贪婪 `.*?` 于是跨过该条目、一路吃到下一组字段，把两段源码之间的原文当成标题/来源，
    直接拼进 `index.html`/`archive.html`（各夹入 5 行 Python 源码明文，`<p>` 未闭合、线上乱码）。
    - **铁律**：publish 脚本**一律 AST 解析**取 `SECTIONS`，显式跳过 `badge == '[备注]'` 或 `url` 为空的条目；
      按行号区间替换污染段前，**先断言区间内确含 `'badge':`**（避免误删）；任何「从构建脚本抽条目」的脚本
      都不得假设每条都有 `url`（修复模板 `repair_publish_1105.py`）。

37. **中文片段去重只取纯中文连续段 `[一-龥]{8,}`（2026-11-11 修正）**：首轮去重用 `[^一-龥A-Za-z0-9]`
    保留英文字母，把 `mmunications`、`CopernicusMa`、`rnicusMarine` 等出版商/机构名英文尾段误判为跨期重复
    （3 次假阳性）。**铁律**：中文去重片段必须只取 `[一-龥]{8,}` 纯中文连续段，含英文尾段会把出版商名误判为重复。

38. **双源无摘要即弃用，但非永久黑名单（2026-11-11 实证）**：OpenAlex `abstract_inverted_index` 与
    Crossref `abstract` **皆空**时弃用该条目、绝不据标题推断；但**弃用不是终局**——Crossref 会后补摘要。
    案例：11-06 因双源无摘要弃用的 `JSTARS.3750434`、`TGRS.3750154`，11-11 期 Crossref 已补全摘要，故重新收录。
    - **铁律**：后续期次对往期弃用条目应**重查 Crossref 是否已补摘要**再定弃用与否；仍严禁据标题推断。

39. **OpenAlex 滤镜与索引滞后细节（累计）**：检索与核验时必须遵守——
    - 滤镜字段：`primary_location.source.issn:`（**不是** `issn:`）、真实空格（**不是** `%20`）、
      `type:conference-paper`（不是 `proceedings-article`，见陷阱 30）。
    - 每次检索要**阳性对照 + 核对 `meta.count`**；`host_organization` 字段**不可靠**，勿据此判定归属。
    - 索引滞后 **T+2/T+3**：当日/次日检索会漏掉最新论文，窗口设计须留余量。
    - 池 jsonl 的 DOI URL **统一小写存储**，去重比对前先归一大小写。

40. **WebSearch 不可用时的四路直连（2026-11-11 实测）**：WebSearch 接口连续 `fetch failed` 时，
    用以下四路直连可完全覆盖阶段二「工具版本 + 机构动态」检索，不必依赖 WebSearch：
    - **PyPI JSON API**（版本号 + `upload_time`）批量查包；
    - **GitHub releases WebFetch**（变更明细，如 hvplot 0.13.0 / xclim 1.0.0 / rioxarray 0.24.0）；
    - **机构新闻页 WebFetch**（CMEMS / GOOS / NCEI 等）；
    - **OpenAlex + Crossref 双源**（摘要与首发日）。
    - 工具条目必须全部由官方 release notes 核实，不写搜来的过期版本。

41. **`harvest.py` 长时间空日志 ≠ 失败（2026-11-14 实证）**：harvest.py 长时间无输出、池文件迟迟未生成，
    易被误判为卡死而中途 kill 或重跑。根因是**输出缓冲 + 池文件在循环末尾一次性写入**。
    - 实证：11-14 期 8,153 行约 17 分钟；11-11 期 8,501 行约 18m51s。
    - **铁律**：不要中途 kill 或重跑；等自然结束后再核验 `data/pool/YYYY-MM-DD.jsonl` 行数是否达标。

42. **补录板块规范（十、补录）（累计）**：漏检有价值时，在日报末尾单列「十、补录」板块，
    置 `count_as_direction=False`，条目 `badge='[备注]'`（**不计入 effective 条数**）；`date` 填**首发日**
    并写明补录原因；页脚来源按 `sections` 动态生成。publish 时须跳过 `[备注]`/无 url 项（见陷阱 36）。

43. **新机器 `git commit` 报 Author identity unknown（2026-11-14 实测）**：新机器首次 commit 会因缺 git 身份报
    `Author identity unknown`。**铁律**：用**仓库级**（不是 `--global`）配置
    `git config user.email sutiany@163.com` / `git config user.name tianyunsu` 后即可通过，
    避免污染全局 git 身份。
