# 自动化 ai 执行摘要（与 .workbuddy/automations/ai/memory.md 同步维护）

## 2026-11-02 期（周一·**W45 周报**）
- **日报**：32 条（一4/二3/三3/四3/五6/六3/七4/八3/九3），9 方向全有内容；commit `9816e24`（日报）+ `02571e9`（weekly 2026-W45 + frontier）。
- **周报判定**：距 W43（10-25）8 天 ≥7 → 触发；产出 2026-W45（窗口 10-20~11-02，池内 660 · S/A 124 · 综述样本 551）+ 深度综述（36 链接：29 条回查 library.db 命中、4 个唯一新闻链接池外全实测 200，0 臆造）。**ISO 期号跳号**：11-02 为 W45，W44 期号不存在（周日→周一触发所致），已在日志说明。
- **阶段零**：起点 `9b13c28`；pull 最新；sync_skills 一致。
- **规模指标**：harvest 7,264 行 → 池内 244（?78/A42/B38/C26/D15/P21/S4）→ 32 条，留存率 13.1%；arXiv 3.1%、期刊 84.4%、零覆盖组 1（顶会）。
- **阶段一**：会议通道 47 条海洋候选、RA-L 窗口 46 条（海洋 4 条），但**候选在 OpenAlex/Crossref/S2 三处均无摘要、ScienceDirect/ACM 反爬**，按「无摘要不收」纪律本期顶会/IEEE 组零覆盖并留痕（非检索失效）；IEEE 期刊 TGRS 日期塌缩问题延续。
- **去重**：URL/中文标题/DOI 三路跨期 0 命中。
- **五审**：①32 链接实测 9 异常（8×403 Wiley/MDPI/AGU/OUP + 1 ERR），全部 Crossref 复核为真 → 死链 0；②时效 ≤7天20/8-14天12/>14天0；③D 级 2 条（Buildings、Applied Sciences）置底+标注；④32 条落在 27–45 区间；⑤无新增硬编码凭证。
- **踩坑**：`publish_1102.py` 首次运行 WEEKDAY 与 excerpt 数据源仍是上期（前一次 patch 因 assert 提前退出未落盘）→ 回滚 index/archive 后重跑，终态「周一 / 32 条」。
- **飞书**：`ZRdbd6qXfoZHGcxdr77cmimZnEb`，157 块，同日复用；机器人 webhook code=0；邮件未配置跳过。
- **新经验**：①Elsevier/ACM/OUP 新刊摘要三源齐缺 → 从池 jsonl 的 abstract 字段筛候选，无摘要即不收；②周报 ISO 期号会因周日→周一跳号，建议改按「距上期天数」命名。
- **待苏老师确认**：自动化 `ai` 状态此前查询显示 ACTIVE（记忆为 10-18 设为 PAUSED），本次仍为手动/定时触发，未擅自变更。

## 2026-11-04 期（周三 · 无周报）
- **日报**：**40 条**（一5/二4/三5/四4/五5/六4/七4/八5/九4），9 方向全有内容；commit `9dfe95c`（34 条首版）→ **`dddc2e9`（40 条终版）**。
- **周报判定**：周三，距上期 W45（11-02）仅 2 天，不满足「周日或距上期 ≥7 天」→ **不触发**，已在日志留痕。
- **阶段零**：起点 `d4e14ff`；pull 最新；sync_skills 9 文件一致。
- **规模指标**：harvest 7,325 行 → 池内 244（?98/A41/B46/C26/D18/P12/S3）→ 40 条，留存率 16.4%；arXiv 7.5%、**期刊 40.0%（16/40）**、零覆盖组 6。
- **阶段一**：`type:conference-paper` 通道 473 条；RA-L 7 条（海洋 4）；JOE/TGRS/GRSL/JSTARS/GRSM/T-RO/TNNLS/TIP 窗口全 0（IEEE 日期塌缩延续）。采纳 ACM MM 2026 GreenToken + RA-L ISOPoT，**顶会与 IEEE 两组均非零覆盖**。
- **核心插曲**：首版 34 条期刊占比仅 **29.4%**（<40% 硬指标）→ 用 OpenAlex `title_and_abstract.search` 六组定向补检定向下补 6 篇期刊（Scientific Drilling GEODESC、JAWRA OSTDS、JTECH X 波段波向、BAMS NNJA、ESSD IBRA、L&O Methods 小波）→ 40 条、期刊占比 40.0% 达标，随即回滚 index/archive 重跑 publish。
- **去重**：URL 集合差 0、DOI 0、中文片段「小波」3 期命中均不同事件；主动剔除 `fmars.2026.1909271`（10-16 已发）与 `os-22-3403-2026`（GLODAPv3 已 3 期覆盖）。
- **五审**：①40 链接实测 12 非 200（ACM/IEEE/Wiley×3/AGU/MDPI/SEC/Zenodo×2/Seabed2030/CIOOS 反爬 + sciencenet 禁 HEAD），6 条新增 DOI 均取到完整摘要 → 死链 0；②时效 ≤7天18/8-14天22/>14天0；③零覆盖 6 组（Elsevier/T&F/SAGE/ACS-RSC/Science-AAAS/IOP）≤6 通过；④40 ∈ 27–45，各方向 3–5；⑤D 级 1 条（WindAnalysis，MDPI Computers）置底+标注。
- **飞书**：`KJFxdx1a6oZDFGx7fnjcLe1fnvh`，清空 165 块 → 写 189 块 / 7 批，回读 190 块一致；机器人 webhook code=0；邮件未配置跳过。
- **新经验**：①期刊占比须在阶段三定稿时核算，不能拖到五审；②方向三/四/六/八是结构性「期刊荒漠」，须在阶段二就用 OpenAlex 定向补检；③OpenAlex `host_organization` 滤镜不可靠（返 Springer/OUP），不能判定出版商零覆盖；④filter 值写 `%20` 会被二次编码导致恒返 0 且不报错，须用真实空格；⑤GitHub Pages 重建约 100 s，复核须等待并加 `?v=`。
- **待苏老师确认**：①D 级加严三选一（引用门槛 / 每日配额 ≤2 条 / Frontiers 并入标注）；②周报 ISO 期号跳号是否改「距上期天数」命名；③自动化 `ai` 状态查询为 ACTIVE 与 10-18 记忆 PAUSED 不一致。

## 2026-11-04 期 · 补录（10:43 苏老师拍板）
- **触发**：核查 4 篇抽查文章（1 已收录 / 1 早于上线 / 1 双源无摘要 / 1 真实漏检）后，苏老师回复「补录」。
- **做法**：日报末尾新增**「十、补录 · 往期漏检勘误」**板块，补录 2 篇 TGRS（KunPeng 首发 2026-06-30、GBM 洋面锋 2026-02-03），①③ 做成 `[备注]` 台账条目。不散进 9 方向——方向一/五已满 5 条，散入会破上限。
- **条数**：40 → **42**（另 1 条备注不计）；header「42 条 / 9 方向」，板块 10 个。
- **口径**：`count_as_direction=False` 使补录板块不计方向数；`[备注]` 不计 effective；补录 `date` 填首发日、正文写明漏检原因，五审时效 **>14 天 2 条**须单列说明而非判违规。
- **顺带修复**：gen_html footer「本期来源」原为 11-02 写死列表（派生到新期即失真）→ 改为按条目 `source` 动态去重生成。
- **发布**：commit `2096ca1`；线上 posts/index/archive 均 200、posts 页 64,507 字节；飞书 `KJFxdx1a6oZDFGx7fnjcLe1fnvh` 清 189 块 → 写 204 块 / 7 批；webhook code=0；邮件未配置。
- **验证**：死链 0（15 条非 200 全为反爬/沙箱波动，Sci Rep 与 ESSD 复测 GET 200、L&O Methods 403 属 Wiley 反爬）；URL/DOI 跨期 0 重叠；「GBM」往期 3 处命中均为 LightGBM。

## 2026-11-05 期 · 自动化执行（周四）
- **触发**：苏老师手动触发自动化 `ai`（rrule 仍 PAUSED，任务定义留云端）。
- **条数**：**32 条 / 9 方向**（一5/二3/三3/四3/五5/六3/七4/八3/九3），**期刊 14 条 = 43.8%**（≥40% 在阶段三定稿即核算），学术类 59.4%，D 级 0 条。
- **阶段一**（本期首次完整验证 11-04 新增修复）：`stage1_ieee_crossref.py` 窗口 10-22~11-05 → total 414 / ocean_hits 33；8 条 IEEE 论文全部来自该通道（VesselBench、QuaSAR、SWOT 15 弧秒、CAT 3D、SonarT165、AUV 洋流抑制、PPAP、GLHR）。会议通道采纳 CIKM 2026 两条（EarthOracle、AquaNord-SE）。
- **阶段二**：harvest 7,437 条 → 池内 254 条（`{'?':107,'A':42,'B':50,'C':23,'D':17,'P':12,'S':3}`）；方向三/四/六/八仍为期刊荒漠，阶段二即用 WebSearch 补中文机构动态与工具版本。
- **弃用**：`oceaneng.2026.129259`、`isprsjprs.2026.10.039/.038`、`TGRS.2026.3749930` —— OpenAlex + Crossref 双源无摘要。
- **发布**：commit `8082592`；Pages 三页 200、posts 条目数 32；飞书新建 `ARz7dXPgNoulsyx2yykcgEONnqX`（157 块 / 6 批，回读 158 块，同日同名文档 1 个）；webhook `code:0`；邮件未配置。**周报不触发**（周四，距 W45 仅 3 天）。
- **事故修复**：11-04 的 publish 用正则抽条目，遇无 url 的 `[备注]` 条目跨节捕获，把 build 脚本源码明文写进 `index.html`/`archive.html`（线上乱码）。本期以 `repair_publish_1105.py`（AST + 行区间断言）重写 11-04 卡片与归档条目并插入 11-05，线上污染计数归零。
- **新经验**：①publish 一律 AST，禁用正则；②IEEE Crossref created 通道已在真实窗口验证有效；③无摘要弃用清单已成型，Elsevier/IEEE 双源缺摘要比例仍高；④MEMORY.md 二次压缩 16,444→16,206 B，11-04 清单与漏检明细迁 ARCHIVE。

## 2026-11-06 期 · 自动化执行（周五）
- **触发**：苏老师手动触发自动化 `ai`（rrule 仍 PAUSED，任务定义留云端）；起点 `1315086`，pull 已最新，sync_skills 同步 9 文件。
- **条数**：**36 条 / 9 方向**（一5/二3/三4/四5/五5/六4/七4/八3/九3），**期刊 15 条 = 41.7%**（阶段三定稿即核算达标）、arXiv 11.1%、会议/顶会 5 条、D 级 0 条；时效 10-23~11-05 全部 ≤14 天（≤7 天 25 条）。
- **阶段一**：IEEE Crossref created 通道 total 414 / ocean_hits 33；采纳 JOE×2 + TGRS×2。顶会采纳 NeurIPS 2026 四篇（Nereus / PhysFTM / GNN-VIEW / BGC 零样本校正）+ ADIPEC 2026 一篇。
- **阶段二**：harvest 7,785 条 → 池内 259 条（`?107/A42/B49/C28/D16/P14/S3`）；结构性期刊荒漠延续，阶段二即用 OpenAlex 八组定向补检，补入 15 篇有摘要期刊论文。
- **新发现**：Zenodo 概念 DOI `10.5281/zenodo.23930484`（EOSC Marine D1.1 Handbook）实际跳转到作者撤回的 Tombstone → 已剔除；今后 Zenodo 条目须 WebFetch 复核落地页状态。另弃用 4 例 IEEE 双源无摘要论文。
- **发布**：commit `e7c10bb` + `ed0e832`；Pages 三页 200、posts 条目数 36、源码污染计数 0；飞书新建 `Bnhfd1YYHoIRtqxLLazcjhK3n0g`（173 块 / 6 批，回读 174 块 / 18,050 字符，36 条标题全命中，同日同名 1 个）；webhook code=0；邮件未配置。**周报不触发**（周五，距 W45 仅 4 天）。
- **五审**：链接 12 条非 200 全为 IEEE/T&F/AGU/CSIRO/OnePetro 反爬（已用 `verify_paper.py` 回查元数据），死链 0；URL/DOI 与中文标题片段跨期 0 重复；来源矩阵打卡模板 10 行全 Y、零覆盖 0 组，细分未采纳出版商组均已给出关键词与归因。
- **记忆**：新建 `.workbuddy/memory/2026-11-06.md`；MEMORY.md 第三次压缩 16,332→15,910 B（11-05 清单与漏检明细迁 ARCHIVE）并滚动 11-06 基准；ARCHIVE 第一节新增 11-06 全量 36 项；新增「Zenodo Tombstone」「双源无摘要」两条经验。
- **遗留**：邮件凭证未配置；跨期三项待拍板（D 级加严 / 周报期号 / 自动化 `ai` 状态）未变。

---

## 2026-11-11（周三）· 自动化执行
- **阶段零**：承接 11-09 收尾（ARCHIVE 补 11-09 全量 36 项 + 3.7/3.8 + 第七节；MEMORY 第五次压缩 18,192→16,154 B；commit 30428ec）；sync_skills 9 文件一致；pull --rebase + push 后 HEAD==ORIGIN==30428ec。**因注入截断执行第六次压缩**：MEMORY 16,154→9,727 B，原文迁 ARCHIVE 第八节 8.1–8.4。教训：注入预算按字符/token 计而非字节。
- **阶段一**：IEEE Crossref created 通道 ocean_hits 21（4 条 11-09 已发、9 条新增双源无摘要弃用）；OpenAlex 会议通道 236 候选 / 180 去重；MARINER 会议版判为 04-15 已发剔除；oceanpy 2.0.8 名称误导弃用。合格初筛 ≥5 条全部在阶段三构建时纳入。
- **阶段二**：harvest 8,501 行 → screen 池内 248 条（?92/A37/B53/C26/D17/P19/S4）；OpenAlex 八组定向补检 93 条；PyPI JSON + GitHub releases + 机构新闻页替代连续 fetch failed 的 WebSearch；4 条真重复剔除（zenodo.23777351 / s40623-026-02566-w / lom3.70102 / 2118.235285-ms，均 11-04 或 11-06 期已发）；5 条 Zenodo 概念 DOI 全部 WebFetch 复核 live、非 Tombstone，尾号 +1 规则 5/5 命中。
- **阶段三/四**：40 条 9 方向（一5 二5 三3 四5 五5 六5 七5 八3 九4），期刊/会议论文 22 条 55.0%，arXiv 3 条 7.5%；build_daily_1111.py → gen_html_1111.py（动态日期 + 周三）→ publish_1111.py（AST 抽条目 + 期刊占比断言）；commit f70b714，HEAD==ORIGIN，工作区干净；飞书 AcPWdWPHXonv9NxXVovcWZQmnOc 189 块且按标题幂等复用（清空旧 189 块后重写），webhook code=0，邮件凭证未配置跳过；**周报不触发**（周三，距 W46 仅 2 天）。
- **五审**：URL 实测 200×20 / 202×2 / 403×11 / 000×7，死链 0（403 为反爬、000 为代理波动，均经 WebFetch 或 OpenAlex+Crossref 复核）；时效 10-29~11-10 全在 14 天窗口；来源矩阵 16 组逐组打卡、零覆盖 0 组；归类与条数达标；三路去重 0 重复。两处口径修正：中文片段只取纯中文连续段、HTTP 状态码 int/str 归一。
- **记忆**：新建 .workbuddy/memory/2026-11-11.md（含 40 项全量标识符与弃用台账）；MEMORY.md 滚动 11-11 基准并补 4 条活跃判据；ARCHIVE.md 第八节承接第六次压缩原文；本文件双路径追加。
- **新经验**：①双源无摘要弃用非永久黑名单（Crossref 会后补摘要，11-11 转收 JSTARS.3750434 / TGRS.3750154）②WebSearch 失效时四路直连替代通道 ③中文片段去重须用纯中文连续段 ④Zenodo 概念 DOI 尾号 +1 第三次复验 5/5 命中。
- **遗留**：邮件凭证未配置；跨期三项待拍板（D 级加严 / 周报期号 / 自动化 ai 状态）未变；11-09 期未见本文件追加记录。

---

## 2026-11-14（周六）· 自动化执行
- **跨机器**：主力机完成阶段零/阶段一部分后用户中断并切换工作区；新机器当前目录无 .git、posts 只到 11-06 → 读 SETUP_NEW_MACHINE.md，备份本地 ignore 文件后以远端 main=16547db 为权威源就地 git init + reset --hard FETCH_HEAD 对齐；sync_skills 9 文件一致；仓库级配置 git 身份（首次 commit 报 Author identity unknown）。
- **阶段一**：IEEE Crossref created 通道 ocean_hits 44；OpenAlex 会议通道 160 条 / 320 去重；定向补检 10 组 122 条 / 110 去重；汇合 311 条全量 → 55 条优质，另出 87 条宽口径候选。合格初筛 ≥5 条全部在阶段三构建时纳入（IEEE×4 + ADIPEC×1）。
- **阶段二**：harvest 8,153 行（约 17 分钟，日志空≠失败）→ screen 池内 242 条（?93/A35/B50/C25/D17/P18/S4）；posts 88 期去重黑名单 1553 URL / 429 DOI；来源矩阵 10 行逐组打卡，零覆盖 1 组（标准与治理，已当场补检归因「本期确无新内容」），≤6 通过。
- **阶段三/四**：37 条 9 方向（一5 二5 三3 四4 五5 六5 七3 八3 九4），期刊/会议论文 15 条 40.5%，arXiv 0 条；build_daily_1114 → gen_html_1114（动态日期/周六/页脚）→ publish_1114（AST + 占比断言）；commit 78cbed9，push 16547db..78cbed9 成功，index/archive 源码污染计数 0。**周报不触发**（周六，距 W46 5 天）。
- **五审**：37/37 链接有效、0 死链（31×200 + 4×403 反爬经 verify_paper.py 复核 + 2×本地代理抖动经串行复测/WebFetch 确认）；1 条真实死链 zenodo.23963496（410 Tombstone）剔除并替换为 ESA Sentinel-2B 定位异常，完整重跑 build→gen→publish；时效 11-01~11-13 全 ≤14 天；三路去重 URL/DOI 尾段/纯中文连续段均 0 命中；页脚按 sections 动态生成。
- **飞书/机器人**：本机缺 _feishu_credentials.env 与全部相关环境变量 → feishu_write_doc.py 退出 1、run_daily_report.py token code=10003 且 webhook/邮件跳过（退出 0），按「失败不阻断发布并记日志」处理，留痕 _channel_1114.log。
- **记忆**：新建 .workbuddy/memory/2026-11-14.md（含 37 项全量标识符、覆盖打卡表、弃用台账）；MEMORY.md 滚动 11-14 基准并补 3 条故障/1 条铁律；本文件双路径追加。
- **新经验**：①Zenodo 概念 DOI 须查 410 Tombstone（两条 CS-MACH1 均为测试上传被删）②搜索引擎会把 2020 旧文误配为今年，新闻页须 WebFetch 读发布时间 ③github.com 502 多为沙箱代理，改用 Releases API/WebFetch 交叉复核 ④Parcels 官方仓库是 Parcels-code/Parcels ⑤新机器 git 身份须仓库级配置。
- **遗留**：本机飞书文档/机器人/邮件三条链路未送达（凭证缺失）；下期优先候选 `10.1088/3049-4753/aebe34`（IOP，DOAJ 收录，11-05，因方向一满 5 条未收）；跨期三项待拍板（D 级加严 / 周报期号 / 自动化 ai 状态）未变。
- **收尾补记**：记忆提交 `1eac177` 因本地代理 github.com 502 一度未推送，网络恢复后补推成功（`78cbed9..1eac177 main -> main`），远端与本地 HEAD 一致；Pages 复核 11-14 期卡片与 `posts/2026-11-14.html` 链接有效。

## 2026-11-24（周二）· 手动执行（与自动化共用同一流程）

- **阶段零**：`sync_skills.py install/status` 9 文件一致；远端 `main=83a9867`（定时任务云端快照 chore），API 复核 11-15~11-23 无漏期；本地 11-14 补记 rebase 遇同日日志 add/add 冲突，双方内容全保留合并。
- **阶段一/二**：IEEE Crossref created 57 hits、会议通道 88、OA 定向补检 140 去重后；harvest 7,201 行（约 17 分钟）→ screen 池内 207 条（S2/A38/B37/C29/D14/P15/?72）；posts 全量 89 期黑名单；来源矩阵零覆盖 6 组（≤6 门槛）。
- **阶段三/四**：37 条 9 方向（一5 二4 三3 四5 五5 六4 七3 八3 九5），期刊/会议论文 17 条 45.9%，arXiv 2.7%；`daily_reports/海洋AI简报_2026-11-24.html` + `posts/2026-11-24.html` + index/archive；commit `7c7e5c0`。
- **周报**：W48 触发（距 W46 15 天）；池内 449 条 / 综述样本 379，自动综述 + 深度综述两层齐全，19 条链接回查 `library.db` 异常 0。
- **五审**：0 超期（2~14 天）、0 死链、0 三路重复、0 源码污染、0 凭证硬编码；403 反爬 2 条经 `verify_paper.py` 核实；9 条 Zenodo 记录 DOI 全 live 非 Tombstone。
- **记忆**：新建 `.workbuddy/memory/2026-11-24.md`（全量标识符 + 来源打卡表 + 归类自检 + 弃用台账）；`MEMORY.md` 滚动 11-24 基准并补 2 条故障判据；本文件双路径追加。
- **新经验**：①git TLS 须同时 `-c http.version=HTTP/1.1 -c http.sslBackend=openssl` 才能连通；②CloudFront 地域封锁 403 属真实不可达，须换源或剔除；③同日日志 add/add 冲突第二次出现，处置口径不变；④周报草稿存在关键词泛匹配噪声，综述须显式披露口径。
- **遗留**：远端推送受阻（本地 ahead 2：`d2eea20` + `7c7e5c0`，github.com TLS 反复 EOF/502），需网络恢复后 push 并回读 HEAD；飞书三链路凭证仍缺；历史凭证泄露风险与跨期三项待拍板未变。
- **收尾补记（同日）**：上条「推送受阻」经复核为**单通道误判**，已闭环。只读 `commits/main` API 回读远端 `sha=699ce6a1ae8ac77788b679cbaf3cfe94e558f2c0`（message = 11-24 记忆 + W48 周报），与本地 `HEAD -> main, origin/main = 699ce6a` 一致，`d2eea20`/`7c7e5c0`/`699ce6a` 三提交均已在远端；`ls-remote` 仍报 OpenSSL EOF 仅说明回读通道间歇故障。Pages `index.html` 与 `posts/2026-11-24.html` 均 200 且含 37 条正文。判据：判定推送结果必须用只读 API 回读 sha 比对本地 HEAD，不得凭 `ls-remote`/push 的 EOF/502 下结论，避免重复补推。任务 #10/#11/#12 全部关闭。
- **漏检核查补记**：苏老师询问 Nature `10.1038/s41586-026-11126-x` 为何未出现 → 结论「**已收录**（`posts/2026-10-16.html:199`，题名《Nature：机器学习将次季节预报技巧整体推高》）+ **时间窗正当排除**（Crossref/OpenAlex 首发 2026-10-14，距 11-24 期 41 天，且 14–60 天豁免要求非重复）」，**非漏检**，无需补录；取证见 `.workbuddy/memory/2026-11-24.md` 第十二节。

## 2026-11-30（周一）· 手动执行（与自动化共用同一流程）

- **阶段零**：`sync_skills.py status` 两份一致；只读 API 回读远端 `6e31378` = 本地 HEAD，上期 `6e31378` 补推已闭环；`posts/` 全量 90 期作去重基线。
- **阶段一/二**：IEEE Crossref created 59 hits、会议通道 88、OA 定向补检 156；`harvest` 8,017 行（7m27s）→ `screen` 池内 213 条（S1/A40/B32/C30/D13/P11/?86）；`_probe_1130.py` 直连 PyPI JSON / GitHub releases / Zenodo API 核工具版本；来源矩阵零覆盖 4 组（≤6 门槛）。
- **阶段三/四**：35 条 9 方向（一5 二3 三3 四4 五5 六4 七3 八3 九5），期刊/会议论文 18 条 51.4%，arXiv 5.7%；`daily_reports/海洋AI简报_2026-11-30.html` + `posts/2026-11-30.html` + index/archive + `frontier.html`；发布提交 `3764e1f`。
- **周报**：11-30 为周一、距 W48 六天且非周日 → **不触发 W49**，`weekly/` 保持 W48。
- **五审**：`_review_1130.py` **全部通过**。0 超期（0~14 天）、0 死链、三路去重 0、0 首页 URL、0 源码污染、0 凭证硬编码；403 反爬 3 条经 `verify_paper.py` 核实，代理 502 一条经 WebFetch 回读 SEANOE 落地页确认 live；验证列表与 SECTIONS 集合 `MISSING/EXTRA` 双 0。
- **语义重复处置（三路机器去重抓不到）**：方向六青岛（11-04 已报，本期换齐鲁网链接复述）与方向八 CMEMS（同波 11 月发布已在 11-04/11-14/11-24 三报）已改写为只聚焦新增/未报子项并注明往期关系；方向七 Ángeles Alvariño 2024 卷与 11-24 的 2025 卷属不同年份独立数据集，已补注关系。
- **补检四类结论**：`aiig.2026.100284` 已收录（11-02）；`icesjms/fsag229`（首发 10-31，30 天）、`eds.2026.10063`（首发 11-05，25 天）属时间窗正当排除；MarineRLM 无可核实 DOI/首发日不纳入。本期定稿无需改动。
- **飞书**：三链路均实际执行并分别记录——`feishu_write_doc.py` `FEISHU_EXIT=1`（本机无凭证）、`run_daily_report.py` `BOT_EXIT=0`（token `code=10003` / webhook 与邮件未配置），均不阻断 Pages。
- **记忆**：新建 `.workbuddy/memory/2026-11-30.md`（全量 35 项标识符 + 打卡表 + 归类自检 + 五审 + 弃用台账 + 补检结论）；`MEMORY.md` 第七次压缩滚动至 11-30 / 11-24 / 11-14，11-11 高风险标识符原样迁入 `ARCHIVE.md` 第九节；本文件双路径追加。
- **新经验**：①链接验证列表须与 `SECTIONS` 做 `MISSING`/`EXTRA` 双 0 比对 ②首页 URL 判定禁用 `/` 计数，改用正则全匹配 ③同一波官方发布连续多期报道须改写聚焦未报子项 ④重跑 publish 前须回滚 index/archive 插入片段 ⑤卷期页 `Published` 日 / 第三方报道日 ≠ 首发日。
- **遗留**：**远端推送待补**——`github.com` 直连与代理均 HTTP=000、`api.github.com` 200，push 三次报 `Empty reply from server`；只读 API 回读远端 `6e31378`、本地 `3764e1f`（ahead 1），确认真实失败而非 11-24 那种单通道误判；TLS 组合参数与 `--noproxy` 均无效，本机无 SSH key/token。所有产出已本地提交保住，待恢复后 push 并回读 sha 比对；Pages 暂未更新，跨机器去重基准落后一期。飞书凭证仍缺；跨期三项待拍板（D 级加严 / 周报期号 / 自动化 ai 状态）未变。
- **收尾补记（同日）**：上条「推送待补」在网络恢复后闭环——`git -c http.version=HTTP/1.1 -c http.sslBackend=openssl push origin main` → `6e31378..3764e1f main -> main`（EXIT=0），只读 `commits/main` API 回读远端 `sha=3764e1ffde91` 与本地 HEAD 一致。与 11-24 期的「单通道误判」不同，本次 push 三次均报错且 API 回读远端落后 1 个提交，属**真实失败后重试成功**，两次结论均有 sha 证据、未重复补推。Pages 可更新到 11-30 期，跨机器去重基准不再落后。

## 2026-12-05（周六）· 工程化改造（非出刊期，手动执行）
- **来源**：苏老师三条指令——按建议修改 / 出刊节奏与 ≤14 天窗口**暂不改**（不是每天用电脑）/ 代码经验记忆提交 GitHub 且**每次执行完成提交更新**，便于其他电脑先查看仓库再执行。
- **冻结**：6 阶段、9 方向、内容质量规则、≤14 天窗口、期刊占比 ≥40%、周报触发、待拍板事项全部不变；自动化 `ai` 仍 `PAUSED`。
- **落地**：`legacy/` 冻结 103 个按期脚本；`tmp/` 归置临时产物；`data/sections/2026-11-30.json` 外置数据源；`tools/daily.py` 统一 CLI（幂等 publish + `finish` 提交更新）；`tools/quality.py` 五审/索引/看板；`tools/push_verify.py` API sha 回读；`tools/build_site.py` + CI 白名单 `keep_files:false`；`tools/notify.py` 缺凭证 `DISABLED`；`run_daily_report.py` 去掉旧机器硬编码路径；`RUNBOOK.md` / `README.md` / `SETUP_NEW_MACHINE.md` 更新；skill 两侧 `[一致]`。
- **取证**：gh-pages 曾公开 1588 个文件（含 88 个 `.workbuddy/memory/*.md`、309 `.py`、22 `.jsonl`、`node_modules` 353），旧 `exclude_assets` 黑名单无效 → 改白名单全量替换；supplement 子站 35 个 HTML 稀疏检出保留，导航链接幂等注入。
- **验证**：9 tests OK；五审「全部通过」；`render/publish` 重建 11-30 与已发布产物零 diff；白名单 125 文件 0 敏感；`notify.py` 三通道 DISABLED exit 0；`sync_skills.py status` 两个 `[一致]`。
- **记忆**：`.workbuddy/memory/2026-12-05.md`、`MEMORY.md`（数据流/执行流程/铁律 15）、本文件双路径追加。
- **提交**：走 `tools/daily.py finish --message`，sha 见当日日志补记。
- **补记（同日）**：提交 `f32f4ba`（133 文件 / +4696 −824）。推送首轮报 TLS EOF / 502，判真实失败并保住本地提交；第二轮 `247dc8b..f32f4ba main -> main` 成功、**首次 API 回读却短暂滞后**，循环回读后与本地 HEAD 一致，形成第三种推送形态（已写入 `RUNBOOK.md`）。CI 白名单生效：`gh-pages` **1588 → 152** 文件，`.workbuddy/memory/*` / `.py` / `.jsonl` 归零，`posts` 90 与 `supplement` 24 保留。远端终检 `push_verify.py --no-push` → 双端均 `f32f4ba040ed`。

## 2026-12-06（周日）· 上云部署准备（非出刊期）
- **触发**：苏老师确认云电脑已开通，随时可部署。
- **机制核准**：定时任务三来源（本地/云端/项目）；云端沙箱**不能访问本机文件、不支持企微推送**；项目来源用云端项目环境+连接器+资料、可推企微 → 日报走「项目」来源。
- **产出**：`CLOUD_PROMPT.md`（云端自足 prompt：零本地路径/GitHub 为状态源/凭证三段式降级）、`CLOUD_DEPLOY_GUIDE.md`（界面操作手册）、`ocean-daily-report_deploy.zip`（99.4KB 精选部署包，不入库）。
- **提交**：`18a579d` 推送成功，远端 HEAD 回读一致。
- **下一步**：苏老师按手册建项目→传 zip→配 GitHub/飞书连接器→建项目内定时任务→试跑 + 6 项待实测（云端 Python/git/持久化/连接器授权/外网/library.db 重建）。

## 2026-12-06（周日）· 改造云端任务（续）
- **动作**：经苏老师同意，把废弃云端任务 `cloud:11801839`（超星选课，10-12 once 已过期）改造为「海洋AI日报（云端）」。
- **配置**：`recurring` + `FREQ=DAILY;BYHOUR=9;BYMINUTE=0`，`status=PAUSED`（先试跑），`cwds=[]`；prompt=GitHub 为状态源（clone/pull→出报→push）+ 零本地路径 + 凭证三段式降级。
- **与本地 `ai` 的关系**：本地 `ai` 仍 PAUSED 保留，作回退；云端 `cloud:11801839` 为候选主通道。
- **待试跑验证（关键未知）**：云端沙箱 git clone/push、外网（OpenAlex/Crossref/GitHub API/飞书）、凭证（无本地 `_openalex_key.txt`/`_feishu_credentials.env`，OpenAlex 回退 page=、飞书 DISABLED、GitHub push 凭证未知）、skill 加载。
- **下一步**：苏老师在卡片点「立即运行」试跑一期，据结果判断过关（双轨过渡）/ 不过关（回退项目来源）。

## 2026-12-06 · 决策：飞书发布全局暂停（同摘要追加）
- 苏老师指令「飞书发布暂停」并确认「P0 与 P1 一起改」。日报仍发布 GitHub Pages；飞书云文档 / 机器人 / 邮件全部暂停。
- 持久开关：`tools/notify.py` 默认 `auto → off`，恢复须显式 `=on` + 凭证 + 指令；SKILL.md / CLOUD_PROMPT / RUNBOOK / SETUP / MEMORY / 当日日志 / 本文件双路径同步。
- 暂停属正常状态（`DISABLED`），不得记为失败；`feishu_write_doc.py` 仅作 build 数据载体。
- 同批修 P0（全仓凭证扫描 + CI 门禁、push_verify 三态判定、MEMORY 铁律 2/6）与 P1（云端 prompt 去内联、GITHUB_TOKEN 适配、python3 兼容）。**飞书 App Secret 轮换仍需苏老师在开放平台后台操作**（历史明文泄露无法靠删文件撤销）。

## 2026-12-06 · 收口：飞书暂停整改已验证并提交（同摘要再追加）
- 飞书暂停落为持久开关：`notify.py` 仅 `on` 可委派，`off` / `auto` / 未设置一律 `DISABLED`；SKILL / references / CLOUD_* / RUNBOOK / SETUP / README / MEMORY 全部对齐，`sync_skills.py status` 双副本一致。
- 全仓凭证门禁 `tools/credential_gate.py`：移除 `.workbuddy` 跳过项、已泄露 Secret 改 SHA-256 指纹比对（脚本自身不再含明文）；当前工作树命中 0，已接 CI + 单测。**飞书 App Secret 轮换仍需苏老师在开放平台后台操作**。
- `push_verify.py` 五态 `synced/ahead/behind/diverged/unknown`（原记「三态」为笔误）；本机 `066ab60` 判 `synced`。
- 验证：py_compile 12 文件 OK / credential gate OK / unittest **13 项 OK** / notify 三模式 DISABLED / render+publish 幂等（35 条、期刊 51.4%）/ quality review 全部通过 / build_site VERIFY OK。
- 第八次记忆压缩：MEMORY 16,359 → 12,643 B，压缩前全文逐字迁入 ARCHIVE 第十节，信息零丢失。
- P2（根级 HTML 通配 / CI concurrency / 云端日更节奏冲突）本轮未改，待拍板；出刊节奏与 ≤14 天窗口不变。
- **推送阻断（12-06 收尾）**：提交 `7ee8cce` 已落地本地，但 `git push` 报 CONNECT 502（代理对 github.com 的 CONNECT 通道阻断）；默认 / TLS 组合 / 直连 / HTTP2 四路均失败，`api.github.com` 只读取证远端仍 `066ab60`、本地 ahead 1，无 token / SSH key 替代通道。保住本地提交，待网络恢复重跑 `push_verify.py` 补推；**其他电脑执行前必须先 git pull**。

## 2026-12-06 · 补推闭环（同摘要再追加）
- 苏老师「网络已经联通」后重跑 `push_verify.py`：`066ab60..719422a` 一次成功，回读 `synced`；`git ls-remote` = 本地 HEAD `719422a`。
- CI #232 Success / 18 s（含 `Credential gate` 步骤）；Pages index/archive/posts 200，`.workbuddy/memory/MEMORY.md` / `tools/daily.py` / `data/pool/*.jsonl` / `automation_query_result.txt` 全 404，白名单生效。gh-pages 仍 `55383e2`（`_site` 内容未变、无新提交，属预期）。
- 新经验：未认证 `api.github.com` 有速率上限，返回 403 不等于「远端不可达」；`ls-remote` 可用时以其为主通道，配合 Pages 直连 + Actions 网页交叉取证。
- 12-06 整改全部上远端；遗留：飞书 App Secret 轮换（苏老师后台）、P2 三项待拍板；出刊节奏与 ≤14 天窗口不变。（P2 已执行，见下节）

## 2026-12-06 · P2 三项落地（同摘要再追加）
- 苏老师「P2 三项你帮我定，先出个方案」→ 方案获批「按 A 和 B 顺序执行」。
- **A（4dd1dc4，CI #234 Success）**：P2-1 根级 HTML 改显式 `ROOT_HTML_ALLOW`（5 页）+ 1 MB 护栏，`_site` 根级 9 文件 / 285 KB（原 21 页 / 6.63 MB）；16 个抓取页 Pages 转 404，仓库文件保留可回退。P2-2 CI 加 `concurrency: group=deploy-gh-pages, cancel-in-progress:false`。17 项单测 OK。
- **配套修复（f9a6541，CI #235 Success）**：`push exit=0` 但回读旧 sha 属 API 缓存滞后，非推送失败；`push_verify.py` 新增 `confirm_sync()` 带延迟独立复核，18 项单测 OK。
- **B（本提交）**：P2-3 云端 `cloud:11801839` 改 `FREQ=WEEKLY;BYDAY=MO;BYHOUR=9;BYMINUTE=0` **周一只读巡检**、保持 **PAUSED**，prompt 换巡检版（不出日报/不写记忆/不 commit push）；`CLOUD_PROMPT.md` 拆为「巡检主 prompt + 日报备用（不得粘贴）」，两份云文档 v1.2 同步。**出报仍手动触发，节奏与 ≤14 天窗口不变**。
- 待拍板：周巡检是否设 ACTIVE（建议先试跑）；P2-1 第二步是否把 16 个抓取页迁入 `legacy/root-pages/`。仍需苏老师后台轮换飞书 App Secret。（已处理，见下节）

## 2026-12-06 · P2 收尾三问（同摘要再追加）
- **周巡检 ACTIVE**：结论**暂不设**，任务状态未改。理由：巡检 prompt 未在云端实测、6 项未知仍待实测，且不出报不写状态，ACTIVE 收益低；PAUSED 下点「立即运行」即可完成同等实测。启用只需 `status=ACTIVE` 一步。
- **P2-1 第二步**：16 个抓取页（6.37 MB）已 `git mv` 到 `legacy/root-pages/`，全部 R（rename、内容零改动、可回退）；前置核查全仓 0 处引用；`legacy/README.md` 补归档说明。根目录 HTML 只剩 5 页。验证：18 单测 OK / 门禁 OK / build_site root=9 且 `_site` 未混入 / 五审通过。
- **飞书 App Secret 轮换 SOP**（须苏老师后台操作）：open.feishu.cn → 开发者后台 → 应用 →「凭证与基础信息」→「重置 App Secret」→ 新值只显示一次立即存密码管理器；旧值即时失效，正是本次目的；查审计日志、排查其他机器残留旧值；若永不恢复发布可直接停用应用更彻底。恢复发布前置＝显式指令 + `OCEAN_CHANNELS=on` + 新凭证 + 已完成轮换。轮换不消除 git 历史中的明文记录。

## 2026-12-06 · P2 收尾提交与推送阻断（同摘要再追加）
- 提交前全量验证：18 单测 OK / 凭证门禁 OK / 五审通过（35 条、期刊 51.4%、三路去重 0）/ build_site root=9 且 VERIFY OK / skill 双副本一致 / `tmp/move_root_pages.py` 被 `tmp/` 忽略未入库。
- `daily.py finish` 生成**本地提交 `2743f74`**（21 文件，16 个 100% rename + legacy/README + 记忆/摘要）。
- **推送阻断**：`push_verify.py` 三次推送 + 三次延迟复核均 `ahead`，远端仍 `7a8eb8a`；github.com 代理 CONNECT 502 / 直连 443 超时 / HTTP2 与 HTTP1.1 均 502，而 api.github.com 与 Pages 均 200 ⇒ 与 11-30 同型真实失败，非回读滞后。
- 处置：保住本地提交、不重复补推、不改写历史；恢复后 `py -3 tools/push_verify.py --date 2026-12-06` 一次补推即可。**其他机器执行前先 git pull**。
- 三问结论不变：周巡检暂不 ACTIVE、16 页归档完成、Secret 轮换须苏老师后台操作。

## 2026-12-06 · 补推闭环与 CI/Pages 复核（同摘要再追加）
- 网络恢复后一次补推 `7a8eb8a..23e35ed`，回读 `synced`，`ls-remote` + API `commits/main` 独立确认同 sha。
- **CI #237 Success**（16 s）：deploy job 8 步骤全 success，含 Credential gate / Build whitelisted _site / Deploy _site to gh-pages (full replace)；concurrency 串行生效。
- **远端**：根目录 HTML 5 个（全白名单）、`legacy/root-pages/` 16 文件，rename 已上远端。
- **Pages**：保留页/索引 8/8 = 200；**16 个归档页全 404**（中文文件名需 `urllib.parse.quote` 编码后再测）。
- `gh-pages` HEAD 仍 `1286d6e`：本次只动根目录归档文件与记忆，`_site` 内容零变化、无新部署提交，属预期。
- P2-1 第二步彻底闭环；周巡检仍 PAUSED、节奏与 ≤14 天窗口不变；Secret 轮换仍待苏老师后台操作。


## 2026-12-06 日报运行（Muse 按需运行首期）
- 触发：苏老师「运行海洋 AI 日报」；期号 2026-12-06，共 37 条（5/4/4/4/4/4/4/4/4），期刊/会议 45.9%，D 级 0；周报 2026-W49 已生成并写入深度综述。
- 五审全部通过；回归测试 23 项全绿；飞书通道 DISABLED（全局暂停，正常）。
- 阶段一：IEEE Crossref 通道命中 50 条，顶会候选 12 条（NeurIPS 2026 开幕周）。
- OpenAlex 无 key 共享预算耗尽（429），以 Crossref + arXiv 官方 API 补充采集补齐 L0 池（550 条→L1 85 条）。
- 推送 SHA 与站点复核见 `.workbuddy/memory/2026-12-06.md` 运行日志末尾追加行。


## 2026-12-10 日报运行（Muse 按需运行）
- 触发：苏老师指令出 2026-12-10 期（窗口 11-26~12-10）；共 37 条（5/4/4/4/4/4/4/4/4），期刊/会议 30 条 81.1%，arXiv 2 条 5.4%，D 级 1 条（JMSE，标题已标注原因）；周四、距上期 4 天，不生成 weekly。
- 阶段一：IEEE Crossref created 通道命中 48 条，最终收录 IEEE 9 条；会议论文 0 条（NeurIPS 2026 新海洋论文无 14 天内可核验首发者）。
- 阶段二：OpenAlex 无 key 共享预算耗尽全程 429，harvest 0 行；改用 Crossref（366+107 候选）+ 单 DOI 核验补救；Elsevier 刊须用 created 而非 published 定首发日。
- 五审初审查出两条真重复（SST-STCM 与放射性碳数据集均为 11-30 期已收）与 CMEMS 常驻 URL 复用，分别替换为 BRU-ConvLSTM、JGR 西北地中海浮游植物群落变化、EDITO 技术更新后五审全部通过；回归测试 23 项全绿；飞书通道 DISABLED（全局暂停，正常）。
- 推送 SHA 与站点复核见 `.workbuddy/memory/2026-12-10.md` 运行日志末尾追加行。

## 2026-12-30 日报运行（Muse 按需运行）
- 期号 2026-12-30，共 34 条（5/4/4/4/4/3/4/3/3），期刊/会议 24 条 70.6%，arXiv 1 条，D 级 0；周报 2026-W53（W52 无运行未生成、不补造）含深度综述。
- 五审全部通过（首轮抓出 2 条 Springer 积压重复已替换）；回归 27 全绿；飞书 DISABLED。推送 SHA 与站点复核见 .workbuddy/memory/2026-12-30.md。
