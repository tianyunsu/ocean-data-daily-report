# 海洋AI研究日报系统记忆

> **每次执行注入上下文，只保留「每日必需 + 决策判据」。** 历史台账、事故取证、滚出 3 期窗口的去重标识符、勿再收名单、待拍板事项 → `.workbuddy/memory/ARCHIVE.md`（检索才读）。
> **压缩纪律**：本文件 >16 KiB 会触发注入截断；注入被截断即归档，明细「只搬不改」迁入 ARCHIVE 后本节只留指针，信息零丢失。已完成 8 次压缩：11-04 / 11-05 / 11-06 / 11-09 / 11-11×2 / 11-30 / **12-06（第八次，16,359 B → 12,643 B；压缩前全文逐字迁入 ARCHIVE 第十节）**。**追加前先核大小，超限即归档**。

## 系统配置
- **用户** 苏老师 · **本地自动化ID** `ai`（`FREQ=DAILY;BYHOUR=9;BYMINUTE=0`）· **2026-10-18 起 PAUSED**，手动触发；改回 ACTIVE 即恢复
- **云端 `cloud:11801839`（12-06 P2-3 改）**：`FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0` **周一只读巡检**、**PAUSED**；prompt 用 `CLOUD_PROMPT.md` 第一节（不出日报 / 不写记忆 / 不 commit push），第二节日报备用 prompt **不得粘贴**；是否启用待苏老师单独拍板。日报始终手动触发
- **出刊节奏与 ≤14 天时效窗口冻结不改**（苏老师 12-05 决定：非每天使用电脑）；期刊占比 ≥40%、arXiv ≤50%、待拍板事项不擅自改动
- **仓库** https://github.com/tianyunsu/ocean-data-daily-report ｜ **站点** https://tianyunsu.github.io/ocean-data-daily-report/
- **数据流（12-05 起）**：`data/sections/YYYY-MM-DD.json`（唯一数据源）→ `tools/daily.py build`（AST 注入 `feishu_write_doc.py` 的 SECTIONS）→ `render` → `publish`（幂等）→ `review`/`index` → `finish`（提交 + sha 回读）。**改内容必重跑 build→render→publish**；103 个历史按期脚本冻结 `legacy/`（只读禁执行）；详见 `RUNBOOK.md`
- **Python** Windows `py -3`；Linux/macOS/云端 `python3`（`tools/` 内部用 `sys.executable`）；链接实测用系统 `Python313\python.exe`
- **推送/安全（12-06）**：`push_verify.py` 五态 `synced/ahead/behind/diverged/unknown`，`ls-remote` 主通道 + 只读 API 回退，`GITHUB_TOKEN` 走 `http.extraheader`，`confirm_sync()` 容忍回读滞后；`credential_gate.py` 全仓凭证门禁已接 CI 与 `tests/test_core.py`；`build_site.py` 白名单 + CI `keep_files: false`（gh-pages 1588→152 文件）
- **P2 收紧（12-06，苏老师批准）**：根级 HTML 改显式 `ROOT_HTML_ALLOW`（5 页：index/archive/frontier/metrics/Google 验证）+ 1 MB 护栏 → `_site` 根级 **9 文件 / 285 KB**（原 21 页 / 6.63 MB），16 个历史抓取页 Pages 已 404，并已 `git mv` 到 `legacy/root-pages/`（git rename 内容零改动、可回退；根目录只剩 5 页，说明见 `legacy/README.md`）；CI 加 `concurrency: group=deploy-gh-pages, cancel-in-progress: false`（全量替换须串行、不取消）；出刊节奏与 ≤14 天窗口**不变**
- **OpenAlex key** 本地 `_openalex_key.txt`（gitignore）；读取序「环境变量 `OPENALEX_API_KEY` > 本地文件」，有 key 走 cursor 翻页，无 key 回退 `page=`
- **飞书发布 12-06 起全局暂停**（苏老师决定）：Pages 照常发布；禁执行 `feishu_write_doc.py` / `run_daily_report.py` / 邮件脚本，`notify.py` 默认 `off` 判 `DISABLED`（正常状态，不阻断流程）；恢复须显式 `OCEAN_CHANNELS=on` + 配凭证。2026-12-10 实测：历史中的飞书 App Secret 已失效（code=10014，确认已于 10-18 轮换）；机器人 Webhook 已于 2026-12-10 由 TY 移除。凭证统一 `_feishu_auth`（gitignore）。详见 `RUNBOOK.md`

## 四层架构与期刊分级
- **L0** `harvest.py` → `data/pool/YYYY-MM-DD.jsonl`；**L1** `screen.py`+`tier_engine.py` → `data/library.db` + `data/pool_index.json`；**L2** 日报；**L3** `gen_frontier.py` → `frontier.html` + `weekly_report.py` → `weekly/YYYY-Www.html`。池文件入库，`library.db` 不入库；周报触发＝周日或距上期 ≥7 天，`--end` 取运行当日
- **L1 打分**＝期刊权重（S6/A5/B4/C3/P2.5/D1）×100 + 相关度×8 + 时效 + 海洋契合度
  - **对象 vs 介质**：`ocean/marine/coastal/bathymetry/seabed/fisheries/Arctic…`＝研究海洋；`seawater/water/wave/polar/tide + catalyst/battery/clinical/crop/hydrogel…`＝用海非研究海 → 判 `off` 降权 −150
- **S** Nature/Science/PNAS 正刊及顶级子刊；**A** AGU/Copernicus/IEEE/Elsevier 顶刊、Sci Rep、Ocean Engineering；**B** 主流 SCI / 中文前25%；**C** Frontiers/PLOS/Heliyon 集团刊；**D** MDPI/Hindawi/预警剔除刊 → **强制置底 + 标题标注原因（名单/集团 + 年份）**
- **P 预印本**：已对应期刊则按期刊等级排序并保留「预印本」标注；匹配序 同 DOI → 归一化标题 → `journal_ref` → OpenAlex locations
- **判定顺序**：预印本升级 → 登记表 → 最新预警/剔除名单（只用最新一期，`active` 控制）→ 集团规则 → 指标自动评级 → 待确认
- **阈值** A h≥120 或 h≥70&c≥3；B h≥50 或 h≥30&c≥2 或 c≥4；C h≥8 或 c≥0.5。**已录名单** 中科院2025(5)、中信所2025(14)、EI剔除2026(19/228)、WoS剔除2026(16)
- **铁律** 零覆盖来源组 ≤6；arXiv ≤50%；**期刊占比 ≥40%**；综述链接必须回查 `library.db.url`

## 执行流程与一致性
`阶段0 git pull+sync_skills.py install` → `阶段1 顶会/IEEE（≥5 条初筛）` → `阶段2 harvest+screen+来源矩阵` → `阶段3 daily.py build+render` → `阶段4 daily.py publish+notify.py（DISABLED 留痕）+周报/看板` → `阶段5 quality.py review` → `阶段6 记忆写入+daily.py finish（提交+回读 sha，必做）`
- `ocean-daily-report` skill 是**唯一权威源**，prompt 纯委托；流程调整先改 skill（双副本 `sync_skills.py install/status` 对齐）
- 每期产出：`daily_reports/海洋AI简报_YYYY-MM-DD.html` + `posts/YYYY-MM-DD.html` + `.workbuddy/memory/YYYY-MM-DD.md` + 滚动本文件 + 双路径追加 `automations/ai/memory.md`；**飞书文档自 12-06 起不属必需产出物**
- 规模：每方向 3–5 条、合计 27–45；确无新内容可为 0，**宁缺不凑数**；≤14 天，近 7 天优先；禁同日并行执行
- **内容质量规则（完整版见 SKILL）**：①时效 ≤14 天，14–60 天须豁免说明，>60 天删除（arXiv 看 v1）；2026-12-10 增补 S/A 级期刊论文超期≤7 天（首发 15–21 天）特例，库里未收录方可，机器门见 quality.py::timeliness_ok；2026-12-13 苏老师拍板扩至 B/C 级（同窗口同条件，D 级仍不放行，非期刊仍待拍板）②每条 URL 实测可访问（403/000 用 `verify_paper.py` 复核）、工具版本查官方 release notes、**摘要自原文提取不据标题推断** ③跨期去重三路（URL 集合差 + 中文片段 + DOI/卷期），同 URL 只在一个方向，主页新闻须给具体链接 ④来源矩阵逐组打卡（零覆盖 >6 组须补检），阶段一采纳条目须在阶段三构建时即纳入

## 常见故障（高频 8 行；全表 14 行见 ARCHIVE 8.1 / 第十节）
| 问题 | 解决方案 |
|------|---------|
| 403（MDPI/ScienceDirect/Wiley/AGU/T&F） | 反爬≠死链，`verify_paper.py` 核实；CloudFront 地域封锁 403 属真实不可达，须换源或剔除 |
| Windows git Schannel / OpenSSL EOF、CONNECT 502 | **同时**加 `-c http.version=HTTP/1.1 -c http.sslBackend=openssl`；先保住本地提交 |
| `ls-remote` EOF/502 就判「推送未完成」 | **单通道误判**：改走只读 `GET api.github.com/repos/tianyunsu/ocean-data-daily-report/commits/main` 回读 sha 比对，一致即已同步，**禁止重复补推**（11-24） |
| 未认证 `api.github.com` 返回 **403 rate limit** | **≠ 远端不可达**；`ls-remote` 可用时以其为主通道，配合 Pages 直连 + Actions 网页交叉取证，勿误判推送失败（12-06） |
| `push exit=0` 但紧随回读仍是旧 sha | **回读通道滞后**（API 缓存 / 代理），非推送失败；`push_verify.py` 的 `confirm_sync()` 带延迟独立复核后再下结论，**禁止据此重复补推**（12-06） |
| `github.com` HTTP=000 但 `api.github.com` 200 | **真实推送失败**：API 回读远端 sha 落后即坐实，须待恢复后 push 并回读（11-30） |
| IEEE 论文「超期 3xx 天」/ 按日期窗拉 IEEE 恒返 0 | 日期塌缩：`stage1_ieee_crossref.py` 用 Crossref `created` 定首发日，阶段一 IEEE 组**必须跑** |
| 链接验证列表与最终条目不同步 | 剔除后须同步 `_check_links_*.py`；五审先做 `MISSING`/`EXTRA` 集合比对，双 0 才采信（11-30） |
> 其余（沙箱 SSH、rebase 前先 commit、飞书 API 404 端点、index/archive 源码明文需 AST 抽条目、harvest 输出缓冲、Zenodo 410/新闻页旧文、新机器 author identity、首页 URL 正则）→ ARCHIVE 第十节原文。

## 去重基准
> `posts/` 是**全量存档**，去重脚本必扫全量；本节只留近 3 期指针。最近 3 期＝**12-13 / 12-10 / 12-06**。三期的完整高风险标识符、11-24 及更早清单、勿再收完整名单 → `ARCHIVE.md` 第一 / 二 / 九节与**第十节（压缩前 MEMORY 全文照录）**；检索时按 DOI 尾段数字、期刊简称+卷+页、中英文标题词四路 grep。
- **12-13（30 条，期刊/会议 20 条 66.7%，D 级 2 条，Muse 按需运行）**、**12-10（37 条，期刊/会议 30 条 81.1%，D 级 1 条，Muse 按需运行）**、**12-06（37 条，期刊/会议 17 条 45.9%，Muse 按需运行首期）**；全量见各期当日日志
- **12-13 高风险标识符**：DOI 尾段 jstars.2026.3762016、os-22-4033-2026、lgrs.2026.3761963、jstars.2026.3761410、lgrs.2026.3761986、tgrs.2026.3760539、essd-18-9429-2026、2026gl123187、jmse14232350（D 级）、jstars.2026.3758649、lgrs.2026.3758587、apor.2026.105374、s44183-026-00259-1、s44183-026-00256-4、s41597-026-08847-z、s41597-026-09031-z、apor.2026.105381、essd-18-9407-2026、s41597-026-09000-6、jmse14232276（D 级）；arXiv:2612.06156、2612.11400、2612.01340、2612.04572、2612.10556、2612.11637、2612.11612；其余标识符见当日日志
- **12-10 高风险标识符**：DOI 尾段 2026gl126118、tgrs.2026.3759268（BRU-ConvLSTM）、lgrs.2026.3758585、sciadv.aef3725（S 级超期特例，替换 Rescene-S2S 入列）、2612.02988、fmars.2026.2014757、s43247-026-04212-5、jmse14242378（D 级）、joe.2026.3732926、tgrs.2026.3759885、lgrs.2026.3759753、lgrs.2026.3760645、os-22-3863-2026、lgrs.2026.3758681、2026gl123665、fmars.2026.1933023、2026jc024053、2026jc024108、2026jc024184、os-22-3981-2026、PANGAEA.998881、essd-18-9315-2026、fmars.2026.2031669、PANGAEA.998911、science.aen4327、d41586-026-04018-7、2026jc024520、2026jc024375、2026gl125195、os-22-3937-2026、jpo-d-26-0142.1、tro.2026.3758952、tro.2026.3760662；EDITO 技术更新页、雪龙号 ceweekly 2026/1202/503893、PyPI oceanstream/1.0.0rc4、OpenDrift v1.14.13；质量弃用（双源无摘要，后续期次重查）：ocemod.2026.102874/102870/102871/102864、pocean.2026.103876、marenvres.2026.108606；SST-STCM（tgrs.2026.3757905）与放射性碳数据集（essd-18-8949-2026）为 2026-11-30 期已发，本期初版误收、五审查出后替换；Rescene-S2S（2612.05767）12-10 期发布后被 S 级特例替换，勿再收
- **11-14（37 条，15 条 40.5%）** 已滚出 3 期窗口 → ARCHIVE
- **每期阶段六**：本期全量标识符写当日日志，并把「最易被再次命中」的高风险标识符压成本节一行；滚出 3 期窗口即迁 ARCHIVE
- **标注语义**：新增勿再收条目必须写明属「质量弃用」还是「xx 期已发」，二者不可混

## 漏检核查（取证 ARCHIVE 第四节）
- **根因 1 · IEEE 日期塌缩（系统性）**：TGRS 等刊 OpenAlex `publication_date` 恒为当年 1-1 → 按日期窗拉 IEEE 期刊恒返 0；修复 `stage1_ieee_crossref.py --start/--end`（Crossref `from-created-date`）→ `_stage1_ieee.json`
- **根因 2 · 链接形式不一致**：同一成果可能为 DOI / 出版商直链 / 机构新闻稿 → 只做 URL 集合差会假阴性；去重前须 DOI 归一化，新条目**优先 `https://doi.org/...`**
- **纪律**：核查「是否收录」须同时 grep DOI 尾段数字、期刊简称+卷+页、英文标题词、中文标题词；结论落成「已收录 / 时间窗正当排除 / 系统未运行 / 真实漏检 + 根因」四类之一

## 每日铁律速查（15 条完整原文见 ARCHIVE 第十节 / 取证第七、八节）
1. **五审独立复算去重**，阶段二口头「已去重」不可信；「新闻稿/中文标题 ↔ DOI」两个标识符都查；中文片段只取 `[一-龥]{8,}` 纯中文连续段
2. **期刊占比 ≥40% 在阶段三 `daily.py build` 出数时立即核算**（`summary()` 硬断言），不达标就地补检
3. **方向三/四/六/八是结构性期刊荒漠** → 阶段二用 OpenAlex `title_and_abstract.search` 定向补检
4. **双源无摘要即弃用**（OpenAlex `abstract_inverted_index` 与 Crossref `abstract` 皆空），绝不据标题推断；但**非永久黑名单**，后续期次须重查再定
5. **阶段一 IEEE 组必须跑 Crossref created 通道**；IEEE 首发日以 `created` 为准
6. **build 用 AST 注入 `SECTIONS`**；改内容重跑 `build→render→publish`；`publish` 幂等，重跑**无需** `git checkout` 回滚（旧版「回滚后再 publish」已作废）
7. **Zenodo 概念 DOI 须 WebFetch 查 Tombstone**（含 410 Gone），概念 DOI 尾号常与版本 DOI 差 1；**新闻页须 WebFetch 读落地页发布时间**，防搜索引擎把旧文误配为今年
8. **OpenAlex 滤镜**：`primary_location.source.issn:`、真实空格（非 `%20`）、`conference-paper`（非 `proceedings-article`）、阳性对照 + 核对 `meta.count`；`host_organization` 不可靠；索引滞后 T+2/T+3；池 jsonl DOI URL 小写存储
9. **事件日 ≠ 报道日**；**宁缺不凑数**；**中文条目去重必须用中文片段 grep**；WebSearch 不可用时改走 PyPI JSON / GitHub releases / 机构新闻页 / OpenAlex+Crossref 四路直连；Pages 重建约 100 s，复核加 `?v=n`
10. **补录板块**：漏检有价值时末尾单列「十、补录」（`count_as_direction=False`），`badge='[备注]'` 不计 effective，`date` 填首发日写明原因；footer 来源按 `sections` 动态生成
11. **公开仓库禁硬编码凭证**（统一 `_feishu_auth`，五审含该项 + `credential_gate.py`）；远程文档写入须幂等复用 + 回读；用户指定条目与去重冲突时先核实历史收录并交苏老师拍板
12. **首页 URL 判定**一律 `re.fullmatch(r'https?://[^/]+/?')`，禁用 `/` 计数
13. **同一波官方发布连续多期报道**须改写聚焦未报子项并注明往期关系，不得换链接复述；**卷期页 `Published` 日 / 第三方报道日 ≠ 首发日**
14. **工程入口（12-05）**：一律 `tools/daily.py`（禁复制按期脚本；`publish` 幂等、`finish` 完成即提交）；站点 `build_site.py` 白名单 + CI 全量重建（根级新增页面须登记 `ROOT_HTML_ALLOW`，CI 部署串行）；推送认 `push_verify.py` sha 回读 + `confirm_sync()`；通知缺凭证判 `DISABLED`。详见 `RUNBOOK.md`
15. **12-06 新增**：飞书发布全局暂停（禁执行飞书/邮件脚本，恢复须显式 `=on` + 配凭证；Secret 已于 10-18 轮换，实测失效）；命令前缀跨平台，云端一律 `python3`

## 归档索引
| 需要什么 | 去哪里 |
|---|---|
| 各期全量去重标识符、勿再收名单、已发不重发标注 | ARCHIVE 第一、二节 |
| 已结案事故取证（凭证 / 文档堆积 / 截断 / 11-09 重复闭环 / 11-05 高风险） | 第三节 3.1–3.8 |
| Crossref IEEE 通道实测、日期字段取证、抽查结论、DOI 归一化细则 | 第四节 4.1–4.4 |
| 待拍板事项 / 维护约定 | 第五、六节 |
| 经验判据取证、第六/七次压缩迁入原文（故障表、去重基准、经验教训） | 第七节 / 第八节 8.1–8.4 |
| 11-11 高风险标识符、11-30 新判据取证 | 第九节 |
| **压缩前 MEMORY 全文（第八次压缩，含故障全表 14 行 / 每日铁律 15 条原文）** | **第十节** |
