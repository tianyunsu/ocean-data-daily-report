# 海洋AI日报 · 历史归档

> **定位**：`MEMORY.md` 是每次执行都会注入的上下文，只保留「每日必需 + 决策判据」。本文件承接三类溢出内容：**已滚出 3 期窗口的去重标识符**、**已结案事故的取证叙述**、**勿再收完整名单**。
> **检索方式**：`grep -n "关键词" .workbuddy/memory/ARCHIVE.md`；条目正文仍以 `posts/` 全量存档与 `.workbuddy/memory/YYYY-MM-DD.md` 日日志为准。
> **建立时间**：2026-11-04（MEMORY.md 达 21.9 KB 接近注入截断阈值，做首次压缩归档）

---

## 一、往期去重标识符（已滚出 3 期窗口）

> MAP 规则：MEMORY.md 保留最近 3 期（当期 + 前两期）的「易被再次检索命中」标识符；第 4 期起迁入本节。

### 2026-12-06（37 条，期刊/会议 17 条 45.9%）· 2026-12-13 滚出 3 期窗口
NeurIPS 2026 虚拟页 poster/150573（OceanCBM）、153700、151882、156014、156053；arXiv:2612.05073、2611.33118；DOI 尾段 essd-18-9335、essd-18-9079、os-22-3959、s41597-026-08650、2026wr043609、s11802-026-6600、ck0bmk46、gdj3.70120、aies-d-26-0020、s43017-026-00849、s43017-026-00855、17538947.2026.2773194；DC-Ocean（poster/152997）与 Njord 论文（arXiv:2605.15470）、FASST（arXiv:2610.36297）、文鳐大模型、CIGAR 均往期已发勿再收（Njord 本期仅收代码更新提交）

### 2026-11-09（36 条，期刊 21 条 58.3%）· 全量标识符
`arXiv.2610.36297` FASST U-Net 海冰代理跑通 140 年 POP2、`s41612-026-01585-4` GAP 生成式同化/预报/气候统一框架、`10.1109/TIP.2026.3748963` 九结构地标定向船舶检测、`10.1109/JSTARS.2026.3751362` RPCA 多时相 S2 + Geo-MSENet 近岸测深、qstheory.com/20261104/e414f4d8 发改委「人工智能+」海洋经济发布会（13 万亿）、OCEAN-X `ecomagazine.com/news/research/ocean-x-project-launches-digital-twin-of-the-ocean-for-macaronesia/` 马卡罗尼西亚数字孪生、FIO-AOW `scs.mnr.gov.cn/202611/10d58a41` 第三代台风模式落地南海局超算、`0131-6184-2026-5-60-69` 认知数字海洋 CDO 第二部分、`wcd-7-2155-2026` CMIP6 检验秋季北大西洋 SST→冬季 NAO、`zenodo.19745884` Abyssal Claims v1.8（50 海域+13 陆域图层）、`im-2026-02-02-003` 多瑙河三角洲 GNSS+测深+ADCP 顶测深剖面（11-09 五审替换 WOA II 重复条目）、`ecolind.2026.115751` 海滩垃圾足迹七子指标、`10.1109/LGRS.2026.3750909` 独立测深揭穿卫星测深精度高估、`10.1109/JSTARS.2026.3750208` 卫星重力去混叠海洋底压敏感性、`10095020.2026.2753898` 多 GNSS-R 海面风速异质信号→一致风场、`10.1109/JSTARS.2026.3747308` 高光谱+LiDAR 滨海湿地 DGMF-Net、`joc.70653` 44 年 ERA5 孟加拉湾波候、`10.1109/TGRS.2026.3751156` GSDEM 陆→海迁移全球 DEM 1 角秒超分、`gji/ggag480` SWOT+DTU21 迭代频域组合海洋重力场、`20964471.2026.2753277` 海洋涡街多源大数据综述、`MWR-D-26-0024.1` 连续台风累积海洋响应双核冷却、`10.1109/TGRS.2026.3749724` HY-3A 2048 像元短波红外 InGaAs 焦平面、PODA 奖 `sohu.com/a/1098116473_121107000` 国家海洋信息中心获 PICES 开放数据卓越贡献奖、`fmars.2026.1941879` OPMM2 海洋实践成熟度模型、ISO/TC211 `committee.iso.org/.../2026-11-02-standards-in-action` S-100、`csp2.70437` 保护智能 BI 仪表盘驱动大堡礁长棘海星防控、第 43 次南极考察队 `news.ifeng.com/c/8xr98khtthe` 11-07 三亚起航、`dsr.2026.104771` MARLEY 776m 无废冷水珊瑚观测站、`10.1109/LRA.2026.3747601` 刚柔耦合水下机械臂、`marine-ireland.ie/node/2150` Copernicus 海洋状态报告第 10 版（OSR10）、NCEI GTSPP `0319413` 实时温盐剖面归档、`epaper.xkb.com.cn/view/1270198` 全国首批 14 个海洋减灾典型案例、马里亚纳海底图 `oceanvines.org/news/2026-11-04-mariana-seafloor-mapping` 28.97 万 km²、pystac 1.16.0 / rio-tiler 9.4.13 / pyvista 0.49.2。
> 事故留痕：本期首版误收 WOA II 地理—主题可视化 `10.1177/14738716261492254`（11-02 期已发），五审 URL 集合差抓出后剔除，替换为 `im-2026-02-02-003` 并完整重跑 build_daily → gen_html → publish → 飞书 → W46 综述注入。

### 2026-11-06（36 条，期刊 15 条 41.7%）· 全量标识符
Nereus：8.8 万张水下影像 + 268 万组（10.48550/arXiv.2610.41705 10-30）、把卫星叶绿素「注入」自编码器条件通路：海洋生物地球化（10.48550/arXiv.2610.39777 10-29）、分块虚拟时间反转：每 39 ms 更新一次参考，让浅（10.1109/JOE.2026.3733262 10-30）、高阶滑模观测器用于水声辅助惯导：航向估计优于 EKF（10.1109/JOE.2026.3724447 10-29）、RANS-GPINN + KAN：把残差梯度增强与 （10.1080/1064119x.2026.2755863 11-04）、EOSC Node「欧洲数字孪生海洋」投产复盘：联邦（10.5281/zenodo.23777351 10-29）、把常年空转的 FPSO 姿态数据变成实时疲劳记录：钢（10.2118/235285-ms 11-02）、欧盟—加拿大签署 DestinE 行政安排：把 AI（https://dig.watch/updates/eu-canada-ai-climate-modelling 10-30）、GNN-VIEW：给图基地球系统模型做「训练前调试图（10.48550/arXiv.2610.35693 10-26）、《海山图志》发布典型海山数字生境：三维建模 + 专题（https://m.10jqka.com.cn/20261106/c681530584.shtml 11-05）、地震海洋学「看见」水柱里的浅层强反射层：日本海富山湾（10.1186/s40623-026-02566-w 11-04）、用对象级样本增强把稀有底质「画准」：多波束底质制图中（10.3389/fmars.2026.1974481 10-27）、CMEMS 海色 L3/L4 近实时产品缺测 6 天（https://marine.copernicus.eu/user-corner/user-notification-service/oc-1116-oceancolouratlglobgcl3l4nrt-missing-data-2026-10-30 11-05）、HY-4A 海洋盐度星 MICAP 首批 L2 结果（10.1080/15481603.2026.2751876 10-29）、AQUAVERSE-AC：用混合密度网络做内陆与近岸（10.3389/frsen.2026.1839175 11-04）、业务海洋预报也要「验分」：INCOIS 用 Alla（10.1080/1755876x.2026.2742732 10-23）、CWAVE_S1TC：把台风风场上下文写成三个代理量（10.1175/jtech-d-26-0075.1 11-02）、PhysFTM：把 Tucker 模态因子放进 RK（10.48550/arXiv.2611.03717 10-31）、双波束斜视 SAR 海浪观测：先回答「方向互补能否抵（10.1109/TGRS.2026.3748509 10-30）、CG-MSP-PINN：用物理色散关系约束波数空间，（10.1109/TGRS.2026.3746583 10-26）、SWOT 首次系统记录冰山崩解激发的重力波场：A-7（10.1029/2026gl122406 11-03）、不靠主动震源也能定洋壳 Moho：OBS 水听器远震（10.1029/2026gl123962 11-04）、GOOS《2026 全球海洋观测系统状况报告》：67（https://wmo.int/media/news/global-ocean-observing-system-status-report-2026 11-05）、「星海-BBNJ」公海生态环境数据专题产品开放共享：（https://finance.sina.com.cn/wm/2026-11-05/doc-inixsrrw9476130.shtml 11-05）、海洋生态环境术语中译外检索平台上线：1000 余条中（https://www.sohu.com/a/1097925586_404517 11-05）、GLM-OOTKG：用大模型把观测仪器与其产生的异构（10.3389/fmars.2026.1969172 10-27）、中国 GO-SHIP（GAS11）西北太平洋公海共享（https://ibs.ouc.edu.cn/terc/2026/1104/c32359a541317/page.htm 11-04）、长江口秋季共享航次启动：11 月 4—14 日 8 （https://www.msa.gov.cn/html/cnmsa/hxaq/article/2026/8ccdbf44e2ae430885fa47ede5772519.html 11-04）、PANGAEA 上线 METEOR M218 走航温（10.1594/PANGAEA.998107 11-02）、南大洋连续浮游生物记录仪 10 年数据：硅藻与甲藻丰（10.1071/mf26059 11-05）、中科院海洋科学大数据中心公告：11 月 16 日起存（https://msdc.qdio.ac.cn/?s=%2Flists%2F47.html 11-04）、青岛把 26 艘科考船做成「科创底座」：琅琊浮标潜标（https://kjj.huzhou.gov.cn/col/col1229209487/art/2026/art_0e0264ffd673494181572eb9f84dcc73.html 11-05）、山东发改委提出海洋数智化「四梁八柱」：明确建设海洋大（http://fgw.shandong.gov.cn/art/2026/11/3/art_104926_10526945.html 11-03）、AI 海洋预报模型多维度评测标准及配套工具包在厦门发（https://www.xmnn.cn/xxpd/xxlb/202611/t20261105_459968.html 11-05）、earthkit-data 1.3.1：修复非结构网（https://github.com/ecmwf/earthkit-data/releases/tag/1.3.1 10-28）、gridded v0.8.2：Depth 对象补齐文（https://github.com/NOAA-ORR-ERD/gridded/releases/tag/v0.8.2 10-26）

### 2026-11-05（32 条，期刊 14 条 43.8%）· 全量标识符
`10.1109/TGRS.2026.3749162` VesselBench-800K、`10.1109/TIP.2026.3747251` SonarT165、`10.1109/TIP.2026.3744688` GLHR 船 Re-ID、`10.48550/arXiv.2611.02460` NeuralPOM、`10.1145/3799682.3840988` EarthOracle、`10.1145/3799682.3840989` AquaNord-SE、nmdis 86013 海洋信息技术创新中心年会（CGOF 1.0/孪生平台）、solar.in-en.com solar-2465221 田湾光伏孪生、`10.1016/j.oceaneng.2026.128821` ANN 沿海淹没、hal-05801805 淹没集合可视化、geoviews v1.16.0、oceanography-plotting-style、`10.1109/TGRS.2026.3749622` QuaSAR、argo.org.cn id=1131 ADMT-27 CPcor、`10.5194/os-22-3537-2026` 巴伦支海冰、`10.1109/TGRS.2026.3745627` SWOT 15弧秒、`10.1109/JOE.2026.3724238` CAT 3D、`10.48550/arXiv.2611.01680` 声场张量重建、`10.1029/2026GL124606` SWOT 4DVAR、`10.1109/JSTARS.2026.3748264` Chl-a 预报、geodata newsguid=277466173224030980 五项团体标准、`10.1007/s11192-026-05857-x` SDG 文献库、chinanews 10726189 实验3号、`10.1038/s41598-026-72665-x` 金枪鱼浮标、`10.1109/LRA.2026.3747613` AUV 洋流抑制、`10.1109/JOE.2026.3726174` PPAP、hizh.cn AP6aea0b61e4b02381c6bfa154 港珠澳琴算力联盟、pingtan t20261105_109871 岛屿国家论坛、163 LAUEB5O10511KMS0 珊瑚礁白化预警、zenodo 23861916 ctdcast v0.4.1、copernicus-marine-toolbox v2.5.1、erddapy v3.3.2

### 2026-11-04（42 条，含补录 2 条）· 提前归档（MEMORY 只留高风险子集）

e.huawei 司渊海洋大模型、qdio.cas.cn 8299912 苏禄海内孤立波 TGRS、arxiv 2610.29313 YingLan、10.1145/3840750.3841451 GreenToken ACM MM、10.1109/LRA.2026.3746126 ISOPoT、sznews 32199065 深圳防灾孪生、weibo 5359283964608565 北部湾孪生一等奖、SEC 1846715 Eco Wave 孪生、zenodo.23674230 EDITO EOSC、mapgis id=1913 海洋版、qq 20261028A04ZEQ00 耕海1号一张图、mp.weixin 漂视 CIMPro、10.5194/sd-35-229-2026 GEODESC、10.1111/1752-1688.70158 OSTDS GIS、ckjorc detail/3435 GOCI-II、cran argoFloats、arxiv 2610.37731 摊销后验、10.1175/jtech-d-26-0004.1 X 波段波向、10.5194/essd-2026-807 Morlenn、10.5194/essd-18-7963-2026 MLAWind、qdhy.cbpt.cnki 葵花8号超分、arxiv 2610.36410 LILY、10.1038/s41598-026-76456-2 机载测深激光雷达、seabed2030 波罗的海 BSHC、cioos.ca IODE ADU、watertools 538 Okeanos-OBIS/GBIF、10.1175/bams-d-25-0157.1 NNJA、sciencenet 574029 CliMetS/MOCSI、10.1029/2026GL124056 北极碳质气溶胶、10.1038/s41598-026-78685-x 南极 UAV 海鸟、ysfri 59428 蓝海101、cnfin 4488855 青岛海洋大数据应用中心、watertools 544 Sentinel-6B、copernicus product-roadmap 11月更新、10.5194/essd-18-7839-2026 IBRA 伊势湾、10.1002/lom3.70102 Ricker 小波、pypi oceanarray、zenodo.23749880 thermochain、ebiotrade 20261023104103527 CN-Waves、10.3390/computers15110763 WindAnalysis（MDPI/D）、10.1109/TGRS.2026.3708338 KunPeng 全球海洋环境预报模型（补录）、10.1109/TGRS.2026.3660295 GBM 海洋锋检测（补录）

### 2026-11-02（32 条）

oceaneng.2026.129035 GSE ResNeXt 水下声学、s41612-026-01572-9 天星-S2S 扩散集合、jfb.70717 耳石层级 DL、ecolind.2026.115773 山东半岛富营养化、fbuil.2026.1969739 Unity 3D 海平面孪生、2755-2721/2026.38220 船舶电力孪生、buildings16204154 侨乡 HBIM（MDPI/D）、14738716261492254 海洋评估可视化、mafis.4012027010106 QGIS+CMEMS、app162110608 地层正演（MDPI/D）、s41598-026-76333-y 缺测填补、jaic.v10i5.13951 孤立森林质控、arxiv 2610.33609 卫星水深无泄漏、s43247-026-04175-7 格陵兰斜坡、2026jc024403 近海极端海平面、s13131-026-2694-2 RF-SFDL 声速、s10236-026-01869-6 高斯过程潮汐、aiig.2026.100284 生成模型水深、ecss.2026.110293 CNN-ISO 海平面、s10661-026-16088-1 立陶宛分类单元、6ad293ec 军事开放科学海岸遗产、1749-4877.70217 海兽性状库、ce.cn t20261027_3272858 蛟龙 7000 米海试、2026gl125540 南大洋合成浮标、essd-18-7743-2026 渤黄东海粒度、2026gl123670 航空声-震耦合、news.cn 妈祖 2.0、v.china.com.cn 临海海底数据中心、seanews 海博会、rineng.2026.113720 COAST、gji ggag450 OWL、echopype v0.12.0

### 2026-10-25（23 条）

3795866.3844488 MobiCom RollingPol 偏振水下感知、978-3-032-42348-1_22 CCIS 物种分类、autcon.2026.107321 声呐点云去噪、oceaneng.2026.128908 台风相位解析波浪、s12145-026-02283-8 MNDWI 海岸带 CNN-LSTM、fmars.2026.1966759 DTO 惠益分享、s13131-026-2690-6 CORA v2.0 内潮、jmse14211983 轴系 MLP（MDPI/D）、ocemod.2026.102841 3DSeaVizKit、3800965.3834276 CHI PLAY Tidy Tide、2026EA005018 浮标驻留时间、arxiv 2610.29306 波浪谱反演、s44163-026-02461-z 海缆威胁融合、gmd-19-8915-2026 DIRECT 1.0 SST 扩散重建、essd-18-7627-2026 末次间冰期海平面代理、emodnet BioTiles 培训、mbari.org/expedition/multisensory-milos、watertools info/502 深蓝瞭望第6期、rob.70372 多AUV搜救规划、eco-business 海底数据中心生态之辩、dy.163 L91NHHO805527PMU 韩华 60MW、pypi echoregions 0.2.4、pypi coastsat-package 0.5.1

### 更早期次

`2026-10-21` 及更早的期次标识符未在本文件留存——按既定规则，去重时对更早期次直接 `grep -rl "关键词" posts/` 全量检索即可，无需依赖记忆清单。

---

## 二、勿再收 · 完整名单

> **语义区分（重要）**：本名单混有两类条目，含义不同——
> - **质量/时效原因弃用**（无标注者默认此类）
> - **已收录不重发**（显式标注「xx 期已发」）
> 新加入时必须显式标注属于哪一类，否则后人会误读成「质量不合格」。

### 工具 / 平台 / 项目（历史上多次被重复检索命中）

OceanParcels v3.1.4 / v4.0（09-15 已发，v4.0.2 补丁不单列）、Fugro OCEANITY / EDITO、WavyOcean 3.0、HorizonNet(2018)、Fengyun-3/AOSL、MBARI MOLA、ICE-3D、ditto_summit2026、EX2606/EX2607 预告页、南海海洋大数据智能管理平台 / 南海孪境、OceanStream Globe / MyOcean Pro v17 / CASPROD / GLODAPv3 / EMSO EVOLVE / OceanEye、Voyis 船体检测、Robosys VOYAGER、argopy v1.5.0 之外的 pyoceans 例行更新

### 论文（arXiv / 期刊）

s43247-026-03899-w 北极原住民、OSR 旧期预告、NA182、2609.37964、2610.03888 REACT、2610.03743 北极 SIC、2610.03739 SWOT 去噪、2610.17939 Sea-Net、2610.04449、WireClear-GS 2610.19753、OceanXL 2609.29985、OS 2903 北大西洋海平面、GMD MONKI 19-9677（行星大气，非海洋）、JSTARS 3736460 GNSS-IR、rs18193402 VIIRS 透明度、essd-18-7345-2026 UVP5 数据库、2610.09668 剖面浮标统计、SWOT Sci Rep 2026-10-17（实为内陆水库）、NIPS'25 NAUTILUS（2025 论文集）、NOAA GOMO 8 个 AI 试点（2026-10-01，超窗）

### 已收录不重发（显式标注）

- `10.5194/essd-18-4617-2026` 西太温盐场 — **09-04 已收录，非质量原因**，链接用 Copernicus 直链 `essd.copernicus.org/articles/18/4617/2026/`
- `10.3389/fmars.2026.1909271` EMODnet–OBPS 可追溯性 — **10-16 已发**
- `10.5194/os-22-3403-2026` GLODAPv3 内部一致性反演 — **数据产品已 3 期覆盖**（07-21 / 07-24 / 07-28），不重发
- `10.1109/LRA.2026.3746126` 系列之外的 RA-L 2026 Underwater Photogrammetric Mapping / TurbidPose / AUV Docking — 11-02 检索时四源均无摘要，按「无摘要不收」弃用

### 待复核（不属弃用）

- NeurIPS 2026 OC-UIE 全向可控 UIE — 10-25 检索时无 arXiv / OpenAlex 收录、日期不可核验，暂不收待复核

### 航次 / 新闻类

中国大洋 100 航次第二航段、中国第 16 次北冰洋考察、NCEI WOA 密度/电导/MLD（2021 旧闻）

---

## 三、已结案事故档案

> 这些事故的**根因与修复已完成**，MEMORY.md 只保留由此产生的铁律；此处留完整叙述供复盘。

### 3.1 飞书凭证硬编码（2026-10-18 结案）

飞书 APP_ID / SECRET 曾明文散落在 14 个脚本 + 指南文档中。已统一到 `_feishu_auth.get_app_credentials()`（读取序：环境变量 > `_feishu_credentials.env`，后者 gitignore）；全库 grep 残留 0；App Secret 已于 10-18 轮换，旧值彻底作废。五审已新增检查项「改动文件是否新增硬编码凭证」。

### 3.2 飞书文档堆积与空壳（2026-10-18 结案）

曾堆积 137 个日报文档，其中 89 个是同一天重复建的；且 `04-15 ~ 10-16` 期间的文档全是空壳（块数 = 1）。根因是每次运行都新建文档，且写入失败未回读校验。修复：`create_document_and_write()` 按标题 `海洋AI技术日报 YYYY-MM-DD` 命中即清空重写，未命中才新建；写完必须回读块数。详见 SKILL 陷阱 33。

### 3.3 HTTP 200 ≠ 业务成功

飞书曾出现「HTTP 全 200 但 27 条链接全丢」的情况。由此确立铁律：第三方 API 必须①校验响应体 `code` ②回读落库结果，两者都通过才算成功。

### 3.4 顶会论文日期不可核验（NeurIPS 2026 OC-UIE）

无 arXiv v1、OpenAlex 未收录、虚拟页无公开日期 → 无法按「首次公开可访问日期」取证。处置：不收录并在日志留痕，**不得套用会议召开日**。这条已并入 MEMORY 的「宁缺不凑数 / 无摘要不收 / 日期不可核验」三条判据。

### 3.5 分页与外部词表静默截断

`page=` 回退有 `max_pages×200` 上限，曾把 2,388 条截成 800 条；OpenAlex 类型值写错（`proceedings-article`）则恒返 0 且不报错。由此确立：凡依赖外部词表或分页的过滤器须定期做**阳性对照**（用一条已知命中的记录反查），并核对 `meta.count` 与池内条数。

### 3.6 会议通道长期归零（10-18 修复）

顶会通道曾长期返回 0，根因是 OpenAlex 类型值用错。修复后 11-04 期首次恢复覆盖（ACM MM 2026 GreenToken + MobiCom WIP）。

### 3.7 11-09 跨期重复事故与复算闭环（2026-11-11 自 MEMORY 迁入）

- **五审必须独立复算去重**：阶段二口头「已去重」不可信。11-09 首轮三路复算抓出 `10.1177/14738716261492254`（WOA II 地理—主题可视化）与 11-02 期重复——该成果往期用「不只看作者单位…」中文标题、本期改写为「给《世界海洋评估 II》…」，**中文片段比对漏判、URL 集合差才抓出**。剔除后改收 `10.29227/im-2026-02-02-003`，完整重跑 build_daily → gen_html → publish → 飞书 → W46 周报注入；复算 0 重复。凡「新闻稿/中文标题 ↔ DOI」并存的成果，两个标识符都要查。
- **回滚式重发标准动作**：改数据源后 `git checkout <本期首次发布 commit>^ -- index.html archive.html` 再重跑 publish，避免卡片重复插入。
- **W46 深度综述链接核验**：25 条链接全部用 `data/library.db` 的 `works.url` 回查、链接文字取库内原始标题，异常 0；池内噪声（高频词 `disease`/`china`、方向七/九 Top5 混入医学/农学）须人工复核，自动聚类不可直接当结论。
- **飞书回读新增校验项**：文档 `code=0` / 173 块 / **36 个链接** / 新条目已写入 / 旧重复条目已移除；仅看 200 不等价于内容正确。

### 3.8 11-05 期高风险标识符（滚出 3 期窗口，2026-11-11 迁入）

VesselBench-800K `3749162`、SonarT165 `3747251`、GLHR `3744688`、NeuralPOM `2611.02460`、EarthOracle `10.1145/3799682.3840988`、ADMT-27 CPcor、ctdcast 0.4.1、copernicusmarine 2.5.1、erddapy 3.3.2、geoviews 1.16.0、港珠澳琴算力联盟、珊瑚礁白化预警、五项团体标准、实验3号。（全量 32 项见本文件第一节「2026-11-05」）

---

## 四、漏检核查取证明细（2026-11-04）

> MEMORY.md 保留结论表与根因三条；此处保留当时的实测数字，便于日后复核修复方案是否仍成立。

### 4.1 Crossref created-date 通道实测（窗口 2026-10-21 ~ 2026-11-04）

> 已验证 ISSN：TGRS `0196-2892`、JOE `0364-9059`。其余刊的 ISSN 请以 `tier_engine.py` / Crossref 查询结果为准，勿凭记忆填写。
> 窗口内 9 刊合计 `total=473 / ocean_hits=38`，OpenAlex 同窗口为 0。

| 期刊 | Crossref 新文 | OpenAlex | 海洋命中 |
|------|--------------|----------|---------|
| JOE | 4 | 0 | 4 |
| TGRS | 120 | 0 | 9 |
| GRSL | 15 | 0 | 1 |
| JSTARS | 106 | 0 | 13 |
| GRSM | 4 | 0 | 0 |
| T-RO | 13 | 0 | 0 |
| RA-L | 164 | 0 | 9 |
| TNNLS | 22 | 0 | 0 |
| TIP | 25 | 0 | 2 |
| **合计** | **473** | **0** | **38** |

被漏掉的高价值项（可用于验证通道是否仍有效）：`10.1109/tgrs.2026.3745627`（西北太平洋 15 角秒水深预测，SWOT 派生）、`3749930`（多视场星载微波 SST 反演）、`3748509`（双波束斜视 SAR 波浪观测）、`3749162`（VesselBench-800K 船舶检测基准）。

### 4.2 IEEE 日期字段异常取证（KunPeng 案例）

`10.1109/TGRS.2026.3708338` 在 OpenAlex 的三个日期字段全部不可用：

| 字段 | 值 | 问题 |
|------|-----|------|
| `publication_date` | 2026-01-01 | 被归一化到当年 1 月 1 日 |
| `created_date` | 2025-10-10 | ≠ 首发日（Crossref 为 2026-06-30） |
| `updated_date` | 2026-10-14 | 批量重算产物，同样不可用 |

同期验证：TGRS 2026 年全部 224 条记录均落在 1 月 1 日；ISSN 过滤本身有效（2025 全年 308 条日期正常）→ 确认是 IEEE 期刊的系统性日期塌缩，不是检索式写错。

### 4.3 四篇抽查的完整结论

| # | 文章 | DOI | 结论 |
|---|------|-----|------|
| ① | ESSD 注意力增强 3D-U-Net++ 西太温盐重构 | `10.5194/essd-18-4617-2026` | 已收录 09-04 方向五；用 Copernicus 直链致 DOI 比对假阴性 |
| ② | TGRS GBM 海洋锋检测框架 | `10.1109/TGRS.2026.3660295` | 首发 2026-02-03，早于系统首期 2026-03-23 → **11-04 补录** |
| ③ | The Innovation Informatics PINN 降海洋状态预报不确定性 | `10.59717/j.xinn-inform.2026.100051` | 首发 2026-07-20，OpenAlex + Crossref 双源无摘要 → 按纪律不收 |
| ④ | TGRS KunPeng 全球海洋环境模型 | `10.1109/TGRS.2026.3708338` | 真实漏检，根因 IEEE 日期塌缩 → **11-04 补录** |

②④ 的补录落在 11-04 期「十、补录 · 往期漏检勘误」板块。

---

### 4.4 去重前 DOI 归一化细则（2026-11-05 自 MEMORY 迁入）

同一条目可能以四种链接形态出现，只做 URL 字符串集合差必然产生假阴性：
- DOI 链接 → `doi.org/(10\..+)` 直取尾段
- Copernicus 直链 `{journal}.copernicus.org/articles/{vol}/{page}/{year}/` → `10.5194/{journal}-{vol}-{page}-{year}`
- MDPI `/issn/vol/issue/page`、IEEE `document/id` → 需查 DOI 或转标题比对
- 机构新闻稿链接 → 只能靠标题归一化（去标点、小写、前 60 字符）
规范：新条目优先用 `https://doi.org/...`，使 URL 比对天然等价于 DOI 比对。

## 五、待苏老师拍板事项（跨期延续）

| 事项 | 现状 | 需要的决策 |
|------|------|-----------|
| D 级期刊加严 | 当前 D 级（MDPI/Hindawi/预警剔除刊）强制置底 + 标题标注原因，每日约 1 条 | 三选一：A 设引用门槛 / B 每日 D 级配额 ≤2 条或 ≤8% / C 将 Frontiers 并入强制标注 |
| 周报 ISO 期号跳号 | W43 → W45，W44 凭空消失（10-25 周日 → 11-02 周一触发） | 是否改 `weekly_report.py` 按「距上期天数」命名 |
| 自动化 `ai` 状态 | 云端查询为 ACTIVE，但 10-18 记忆记为 PAUSED | 确认实际应为哪一个 |

---

## 六、维护约定

- **MEMORY.md 每超 16 KB（约 10,000 字符）触发一次归档**：把滚出 3 期的去重标识符、已结案事故叙述、实测取证明细迁入本文件。
- 归档时**只搬运不删改**，保证信息不丢；MEMORY.md 留一行指针指向本文件对应章节。
- 本文件不参与每日注入，检索时才读，因此可以持续增长。

---

## 七、经验判据的取证明细（2026-11-11 第五次压缩自 MEMORY 迁入，原文照录）

> MEMORY.md 保留压缩后的单行判据；此处保留当时的实测数字与操作步骤，便于复核判据是否仍成立。

- **IEEE Crossref created 通道已复验有效（11-05）**：窗口 10-22~11-05 跑出 total 414 / ocean_hits 33（JSTARS 14、TGRS 9、JOE 4、RA-L 4、TIP 2），本期 8 条 IEEE 论文**全部来自该通道**；`--no-abstract` 时摘要改由 `_oa_1105.py` 走 OpenAlex 重建 + Crossref `created` 定首发日（IEEE `publication_date` 恒为当年 1-1）。
- **双源无摘要即弃用（11-05 四例 + 11-06 四例）**：11-05 `oceaneng.2026.129259`、`isprsjprs.2026.10.039/.038`、`TGRS.2026.3749930`；11-06 `JSTARS.3750434`、`JSTARS.3750150`、`TGRS.3750154`、`LGRS.3750731` —— OpenAlex `abstract_inverted_index` 与 Crossref `abstract` 皆空。**绝不据标题推断**，即使与方向高度契合。
- **Zenodo 概念 DOI 须查 Tombstone（11-06 新发现）**：`10.5281/zenodo.23930484`（EOSC Marine D1.1 Handbook）在 OpenAlex 有标题/摘要/日期，DOI 却跳转到已被作者撤回的记录页（2026-11-03 Retraction/Withdrawal）。采用 Zenodo 条目一律 WebFetch 复核落地页状态；概念 DOI 尾号常与版本 DOI 差 1，检索时按尾段数字 grep。
- **publish 脚本一律用 AST，禁用正则抽条目（11-05 事故）**：11-04 的 publish 正则要求 `'source'…'url'…'date'` 连续匹配，而 `[备注]` 条目**无 url**，`.*?` 便跨节吃到下一组，把 build 脚本源码明文拼进 `index.html`/`archive.html`（线上渲染乱码）。模板见 `repair_publish_1105.py`：AST 取 SECTIONS → 跳过无 url/`[备注]` → 按行号区间替换并**先断言区间含 `'badge':`**。
- **补录板块机制（11-04）**：漏检且有价值时**不散进 9 方向**（会破 3–5 上限），末尾单列「十、补录 · 往期漏检勘误」：板块 `count_as_direction: False`；台账 `badge='[备注]'`（不计 effective）；补录 `badge='[补录]'`→`badge-errata`、`date` 填**首发日**并写明漏检原因，五审时效单列说明。
- **footer 来源按条目动态生成（11-04）**：原写死 11-02 列表，派生新期即失真；遍历 `sections` 的 `source`（按 `/` 与 `（` 截断）去重拼接。

---

## 八、2026-11-11 第六次压缩自 MEMORY 迁入（原文照录）

> 触发：MEMORY.md 16,154 B 仍在上下文注入时被截断（注入预算按字符/token 而非字节计）→ 压到约 9 KB。以下为当次移出注入面的段落原文，判据本身**未失效**，需要时按索引回查。对应 MEMORY.md 现保留单行判据与指针。

### 8.1 常见故障表 · 迁移行（MEMORY 表内保留 6 行最高频）

| 问题 | 解决方案 |
|------|---------|
| 复合 git 命令静默中断 | 收尾必查 `HEAD == origin/main` + 工作区干净 |
| curl 000 / 502 Tunnel / URLError / 302·404·405 | 沙箱代理波动或站禁用 HEAD → 换 `curl -L -m 45` 重测、HEAD 失败回退 GET、或 WebFetch 复核 |
| 臆造 URL / 聚合站日期 | 严禁按模式推断；一律查原文首发日 |
| 飞书文档同日重复 | 按标题 `海洋AI技术日报 YYYY-MM-DD` 命中即清空重写，未命中才新建（陷阱 33） |
| OpenAlex 401/429 | cursor 第 2 页起需 key、重查询扣额度；失效改 WebSearch/Crossref 人工补检 |
| OpenAlex 会议论文为 0 | 类型值须 `conference-paper`（旧 `proceedings-article` 恒返 0 且不报错）；用已知会议论文反查做阳性对照 |
| `git add -A` 后 `pull --rebase` 报 uncommitted changes（11-09） | 暂存态同样会阻断 rebase → **先 commit → 再 rebase → 再 push** |
| `gen_html` 模板硬编码「日期范围」（11-09） | 复制上期模板须同时改 TODAY/TODAY_CN/周几/日期范围；已改为 `DATE_MIN/DATE_MAX` 动态计算 |
| Zenodo 概念 DOI 的 OpenAlex 日期早于当期（11-09） | 那是记录首次出现日；时效按具体版本发布日（v1.8 = 11-04），并 WebFetch 复核非 Tombstone |

### 8.2 去重基准 · 11-09 / 11-06 高风险标识符（全量清单另见第一节）

- **11-09（36条，期刊21条58.3%）·完整 36 项见 ARCHIVE**。高风险标识符：FASST `arXiv.2610.36297`、GAP `s41612-026-01585-4`、TIP `3748963`、JSTARS `3751362`/`3750208`/`3747308`、LGRS `3750909`、TGRS `3751156`/`3749724`、LRA `3747601`、OCEAN-X `ecomagazine.com`、FIO-AOW `scs.mnr.gov.cn/202611/10d58a41`、CDO `0131-6184-2026-5-60-69`、CMIP6 `wcd-7-2155-2026`、Abyssal Claims v1.8 `zenodo.19745884`、顶测深剖面 `im-2026-02-02-003`、海滩垃圾足迹 `ecolind.2026.115751`、GNSS-R `10095020.2026.2753898`、孟加拉湾波候 `joc.70653`、SWOT+DTU21 `gji/ggag480`、涡街综述 `20964471.2026.2753277`、HY-3A、OPMM2 `fmars.2026.1941879`、PODA 奖、ISO/TC211 S-100、保护智能 `csp2.70437`、第43次南极考察队、MARLEY `dsr.2026.104771`、OSR10 `marine-ireland.ie/node/2150`、NCEI GTSPP `0319413`、马里亚纳海底图 `oceanvines.org`、pystac 1.16.0 / rio-tiler 9.4.13 / pyvista 0.49.2。
- **11-06（36条，期刊15条41.7%）·完整 36 项见 ARCHIVE**。高风险：Nereus `2610.41705`、PhysFTM `2611.03717`、GNN-VIEW `2610.35693`、BGC 零样本 `2610.39777`、JOE `3733262`/`3724447`、TGRS `3748509`/`3746583`、GRL `2026gl122406`/`2026gl123962`、GOOS 2026 `10.71245/yfva2935`、星海-BBNJ、海山图志、CMEMS `OC-1116`、MICAP `2751876`、CWAVE_S1TC `jtech-d-26-0075.1`、GAS11、PANGAEA `998107`、earthkit-data 1.3.1、gridded v0.8.2、AI 预报评测标准。
- **11-05 及更早**：已滚出 3 期窗口，全量清单见第一节，高风险子集见 3.8；去重时直接 `grep -rl posts/`。
- **勿再收名单** → 第二节（含「已收录不重发」显式标注条目）。**新增条目须标注属「质量弃用」还是「xx 期已发」**，二者语义不同。11-09 新增显式标注：WOA II 地理—主题可视化 `10.1177/14738716261492254` 属「11-02 期已发」，本期误收后已剔除。

### 8.3 漏检核查 · 迁移段落

- **已核查结论**（取证见 4.3）：ESSD 3D-U-Net++ → 09-04 已收录；GBM 海洋锋 → 首发早于首期，正当排除；PINN 不确定性 → 双源无摘要不收；KunPeng → **真实漏检**，11-04 补录。
- **根因 3**：最早期次 `2026-03-23`，此前论文属天然缺口。
- **纪律**：核查「是否收录」不能只 grep DOI，须同时 grep DOI 尾段数字、期刊简称+卷+页、英文标题词、中文标题词；「已剔除」须标注属「质量弃用」还是「xx 期已发」。

### 8.4 经验教训 · 迁移段落（MEMORY 保留浓缩单行）

- **五审必须独立复算去重（11-09 铁律）**：阶段二「已去重」不可信，须独立跑 URL 集合差 + 中文片段 + DOI 尾段三路；「新闻稿/中文标题 ↔ DOI」并存的成果两个标识符都要查（完整事故见 3.7）。
- **改数据源后回滚式重发**：`git checkout <本期首发 commit>^ -- index.html archive.html` 再重跑 publish，避免卡片重复插入；随后完整重跑 build_daily → gen_html → publish → 飞书 → 周报注入。
- **飞书回读校验项（11-09）**：`code=0` / 块数 / 链接数 / 新条目已写入 / 旧重复已移除；仅看 200 ≠ 内容正确。W46 综述 25 链接全数回查 `library.db.url`（异常 0），池内噪声（高频词 `disease`/`china`、方向七/九混入医学/农学）须人工复核，自动聚类不可直接当结论（详见 3.7）。
- **期刊占比 ≥40% 在阶段三定稿时核算（11-04）**：本期到五审才发现 29.4%，补救等于重跑两遍发布。`build_daily` 出数立即算占比，不达标就地补检。
- **方向三/四/六/八是结构性「期刊荒漠」（11-04）**：可视化/数据质量/数据管理/数据中心的产出形态是产品发布、机构动态、工具版本，池里几乎无期刊论文 → **阶段二就用 OpenAlex `title_and_abstract.search` 定向补检**。
- **无摘要即不收（11-02）**：Elsevier/ACM/OUP 新刊（Ocean Engineering / ISPRS / DSR）在 OpenAlex（`abstract_inverted_index` 空）、Crossref（`abstract` 缺）、S2 三处齐缺，ScienceDirect 有 CAPTCHA。**绝不据标题推断摘要**；改从 `data/pool/*.jsonl` 的 `abstract` 字段筛有摘要的候选。
- **宁缺不凑数（09-15 拍板）**：不为凑数跨类硬塞；日期不可核验时同样不收。
- **事件日 ≠ 报道日**：取报道/论文发布日；arXiv 以 v1 提交日为准，聚合站日期多次被证伪。
- **中文条目去重必须用中文片段 grep**：否则 URL 集合差会漏判。
- **滤镜/字段**：`issn:` 返 400 → 须 `primary_location.source.issn:`（JOE issn_l `0364-9059`）；0 结果先怀疑字段名；`host_organization` 不可靠（不能判出版商零覆盖）；`%20` 会被二次编码恒返 0 → 滤镜用真实空格；`page=` 有 `max_pages×200` 上限 → 做阳性对照 + 核对 `meta.count`。
- **索引滞后 T+2/T+3** 属正常；**池 jsonl 的 DOI URL 小写存储** → 跨源比对须大小写归一。
- **补录板块**：漏检有价值时末尾单列「十、补录」（`count_as_direction=False`），台账 `badge='[备注]'` 不计 effective，`date` 填首发日并写明原因；footer 来源按 `sections` 动态生成（勿写死）。
- **改内容必须重跑 build_daily 再跑 gen_html**；GitHub Pages 重建约 100 s，复核加 `?v=n` 破 CDN；周报 ISO 期号会跳号（W43→W45）。
- **历史事故铁律**：①HTTP 200 ≠ 业务成功（校验响应体 `code` + 回读落库；飞书曾 200 全通而 27 条链接全丢）②公开仓库禁硬编码凭证（统一 `_feishu_auth`；五审含该项）③远程文档写入须幂等复用 + 回读块数（曾堆积 137 文档 / 89 同日重复）④主题盲区＝国内院所新闻、极地/海冰；会议通道曾长期归零（10-18 修复）⑤用户指定条目与去重冲突：先核实历史收录，给结论 + 三选项交苏老师拍板。

---

## 九、2026-11-30 第七次压缩自 MEMORY 迁入（原文照录）

> 触发：11-30 期滚动去重基准至「11-30 / 11-24 / 11-14」，11-11 滚出 3 期窗口。
> 下列 11-11 高风险标识符此前仅留在 MEMORY.md 的 3 期窗口指针中，第八节未收录（`grep s41467-026-78009-7 ARCHIVE.md` 命中 0 已复核），故本次**只搬不改**迁入本节，信息零丢失。

### 2026-11-11 高风险标识符（原 MEMORY.md「去重基准」第 3 条，原文照录）
- **11-11（40 条，期刊/会议论文 22 条 55.0%）· 全量见当日日志**。高风险：`arXiv.2611.14136` HaiRuo、`s41467-026-78009-7`、`apor.2026.105325`、`10.1121/10.0047249`、`3767308.3835401`、`3849740.3856205`、`jstars.3750434`、`tgrs.3750154`、`essd-2026-872`、`s10044-026-01803-y`、`essd-18-8149-2026`、`gji/ggag484`、`arXiv.2611.04893`、`2754172`、`lno.70539`、`10.17882/121223`、`essd-18-7817-2026`、`sciencedb.space.00351`、`zenodo.23899404`、`zenodo.23769249`、`os-22-3595-2026`、`jappgeo.2026.106569`、`oceans7060092`、`eyxm-2007`、`2755548`、CMEMS 2026 Hackathon、`zenodo.23873530`、`p14hjmm9`、`essd-2026-860`、`zenodo.24086682`、`2026jc024517`、`2026ms005804`、`arXiv.2610.41596`、`s41598-026-79099-5`、`2026jc024460`、hvplot 0.13.0 / xclim 1.0.0 / rioxarray 0.24.0、`tc-20-6283-2026`、`zenodo.23992331`。

### 11-30 期新增判据的完整取证（详见 `.workbuddy/memory/2026-11-30.md` 第十节）
1. 链接验证列表与最终 `SECTIONS` 必须做 `MISSING`/`EXTRA` 双 0 集合比对（11-30 实证：FIO 已删条目仍在测、ICES WGFAST 新增条目漏测）。
2. 首页 URL 判定禁用 `/` 计数，改用 `re.fullmatch(r'https?://[^/]+/?')`（11-30 实证：GCOOS 公告页误报）。
3. 同一波官方发布连续多期报道时，新条目须改写为只聚焦未报子项并注明往期关系（CMEMS 11 月发布四报）。
4. 改内容后重跑 `publish_*.py` 前必须先回滚 index/archive 插入片段（脚本有防重复插入保护，直接重跑会 SystemExit）。
5. 卷期页 `Published` 日与第三方报道日均不得当作首发日（skill 陷阱 19 + MEMORY 铁律 10；11-30 补检 `fsag229` / `eds.2026.10063` 实证）。

### 11-24 / 11-14 完整高风险标识符（2026-11-30 第七次压缩双存，原文照录）
> 这两期仍在 3 期窗口内，MEMORY.md 保留「高频命中子集」以便速查；完整行原样双存于此，供精确去重检索，信息零丢失。

- **11-24（37 条，期刊/会议论文 17 条 45.9%）· 全量见当日日志**。高风险：文鳐新一代、海境·涡流 2.0 / AReP、`tip.2026.3753657` UIEMono、`tgrs.2026.3756018` AOG-Net、`arXiv.2611.24864` NereidVLA、`zenodo.24305811` EMO BON、`zenodo.24395655` OCEANITY、`essoar.15012546` 算子推断、`sciadv.aeh9058` WenHai-E2E、`zenodo.24228190` Seafloor Atlas、`jstars.3753633` SeaIceGS、OceanVal v0.7.2、`tgrs.3752130` CryoSat-2、`10.17882/121534`、`s41597-026-08671-5` ZOOGoN-40Y、`zenodo.24421596` ObsSea4Clim、`jstars.3755137` IHA、`j.jag.2026.105676` ObsGate-SST、`tgrs.3754725` GNSS-R、`zenodo.24153999` TropFlux v2.0、`lgrs.3753722` WaveletMAE、`s41597-026-08549-6` 物种分布、`mf26073` IMOS AODN、`s44183-026-00254-6` GFW、`figshare.34004517` MRIO、`zenodo.24225571` YH-CoralGeo、`essd-18-8275-2026` BOWTIE、`9g24-5784` Ryofu Maru、`h2f6-9302` Arafura、CMEMS November 2026 release / CIGAR、汕头环评 `post_2585395`、海上智能数据集成中心、OmniEarth v1.5.1、`zenodo.24450179`、`zenodo.24386544/24386515`、`lgrs.3753460` HRRP-ShipSAR。

- **11-14（37 条，期刊/会议论文 15 条 40.5%）· 全量见当日日志**。高风险：`isprsjprs.2026.10.039` RSCR、`zenodo.24118316/24118317` WindWaveNet、`r675ggkjxv.1`、`tsxgjvfztb`、`tverdf`、`egusphere-2026-6750`、`bams-d-25-0144.1` CyclObs、`figshare.34981021` SAGE、`zenodo.24084120` DINEOF-HPC、`02783649261500488` MariSense、`t20261110_2942266` 人工智能+自然资源、`2026-11-3-copernicus-sentinel-1-sar`、`2026-11-3-temporary-geolocation-issue`、`ex2701`、`t20261104_8303183` 科学轮坞修、parcels 4.0.3 / h5netcdf 1.8.3、`joe.2026.3731092`、`joe.2026.3723735`、`tgrs.2026.3752947`、`pone.0360659`、`joes.2026.100791`、`zenodo.24113153`、`zenodo.24019558`、`236183-ms`、`jstars.2026.3751751`、`rs18213810`、`s11802-026-6597-9`、`2026jb034067`、`zenodo.23947602`、COP31 Open Ocean Data Initiative、Ocean DNA Explorer、CMEMS 11-24 samples、SEANAV、深蓝脉动。



---

## 十、2026-12-06 第八次压缩自 MEMORY 迁入（原文照录）

> 触发：MEMORY.md 达 16359 B、注入被截断，按压缩纪律执行第八次压缩。
> 下列为压缩前 MEMORY.md **全文逐字照录**（含 12-06 飞书暂停与铁律 2/6 修订），常见故障全表 14 行、11-30/11-24/11-14 去重标识符、每日铁律 15 条、归档索引均在此，MEMORY.md 压缩版只留指针。信息零丢失。

<!-- BEGIN verbatim MEMORY.md (pre-compression 2026-12-06) -->

# 海洋AI研究日报系统记忆

> **本文件每次执行都会注入上下文，只保留「每日必需 + 决策判据」。**
> 历史台账、事故取证、滚出 3 期窗口的去重标识符、勿再收名单、待拍板事项 → **`.workbuddy/memory/ARCHIVE.md`**（检索才读）。
> **压缩纪律**：注入被截断即触发归档；已完成 11-04 / 11-05 / 11-06 / 11-09 / 11-11（第五次）/ 11-11（第六次，因注入截断）/ **11-30（第七次，11-11 高风险迁入 ARCHIVE 第九节）** 七次压缩，明细只搬不改迁 ARCHIVE，信息零丢失。

## 系统配置
- **用户** 苏老师 · **自动化ID** `ai`（`FREQ=DAILY;BYHOUR=9;BYMINUTE=0`）· **2026-10-18 起 PAUSED**，任务定义留云端，手动触发；改回 ACTIVE 即恢复
- **仓库** https://github.com/tianyunsu/ocean-data-daily-report ｜ **站点** https://tianyunsu.github.io/ocean-data-daily-report/
- **数据流（2026-12-05 起）**：`data/sections/YYYY-MM-DD.json`（唯一数据源）→ `tools/daily.py build`（AST 注入 `feishu_write_doc.py`）→ `render` → `publish`（幂等）→ `review`/`index` → `finish`（提交 + API 回读 sha）。**改内容必须重跑 build→render→publish**；详见 `RUNBOOK.md`；103 个历史按期脚本冻结在 `legacy/`（只读，禁止执行）
- **Python** `py -3`（全流程）；链接实测用系统 `Python313\python.exe`
- **OpenAlex key** 本地 `_openalex_key.txt`（gitignore）；读取序「环境变量 `OPENALEX_API_KEY` > 本地文件」，有 key 走 cursor 翻页，无 key 回退 `page=`
- **飞书发布 12-06 起暂停**（苏老师决定）：禁执行飞书/邮件脚本，`notify.py` 默认 off 判 `DISABLED`，恢复须显式 `=on` + 配凭证；凭证仍走 `_feishu_auth`（gitignore）。2026-12-10 实测：历史中的飞书 App Secret 已失效（code=10014，确认已于 10-18 轮换）；机器人 Webhook 已于 2026-12-10 由 TY 移除。详见 `RUNBOOK.md`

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
`阶段0 git pull+sync_skills.py install` → `阶段1 顶会/IEEE（≥5 条初筛）` → `阶段2 harvest+screen+来源矩阵` → `阶段3 daily.py build+render` → `阶段4 daily.py publish+notify.py+周报/看板` → `阶段5 quality.py review` → `阶段6 记忆写入+daily.py finish（提交+回读 sha，必做）`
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
| `github.com` 完全不可达（HTTP=000，直连/代理均超时）但 `api.github.com` 200 | **真实推送失败**，非单通道误判：API 回读远端 sha 落后于本地即坐实；TLS 组合参数与 `--noproxy` 均无效时无替代通道（无 SSH key/token），须保住本地提交、待恢复后 push 并回读 sha（11-30 实证） |
| 链接验证列表与最终条目不同步 | 剔除条目后未同步 `_check_links_*.py` → 已删条目仍在测、新增条目漏测；五审须先做 `MISSING`/`EXTRA` 集合比对，双 0 才采信链接结论（11-30 实证） |

## 去重基准
> `posts/` 是**全量存档**，去重脚本必扫全量；本节只留当期指针。最近 3 期＝**11-30（本期）/ 11-24 / 11-14**；11-11 及更早的完整清单与高风险标识符已迁入 `ARCHIVE.md` 第一节 / 8.2 / **第九节**；勿再收完整名单见第二节。

- **11-30（35 条，期刊/会议论文 18 条 51.4%）· 全量见当日日志**。高风险：`tgrs.3757905` SST-STCM、`jstars.3757047` CG-IceNet、`jstars.3756564` C2MT-HRFuseNet、`jstars.3755084` InSAR 固定冰、`2026gl125225` GraphCast 海洋模拟器、`arXiv.2611.28978` 世界模型综述、`sftr.2026.102298` DTO 海洋素养、`zenodo.24625825` 海龟数字孪生附录、`3829340.3842316` OceanXL、`zenodo.24515887` 3D ICE v0.4.1、GCOOS OceansMap、`fmars.2026.1987780` ORCA ML、`tgrs.3756284` DCC 交叉定标、`tgrs.3757283` GOCI-II 云掩膜、`essd-18-8693-2026` Nansen 剖面、`tgrs.3756067` SeaMTSR、`lgrs.3754286` ALOS-2、`essd-18-8949-2026` 放射性碳、`rs.3.rs-11726025/v1` 重力测深、`egusphere-2026-6669` AMSR2 亮温、`biss.10.221856` FAIR eDNA、`10.48336/d3f8-ky50` 公民科学、`zenodo.24358383` CalCOFI v2026.11.18、青岛词元标准 `5962538`、`17445302.2026.2768889` 水下滑翔机、`10.17882/121533` Ángeles 2024、`10.17895/ices.pub.35122186` WGFAST、`zenodo.24583613` Stratum/OPT、`zenodo.24585567` LME 位能异常、CMEMS AI 订正海冰密集度、copernicus-marine-toolbox v2.5.2、`zenodo.24527380` OmniEarth v1.6.0、`zenodo.20427060` ProFSea v1.1、`arXiv.2611.34925` OneOcean、`zenodo.24573071` 北印度洋复现代码。
- **11-24（37 条，期刊 17 条 45.9%）· 高频命中子集（完整行见 ARCHIVE 第九节 / 当日日志）**：文鳐新一代、海境·涡流 2.0 / AReP、`tip.2026.3753657` UIEMono、`tgrs.2026.3756018` AOG-Net、`arXiv.2611.24864` NereidVLA、`sciadv.aeh9058` WenHai-E2E、`10.17882/121534`、CMEMS November 2026 release / CIGAR、OmniEarth v1.5.1、汕头环评 `post_2585395`、海上智能数据集成中心、`lgrs.3753460` HRRP-ShipSAR。
- **11-14（37 条，期刊 15 条 40.5%）· 高频命中子集（完整行见 ARCHIVE 第九节 / 当日日志）**：`isprsjprs.2026.10.039` RSCR、`zenodo.24118316/24118317` WindWaveNet、`bams-d-25-0144.1` CyclObs、`02783649261500488` MariSense、`t20261110_2942266` 人工智能+自然资源、parcels 4.0.3 / h5netcdf 1.8.3、`joe.2026.3731092/3723735`、COP31 Open Ocean Data Initiative、Ocean DNA Explorer、CMEMS 11-24 samples、SEANAV、深蓝脉动。
- **11-11（40 条，期刊 22 条 55.0%）**：已滚出 3 期窗口，完整高风险标识符见 `ARCHIVE.md` 第九节。
- **每期阶段六**：把本期全量标识符写入当日日志，并把「最易被再次命中」的高风险标识符压成本节一行；滚出 3 期窗口即迁入 ARCHIVE。
- **标注语义**：新增勿再收条目必须写明属「质量弃用」还是「xx 期已发」，二者不可混。

## 漏检核查（完整取证 ARCHIVE 第四节）
- **根因 1 · IEEE 日期塌缩（系统性）**：TGRS 等刊 OpenAlex `publication_date` 恒为当年 1-1 → 按日期窗拉 IEEE 期刊恒返 0。修复 `stage1_ieee_crossref.py --start/--end`（Crossref `from-created-date`）→ `_stage1_ieee.json`，**阶段一 IEEE 组必须跑**。
- **根因 2 · 链接形式不一致**：同一成果可能用 DOI / 出版商直链 / 机构新闻稿 → 只做 URL 集合差会假阴性；去重前须 DOI 归一化，新条目**优先 `https://doi.org/...`**。
- **纪律**：核查「是否收录」须同时 grep DOI 尾段数字、期刊简称+卷+页、英文标题词、中文标题词；处置结论落成「已收录 / 时间窗正当排除 / 系统未运行 / 真实漏检 + 根因」四类之一。

## 每日铁律速查（取证原文 ARCHIVE 第七节 / 8.4）
1. **五审独立复算去重**，阶段二口头「已去重」不可信；「新闻稿/中文标题 ↔ DOI」两个标识符都查；中文片段只取 `[一-龥]{8,}` 纯中文连续段（含英文尾段会把出版商名误判为重复，11-11 修正）。
2. **期刊占比 ≥40% 在阶段三 `daily.py build` 出数时立即核算**（`summary()` 硬断言），不达标就地补检。
3. **方向三/四/六/八是结构性期刊荒漠** → 阶段二用 OpenAlex `title_and_abstract.search` 定向补检。
4. **双源无摘要即弃用**（OpenAlex `abstract_inverted_index` 与 Crossref `abstract` 皆空），绝不据标题推断；但**非永久黑名单**——Crossref 会后补摘要，后续期次须重查再定（11-11 实证 `JSTARS.3750434`/`TGRS.3750154` 由弃用转为收录）。
5. **阶段一 IEEE 组必须跑 Crossref created 通道**；IEEE 首发日以 `created` 为准。
6. **build 用 AST 注入 `SECTIONS`**；改内容重跑 `build→render→publish`；`publish` 幂等，重跑**无需** `git checkout` 回滚（旧铁律 6 已作废）。
7. **Zenodo 概念 DOI 须 WebFetch 查 Tombstone**（含 410 Gone；11-14 两条 CS-MACH1 均因「测试上传被删」被剔除）；概念 DOI 尾号常与版本 DOI 差 1，按尾段数字 grep；**新闻页须 WebFetch 读落地页发布时间**，防搜索引擎把旧文日期误配为今年。
8. **飞书回读校验** `code=0` / 块数 / 链接数 / 新条目已写入 / 旧重复已移除；HTTP 200 ≠ 业务成功。
9. **OpenAlex 滤镜**：`primary_location.source.issn:`（非 `issn:`）、真实空格（非 `%20`）、`conference-paper`（非 `proceedings-article`）、阳性对照 + 核对 `meta.count`；`host_organization` 不可靠；索引滞后 T+2/T+3；池 jsonl DOI URL 小写存储。
10. **事件日 ≠ 报道日**；**宁缺不凑数**；**中文条目去重必须用中文片段 grep**；工具版本查官方 release notes；**WebSearch 不可用时改走 PyPI JSON / GitHub releases / 机构新闻页 / OpenAlex+Crossref 四路直连**；GitHub Pages 重建约 100 s，复核加 `?v=n`。
11. **补录板块**：漏检有价值时末尾单列「十、补录」（`count_as_direction=False`），`badge='[备注]'` 不计 effective，`date` 填首发日并写明原因；footer 来源按 `sections` 动态生成。
12. **公开仓库禁硬编码凭证**（统一 `_feishu_auth`，五审含该项）；远程文档写入须幂等复用 + 回读；用户指定条目与去重冲突时先核实历史收录并交苏老师拍板。
13. **首页 URL 判定**一律 `re.fullmatch(r'https?://[^/]+/?')`，禁用 `/` 计数（会把 `gcoos.org/announcing-oceansmap/` 误报为首页）；**改内容重跑 publish 前**先 `git checkout HEAD -- index.html archive.html`（脚本有防重复插入保护，直接重跑会 SystemExit）。
14. **同一波官方发布连续多期报道**须改写聚焦未报子项并注明往期关系，不得换链接复述；**卷期页 `Published` 日 / 第三方报道日 ≠ 首发日**（11-30 CMEMS 四报、`fsag229`/`eds.10063` 实证）。
15. **工程入口（12-05）**：一律 `tools/daily.py`（禁复制按期脚本；`publish` 幂等、`finish` 完成即提交）；站点 `build_site.py` 白名单 + CI 全量重建；推送认 `push_verify.py` 的 sha 回读；通知缺凭证判 `DISABLED`。详见 `RUNBOOK.md`。

## 归档索引
| 需要什么 | 去哪里 |
|---|---|
| 各期全量去重标识符、勿再收名单、已发不重发标注 | `ARCHIVE.md` 第一、二节 |
| 已结案事故取证（凭证 / 文档堆积 / 截断 / 11-09 重复闭环 / 11-05 高风险） | 第三节 3.1–3.8 |
| Crossref IEEE 通道实测、日期字段取证、抽查结论、DOI 归一化细则 | 第四节 4.1–4.4 |
| 待拍板事项 / 维护约定 | 第五、六节 |
| 经验判据取证数字、第六次压缩迁入的原文（故障表、去重基准、经验教训） | 第七节 / **第八节 8.1–8.4** |
| 11-11 高风险标识符、11-30 新判据取证（第七次压缩） | **第九节** |

<!-- END verbatim MEMORY.md (pre-compression 2026-12-06) -->

## 十一、2026-12-16 MEMORY 压缩迁入（12-13/12-10 高风险标识符原文照录，全量另见各期当日日志）

- **12-13 高风险标识符**：DOI 尾段 jstars.2026.3762016、os-22-4033-2026、lgrs.2026.3761963、jstars.2026.3761410、lgrs.2026.3761986、tgrs.2026.3760539、essd-18-9429-2026、2026gl123187、jmse14232350（D 级）、jstars.2026.3758649、lgrs.2026.3758587、apor.2026.105374、s44183-026-00259-1、s44183-026-00256-4、s41597-026-08847-z、s41597-026-09031-z、apor.2026.105381、essd-18-9407-2026、s41597-026-09000-6、jmse14232276（D 级）；arXiv:2612.06156、2612.11400、2612.01340、2612.04572、2612.10556、2612.11637、2612.11612；其余标识符见当日日志
- **12-10 高风险标识符**：DOI 尾段 2026gl126118、tgrs.2026.3759268（BRU-ConvLSTM）、lgrs.2026.3758585、sciadv.aef3725（S 级超期特例，替换 Rescene-S2S 入列）、2612.02988、fmars.2026.2014757、s43247-026-04212-5、jmse14242378（D 级）、joe.2026.3732926、tgrs.2026.3759885、lgrs.2026.3759753、lgrs.2026.3760645、os-22-3863-2026、lgrs.2026.3758681、2026gl123665、fmars.2026.1933023、2026jc024053、2026jc024108、2026jc024184、os-22-3981-2026、PANGAEA.998881、essd-18-9315-2026、fmars.2026.2031669、PANGAEA.998911、science.aen4327、d41586-026-04018-7、2026jc024520、2026jc024375、2026gl125195、os-22-3937-2026、jpo-d-26-0142.1、tro.2026.3758952、tro.2026.3760662；EDITO 技术更新页、雪龙号 ceweekly 2026/1202/503893、PyPI oceanstream/1.0.0rc4、OpenDrift v1.14.13；质量弃用（双源无摘要，后续期次重查）：ocemod.2026.102874/102870/102871/102864、pocean.2026.103876、marenvres.2026.108606；SST-STCM（tgrs.2026.3757905）与放射性碳数据集（essd-18-8949-2026）为 2026-11-30 期已发，本期初版误收、五审查出后替换；Rescene-S2S（2612.05767）12-10 期发布后被 S 级特例替换，勿再收

## 第十二节 12-16 高风险标识符（2026-12-20 滚出 3 期窗口迁入，只搬不改）

- **12-16 高风险标识符**：DOI 尾段 sciadv.aej4669（DeepENSO）、tgrs.2026.3760549、oceaneng.2026.129911、tgrs.2026.3762628、20964471.2026.2759389、s26247831（D 级）、jstars.2026.3762649、jstars.2026.3759559、apor.2026.105373、s12145-026-02354-w、epsl.2026.120518、joe.2026.3747432、bg-23-8981-2026、ress.2026.114060、lgrs.2026.3762557、tc-20-7341-2026、essd-18-9571-2026、gdj3.70123、4jh5xe87、s44183-026-00257-3、frma.2026.1968474、lra.2026.3762850、joe.2026.3748755、apor.2026.105367、essd-18-9631-2026、bg-23-8961-2026、15481603.2026.2767964、gmd-19-11843-2026；arXiv:2612.23990；CMCC OCEANITY 2026-12-03、新华社雪龙卸货 2026-12-15、PyPI oceanstream/1.0.0 与 oceanarray/0.7.0、CRAN argoFloats 1.0.11；质量弃用重查：tgrs.2026.3763102/3764272/3758629/3764401、jstars.2026.3764064、tip.2026.3761543（双源无摘要）；DriftGuard fmars.2026.1977051 首发 2026-10-14 超窗未收

## 第十三节 12-23 高风险标识符（2026-12-30 滚出 MEMORY 迁入，只搬不改）

- **12-23 高风险标识符**：fmars.2026.2068150、tgrs.2026.3764447、lgrs.2026.3761820、j.srs.2026.100562、fmars.2026.2036339、mwr-d-26-0125.1、j.apor.2026.105382、arXiv:2612.29575、os-22-4049-2026、s41558-026-02818-3、isprs-archives-l-2-w1-2026-145-2026、j.dsr.2026.104795、j.ecoinf.2026.104198、2768315、fmars.2026.1993387、Zenodo 25155482、fmars.2026.2040691、ggag539、fmars.2026.2040324、s44183-026-00260-8、elementa.2025.00132、s41598-026-84337-x、fmars.2026.1973657、essd-18-9715-2026、s41598-026-81504-y；NOAA PSL El Niño 看板、Copernicus GlobCurrent 1/8°、OBIS dd811fa3、自然资规〔2026〕10号、Scripps Deep Argo、广东湾数阳江专区、PyPI radcalnet-oc/1.3.0 与 xvortices/0.3.0 与 copernicusmarine-delivery/1.1.0；五审抓出 12-16 重复 tgrs.2026.3762628 与 lgrs.2026.3762557 已替换勿再误选
