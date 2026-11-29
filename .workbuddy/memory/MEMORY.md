# 海洋AI研究日报系统记忆

> **本文件每次执行都会注入上下文，只保留「每日必需 + 决策判据」。**
> 历史台账、事故取证、滚出 3 期窗口的去重标识符、勿再收名单、待拍板事项 → **`.workbuddy/memory/ARCHIVE.md`**（检索才读）。
> **压缩纪律**：注入被截断即触发归档；已完成 11-04 / 11-05 / 11-06 / 11-09 / 11-11（第五次）/ **11-11（第六次，因注入截断）** 六次压缩，明细只搬不改迁 ARCHIVE，信息零丢失。

## 系统配置
- **用户** 苏老师 · **自动化ID** `ai`（`FREQ=DAILY;BYHOUR=9;BYMINUTE=0`）· **2026-10-18 起 PAUSED**，任务定义留云端，手动触发；改回 ACTIVE 即恢复
- **仓库** https://github.com/tianyunsu/ocean-data-daily-report ｜ **站点** https://tianyunsu.github.io/ocean-data-daily-report/
- **数据流**：`build_daily_YYYYMMDD.py` 用 repr 正则把 `SECTIONS` 注入 `feishu_write_doc.py` → `gen_html_YYYYMMDD.py` 用 `ast.literal_eval` 读回出 HTML（**改内容只改 build_daily，必须重跑 build_daily 再跑 gen_html**）→ `posts/YYYY-MM-DD.html` + `index.html` + `archive.html` → push → 飞书/机器人
- **Python** `py -3`（全流程）；链接实测用系统 `Python313\python.exe`
- **OpenAlex key** 本地 `_openalex_key.txt`（gitignore）；读取序「环境变量 `OPENALEX_API_KEY` > 本地文件」，有 key 走 cursor 翻页，无 key 回退 `page=`
- **飞书凭证** 唯一入口 `_feishu_auth.get_app_credentials()`（环境变量 > `_feishu_credentials.env`，gitignore）

## 四层架构（2026-09-20）
- **L0** `harvest.py` → `data/pool/YYYY-MM-DD.jsonl`；**L1** `screen.py`+`tier_engine.py` → `data/library.db` + `data/pool_index.json`；**L2** 日报；**L3** `gen_frontier.py` → `frontier.html` + `weekly_report.py` → `weekly/YYYY-Www.html`
- 池文件入库（`.gitignore` 只忽略 `_*.jsonl`），`library.db` 不入库；周报触发＝周日或距上期 ≥7 天，`--end` 取运行当日
- **L1 打分**＝期刊权重（S6/A5/B4/C3/P2.5/D1）×100 + 相关度×8 + 时效 + 海洋契合度
  - **对象 vs 介质**：`ocean/marine/coastal/bathymetry/seabed/fisheries/Arctic…`＝研究海洋；`seawater/water/wave/polar/tide + catalyst/battery/clinical/crop/hydrogel…`＝用海非研究海 → 判 `off` 降权 −150

## 期刊分级
- **S** Nature/Science/PNAS 正刊及顶级子刊；**A** AGU/Copernicus/IEEE/Elsevier 顶刊、Sci Rep、Ocean Engineering；**B** 主流 SCI / 中文前25%；**C** Frontiers/PLOS/Heliyon 集团刊；**D** MDPI/Hindawi/预警剔除刊 → **强制置底 + 标题标注原因（名单/集团 + 年份）**
- **P 预印本**：已对应期刊则按期刊等级排序并保留「预印本」标注；匹配序 同 DOI → 归一化标题 → `journal_ref` → OpenAlex locations
- **判定顺序**：预印本升级 → 登记表 → 最新预警/剔除名单（只用最新一期，`active` 控制）→ 集团规则 → 指标自动评级 → 待确认
- **阈值** A h≥120 或 h≥70&c≥3；B h≥50 或 h≥30&c≥2 或 c≥4；C h≥8 或 c≥0.5
- **已录名单** 中科院2025(5)、中信所2025(14)、EI剔除2026(19/228)、WoS剔除2026(16)
- **铁律** 零覆盖来源组 ≤6；arXiv 占比 ≤50%；**期刊占比 ≥40%**；综述链接必须回查 `library.db.url`

## 执行流程与一致性
`阶段0 git pull+sync_skills.py install` → `阶段1 顶会/IEEE（≥5 条初筛）` → `阶段2 harvest+screen+来源矩阵` → `阶段3 build_daily+gen_html` → `阶段4 发布+飞书/机器人+周报/看板` → `阶段5 五审` → `阶段6 记忆写入`
- `ocean-daily-report` skill 是**唯一权威源**，prompt 纯委托；流程调整先改 skill
- 每期产出：`daily_reports/海洋AI简报_YYYY-MM-DD.html` + `posts/YYYY-MM-DD.html` + `.workbuddy/memory/YYYY-MM-DD.md` + 滚动本文件 + 双路径追加 `automations/ai/memory.md`
- 规模：每方向 3–5 条、合计 27–45；某方向确无新内容可为 0，**宁缺不凑数**；≤14 天，近 7 天优先；禁同日并行执行

## 内容质量规则（完整版见 SKILL）
1. 时效 ≤14 天；14–60 天须豁免说明；>60 天删除（arXiv 以 v1 提交日为准）
2. 每条 URL 实测可访问（403/000 用 `verify_paper.py` 复核）；工具版本须官方 release notes 核实；**摘要自原文提取，不据标题推断**
3. 跨期去重三路（URL 集合差 + 中文片段 + DOI/卷期）；同 URL 只在一个方向；主页新闻须给具体链接
4. 来源矩阵逐组打卡（零覆盖 >6 组须补检）；阶段一采纳条目须在阶段三构建时即纳入，非事后补丁

## 常见故障（完整表见 ARCHIVE 8.1）
| 问题 | 解决方案 |
|------|---------|
| Windows push 沙箱拦 `~/.ssh` | Bash + `dangerouslyDisableSandbox: true` |
| rebase 因未提交改动失败 | `screen.py` 会改 `journal_tiers.json`/`pending_journals.txt` → **先 commit → 再 rebase → 再 push** |
| 403（MDPI/ScienceDirect/Wiley/AGU/T&F） | 反爬≠死链，`verify_paper.py` 核实 |
| 飞书 API 404 | 根因是端点写错非 token：`POST .../documents/{doc}/blocks/{doc}/children`（body `children`）；样式须放 `text_run.text_element_style`（SKILL 陷阱 31） |
| `index/archive` 出现 Python 源码明文 | publish 正则跨节捕获 → 一律 **AST 抽条目 + 跳过无 url/`[备注]` 项**，替换前断言区间含 `'badge':`（模板 `repair_publish_1105.py`） |
| `verify_paper.py` 判 IEEE「超期 3xx 天」 | 日期塌缩伪告警；首发日以 `stage1_ieee_crossref.py` 的 Crossref `created` 为准 |
| `harvest.py` 长时间空日志、池文件未生成 | 输出缓冲 + 池文件在循环末尾一次性写入，非失败；11-14 实证 8,153 行约需 17 分钟 |
| Zenodo 410 / 新闻页旧文误配 / GitHub 网页 502 | 概念 DOI 一律 WebFetch 查 Tombstone（410 亦须查）；新闻页须读落地页发布时间（观海新闻实为 2020 旧文被误配为 2026）；github.com 502 多为沙箱代理，改用 Releases API 或 WebFetch 复核，勿误判死链 |
| 新机器 `git commit` 报 Author identity unknown | 仓库级 `git config user.email sutiany@163.com` / `user.name tianyunsu`（勿用 --global） |
| `git push` 报 `CONNECT tunnel failed, response 502` | 本地代理对 `github.com` 的 502，非权限/冲突（`api.github.com` 仍 200）；先保住日报发布提交，记忆提交待网络恢复后补推，并**同日 `ls-remote` 回读 HEAD**，否则跨机器去重基准落后一期 |
| git 报 Schannel `server closed abruptly` / OpenSSL `unexpected eof` | Windows TLS 后端与本地代理不兼容；**必须同时**加 `-c http.version=HTTP/1.1 -c http.sslBackend=openssl`（单独任一均失败）；11-24 fetch 实证成功，push 仍可能间歇 EOF/502 |
| WebFetch 返回 CloudFront 403「block access from your country」 | 地域封锁属真实不可达，与反爬 403 不同；须换权威可访问源或剔除，不得当作「可复核后收录」（KNKX 11-24） |
| `ls-remote` 报 TLS EOF/502 就判「推送未完成 / ahead N」 | **单通道误判**：push 可能已成功、仅回读被代理阻断；须改走只读 `GET api.github.com/repos/tianyunsu/ocean-data-daily-report/commits/main` 回读 sha+message 与本地 HEAD 比对，一致即已同步，**禁止重复补推**（11-24 实证：API `699ce6a` = 本地 HEAD，而 `ls-remote` 仍 EOF；Pages 200） |

## 去重基准
> `posts/` 是**全量存档**，去重脚本必扫全量；本节只留当期指针。最近 3 期＝**11-24（本期）/ 11-14 / 11-11**；11-09 及更早的完整清单与高风险标识符已迁入 `ARCHIVE.md` 第一节 / 8.2；勿再收完整名单见第二节。

- **11-24（37 条，期刊/会议论文 17 条 45.9%）· 全量见当日日志**。高风险：文鳐新一代、海境·涡流 2.0 / AReP、`tip.2026.3753657` UIEMono、`tgrs.2026.3756018` AOG-Net、`arXiv.2611.24864` NereidVLA、`zenodo.24305811` EMO BON、`zenodo.24395655` OCEANITY、`essoar.15012546` 算子推断、`sciadv.aeh9058` WenHai-E2E、`zenodo.24228190` Seafloor Atlas、`jstars.3753633` SeaIceGS、OceanVal v0.7.2、`tgrs.3752130` CryoSat-2、`10.17882/121534`、`s41597-026-08671-5` ZOOGoN-40Y、`zenodo.24421596` ObsSea4Clim、`jstars.3755137` IHA、`j.jag.2026.105676` ObsGate-SST、`tgrs.3754725` GNSS-R、`zenodo.24153999` TropFlux v2.0、`lgrs.3753722` WaveletMAE、`s41597-026-08549-6` 物种分布、`mf26073` IMOS AODN、`s44183-026-00254-6` GFW、`figshare.34004517` MRIO、`zenodo.24225571` YH-CoralGeo、`essd-18-8275-2026` BOWTIE、`9g24-5784` Ryofu Maru、`h2f6-9302` Arafura、CMEMS November 2026 release / CIGAR、汕头环评 `post_2585395`、海上智能数据集成中心、OmniEarth v1.5.1、`zenodo.24450179`、`zenodo.24386544/24386515`、`lgrs.3753460` HRRP-ShipSAR。
- **11-14（37 条，期刊/会议论文 15 条 40.5%）· 全量见当日日志**。高风险：`isprsjprs.2026.10.039` RSCR、`zenodo.24118316/24118317` WindWaveNet、`r675ggkjxv.1`、`tsxgjvfztb`、`tverdf`、`egusphere-2026-6750`、`bams-d-25-0144.1` CyclObs、`figshare.34981021` SAGE、`zenodo.24084120` DINEOF-HPC、`02783649261500488` MariSense、`t20261110_2942266` 人工智能+自然资源、`2026-11-3-copernicus-sentinel-1-sar`、`2026-11-3-temporary-geolocation-issue`、`ex2701`、`t20261104_8303183` 科学轮坞修、parcels 4.0.3 / h5netcdf 1.8.3、`joe.2026.3731092`、`joe.2026.3723735`、`tgrs.2026.3752947`、`pone.0360659`、`joes.2026.100791`、`zenodo.24113153`、`zenodo.24019558`、`236183-ms`、`jstars.2026.3751751`、`rs18213810`、`s11802-026-6597-9`、`2026jb034067`、`zenodo.23947602`、COP31 Open Ocean Data Initiative、Ocean DNA Explorer、CMEMS 11-24 samples、SEANAV、深蓝脉动。
- **11-11（40 条，期刊/会议论文 22 条 55.0%）· 全量见当日日志**。高风险：`arXiv.2611.14136` HaiRuo、`s41467-026-78009-7`、`apor.2026.105325`、`10.1121/10.0047249`、`3767308.3835401`、`3849740.3856205`、`jstars.3750434`、`tgrs.3750154`、`essd-2026-872`、`s10044-026-01803-y`、`essd-18-8149-2026`、`gji/ggag484`、`arXiv.2611.04893`、`2754172`、`lno.70539`、`10.17882/121223`、`essd-18-7817-2026`、`sciencedb.space.00351`、`zenodo.23899404`、`zenodo.23769249`、`os-22-3595-2026`、`jappgeo.2026.106569`、`oceans7060092`、`eyxm-2007`、`2755548`、CMEMS 2026 Hackathon、`zenodo.23873530`、`p14hjmm9`、`essd-2026-860`、`zenodo.24086682`、`2026jc024517`、`2026ms005804`、`arXiv.2610.41596`、`s41598-026-79099-5`、`2026jc024460`、hvplot 0.13.0 / xclim 1.0.0 / rioxarray 0.24.0、`tc-20-6283-2026`、`zenodo.23992331`。
- **每期阶段六**：把本期全量标识符写入当日日志，并把「最易被再次命中」的高风险标识符压成本节一行；滚出 3 期窗口即迁入 ARCHIVE。
- **标注语义**：新增勿再收条目必须写明属「质量弃用」还是「xx 期已发」，二者不可混。

## 漏检核查（完整取证 ARCHIVE 第四节）
- **根因 1 · IEEE 日期塌缩（系统性）**：TGRS 等刊 OpenAlex `publication_date` 恒为当年 1-1 → 按日期窗拉 IEEE 期刊恒返 0。修复 `stage1_ieee_crossref.py --start/--end`（Crossref `from-created-date`）→ `_stage1_ieee.json`，**阶段一 IEEE 组必须跑**。
- **根因 2 · 链接形式不一致**：同一成果可能用 DOI / 出版商直链 / 机构新闻稿 → 只做 URL 集合差会假阴性；去重前须 DOI 归一化，新条目**优先 `https://doi.org/...`**。
- **纪律**：核查「是否收录」须同时 grep DOI 尾段数字、期刊简称+卷+页、英文标题词、中文标题词；处置结论落成「已收录 / 时间窗正当排除 / 系统未运行 / 真实漏检 + 根因」四类之一。

## 每日铁律速查（取证原文 ARCHIVE 第七节 / 8.4）
1. **五审独立复算去重**，阶段二口头「已去重」不可信；「新闻稿/中文标题 ↔ DOI」两个标识符都查；中文片段只取 `[一-龥]{8,}` 纯中文连续段（含英文尾段会把出版商名误判为重复，11-11 修正）。
2. **期刊占比 ≥40% 在阶段三 `build_daily` 出数时立即核算**，不达标就地补检，别等五审。
3. **方向三/四/六/八是结构性期刊荒漠** → 阶段二用 OpenAlex `title_and_abstract.search` 定向补检。
4. **双源无摘要即弃用**（OpenAlex `abstract_inverted_index` 与 Crossref `abstract` 皆空），绝不据标题推断；但**非永久黑名单**——Crossref 会后补摘要，后续期次须重查再定（11-11 实证 `JSTARS.3750434`/`TGRS.3750154` 由弃用转为收录）。
5. **阶段一 IEEE 组必须跑 Crossref created 通道**；IEEE 首发日以 `created` 为准。
6. **publish 一律 AST，禁用正则**；改内容必重跑 build_daily → gen_html；改数据源后 `git checkout <首发commit>^ -- index.html archive.html` 再 publish。
7. **Zenodo 概念 DOI 须 WebFetch 查 Tombstone**（含 410 Gone；11-14 两条 CS-MACH1 均因「测试上传被删」被剔除）；概念 DOI 尾号常与版本 DOI 差 1，按尾段数字 grep；**新闻页须 WebFetch 读落地页发布时间**，防搜索引擎把旧文日期误配为今年。
8. **飞书回读校验** `code=0` / 块数 / 链接数 / 新条目已写入 / 旧重复已移除；HTTP 200 ≠ 业务成功。
9. **OpenAlex 滤镜**：`primary_location.source.issn:`（非 `issn:`）、真实空格（非 `%20`）、`conference-paper`（非 `proceedings-article`）、阳性对照 + 核对 `meta.count`；`host_organization` 不可靠；索引滞后 T+2/T+3；池 jsonl DOI URL 小写存储。
10. **事件日 ≠ 报道日**；**宁缺不凑数**；**中文条目去重必须用中文片段 grep**；工具版本查官方 release notes；**WebSearch 不可用时改走 PyPI JSON / GitHub releases / 机构新闻页 / OpenAlex+Crossref 四路直连**；GitHub Pages 重建约 100 s，复核加 `?v=n`。
11. **补录板块**：漏检有价值时末尾单列「十、补录」（`count_as_direction=False`），`badge='[备注]'` 不计 effective，`date` 填首发日并写明原因；footer 来源按 `sections` 动态生成。
12. **公开仓库禁硬编码凭证**（统一 `_feishu_auth`，五审含该项）；远程文档写入须幂等复用 + 回读；用户指定条目与去重冲突时先核实历史收录并交苏老师拍板。

## 归档索引
| 需要什么 | 去哪里 |
|---|---|
| 各期全量去重标识符、勿再收名单、已发不重发标注 | `ARCHIVE.md` 第一、二节 |
| 已结案事故取证（凭证 / 文档堆积 / 截断 / 11-09 重复闭环 / 11-05 高风险） | 第三节 3.1–3.8 |
| Crossref IEEE 通道实测、日期字段取证、抽查结论、DOI 归一化细则 | 第四节 4.1–4.4 |
| 待拍板事项 / 维护约定 | 第五、六节 |
| 经验判据取证数字、第六次压缩迁入的原文（故障表、去重基准、经验教训） | 第七节 / **第八节 8.1–8.4** |
