#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
直接以数据对象形式定义，绕过字符串引号冲突
"""
import requests
import json
import sys
import time
import os
from datetime import datetime, timedelta

# 2026-10-18 苏老师决定整改：APP_ID / APP_SECRET 明文从公开仓库移除，
# 统一改由 _feishu_auth 供给（环境变量 > 本地 _feishu_credentials.env）。
import _feishu_auth

APP_ID, APP_SECRET = _feishu_auth.get_app_credentials()
TENANT_DOMAIN = "wcn5jx0ifkx3.feishu.cn"

if not APP_ID or not APP_SECRET:
    print("错误：未找到飞书应用凭证。请设置环境变量 FEISHU_APP_ID / FEISHU_APP_SECRET，"
          "或创建本地 _feishu_credentials.env（已在 .gitignore）。")
    sys.exit(1)

yesterday_cn = (datetime.now()).strftime('%Y年%m月%d日')
today_date = (datetime.now()).strftime('%Y-%m-%d')
SECTIONS = [{'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'abstract': '纯数据驱动的神经网络常违反物理定律，限制其稳健性与泛化能力。该研究在网络结构中用专用层硬性保持全球平均海面高度异常，使约束在构造上被精确满足，并在理想化浅水模式与全球海面高度异常预报任务上验证：保体积模型系统性优于无约束模型，误差最多降低约 20%，预报时效越长改善越大，且优于事后订正，说明训练中强制物理一致性比事后修正输出更有益。（Geophysical Research Letters，2026-11-29）', 'badge': '[论文]', 'date': '2026-11-29', 'source': 'Geophysical Research Letters', 'title': '硬约束神经网络预报全球海面高度异常：把全球平均守恒写进网络结构，误差最多降低约 20%', 'url': 'https://doi.org/10.1029/2026gl126118'}, {'title': 'BRU-ConvLSTM：云污染下海温概率预报的贝叶斯重构与不确定性双通道框架，南海与湾流区优于代表性基线', 'badge': '[论文]', 'abstract': '卫星海表温度观测常受云污染影响而空间不完整，现有数据驱动预报多为确定性预报，不显式刻画预测不确定性。BRU-ConvLSTM 先用贝叶斯神经场重构不完整海温观测并导出相对不确定性作为空间变化的重构可靠性信息，再把重构海温与不确定性序列共同输入不确定性引导的双通道 ConvLSTM，让重构可靠性指导下游时空预报，两通道分别输出确定性预报与单调多分位概率预报。在南海与湾流区的实验中，该模型总体优于代表性确定性与概率基线，观测缺失越严重改善越明显；稀疏化分析显示相对不确定性越高预报误差一般越大，提供了有用的相对可靠性信息。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-02）', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'url': 'https://doi.org/10.1109/tgrs.2026.3759268', 'date': '2026-12-02'}, {'abstract': '现有深度学习方法多只预报单一海洋状态变量，且在离线学习范式下训练成本高、预报性能不理想。该模型用图采样聚合、长短期记忆网络与多层感知机分别捕捉空间关系、时间趋势与变量特征，同时预报三维海洋状态变量，并对比离线学习与增量学习：在固定测试集上增量学习以略增误差换取训练时间与浮点运算量下降，在变化测试集上增量学习的预报误差反而低于离线学习，为海洋状态变量预报提供了潜在新路径。（IEEE Geoscience and Remote Sensing Letters，2026-11-30）', 'badge': '[论文]', 'date': '2026-11-30', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'title': '时空融合网络加增量学习同时预报三维海洋状态变量：变测试集上增量学习误差更低、训练更省', 'url': 'https://doi.org/10.1109/lgrs.2026.3758585'}, {'abstract': '次季节至季节预报（未来 2 至 6 周）支撑农业、能源与灾害管理，但业务动力集合与紧凑数据驱动模型在第 3 周及以后都难以保持技巧。Rescene-S2S 用慢时钟在地球物理自编码器潜空间生成周平均、两个快时钟在网格上推进 1.5 度全大气状态，预报第 3 至 6 周平均距平。在 2022 年 91 个起报日的 6 个变量、48 组全球对比中，它在均方根误差与距平相关上全部优于 ECMWF 50 成员延伸期集合的集合平均，第 3 周 2 米气温距平相关从 0.548 提升至 0.687，且在全部变量与时效上优于机器学习模型 FuXi-S2S。（arXiv 预印本，2026-12-03）', 'badge': '[论文]', 'date': '2026-12-03', 'source': 'arXiv', 'title': 'Rescene-S2S：多时钟生成模型做次季节预报，第 3 周 2 米气温距平相关从 0.548 提升至 0.687', 'url': 'https://arxiv.org/abs/2612.05767'}, {'abstract': '海表温度预报难在海洋温度场受区域地理、洋流与大气条件塑造的复杂空间相关与长程时间依赖。AOG-Net 先用高斯核相似性在有效海洋格点上学习初始图，再通过图脉冲注意力自适应修正图结构，图卷积提取空间表征、双向 Mamba 建模时间依赖。在 NOAA OI-SST 的渤海、黄东海与南海三个海区数据上，该模型在多个预报时效上均优于代表性基线，15 天预报平均绝对误差在渤海、东海与南海分别最多降低 30.90%、19.38% 与 12.44%，代码已公开。（arXiv 预印本，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'arXiv', 'title': 'AOG-Net：自适应海洋图学习加双向 Mamba 做区域海温预报，15 天预报渤海平均绝对误差最多降低 30.90%', 'url': 'https://arxiv.org/abs/2612.02988'}], 'title': '一、海洋人工智能'}, {'en': 'Ocean Digital Twin', 'items': [{'abstract': '台风海域的波浪决定长重现期设计条件，但传统标准假设波候平稳。该研究用 46 年（1979–2024）ERA5 有效波高在 1750 个格点提取台风浪事件，在非平稳复合泊松–Gumbel 框架下量化设计寿命风险：百年设计、50 年服役期下，约 49% 格点的条件风险比点估计超过 1，集中在南海北部沿岸；珠江口以东海域风险比中位数在两种情景下分别为 1.47 与 1.96，对应设计波高中位数调整 7.1% 与 15.5%，为海洋工程全寿命可靠性再评估指明区域重点。（Frontiers in Marine Science，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'Frontiers in Marine Science', 'title': '非平稳台风浪气候放大南海北部设计寿命超标风险：百年设计、50 年服役期下珠江口以东风险比可达 1.96', 'url': 'https://doi.org/10.3389/fmars.2026.2014757'}, {'abstract': '北极多年冻土融化与海岸侵蚀加速会动员封存在冻土中的汞，但直接观测稀疏使储量与通量约束不足。该研究用随机森林结合实地数据，从沉积学与土地覆盖数据预测沉积物汞浓度，模型与观测相关系数为 0.68，可解释 44% 至 46% 的变异。应用于加拿大育空海岸，估算汞总储量为 381000 千克（95% 预测区间 267000 至 503000 千克），侵蚀驱动的年释放量为 120 千克（80 至 160 千克），近岸汞与甲基汞数据显示近岸滞留有限，提示动员的汞多向离岸输运。（Communications Earth & Environment，2026-11-30）', 'badge': '[论文]', 'date': '2026-11-30', 'source': 'Communications Earth & Environment', 'title': '机器学习量化多年冻土海岸汞储量与入海通量：育空海岸汞储量约 38.1 万千克，年侵蚀释放约 120 千克', 'url': 'https://doi.org/10.1038/s43247-026-04212-5'}, {'title': 'EDITO 技术更新（2026 年 12 月）：NECCTON 与 OBIS 数据接入欧洲数字孪生海洋，EMODnet 实现自动同步', 'badge': '[动态]', 'abstract': '欧洲数字孪生海洋（EDITO）12 月 9 日发布技术更新：NECCTON（新哥白尼高营养级海洋网络能力）的海洋高营养级与鱼类、底栖生境、污染物及气候变化影响产品已接入 EDITO，可在 EDITO 查看器中与哥白尼海洋、EMODnet 产品并列可视化；海洋生物多样性信息系统 OBIS 也已发布至 EDITO 数据目录。EDITO 数据湖通过与 EMODnet 的全自动同步持续更新，世界海洋物种目录与欧洲追踪网络数据已转为云优化格式，无需下载完整数据集即可在个人设备上高效访问分析。首期 EDITO 学院培训于 11 月 5 日举行，179 人参加，其中 89% 为首次参加 EDITO 活动；首个 EDITO 资助征集获奖项目 EcoFish4EDITO 将把 EcoScope 渔业与生态系统模型转为可互操作的 EDITO 服务。（EDITO，2026-12-09）', 'source': 'EDITO', 'url': 'https://www.edito.eu/news/edito-technical-updates/', 'date': '2026-12-09'}, {'abstract': '近岸表层盐度预报需同时刻画时间变异与空间异质性。HCTF-Net 以 30 天多变量历史直接做 7、14、30 天格点预报，融合多时相编码、时效条件空间融合、自适应多尺度卷积与历史梯度引导注意力。在长江口及邻近东海 107 个有效格点的 0.25 度 GLORYS 再分析上，时序卷积变体在 2020–2023 年回算中 7、14、30 天均方根误差分别为 2.10、2.41 与 2.68 PSU，30 天预报较持续性预报降低 22.21%、较季节气候降低 12.95%，但快速变化事件的召回率仅 1.34%，突变预报仍是短板。（Journal of Marine Science and Engineering，2026-12-08；MDPI 集团刊，D 级）', 'badge': '[论文]', 'date': '2026-12-08', 'source': 'Journal of Marine Science and Engineering', 'title': '长江口表层盐度多时相融合预报 HCTF-Net：30 天预报较持续性预报均方根误差降低 22.21%（MDPI 集团刊，D 级）', 'url': 'https://doi.org/10.3390/jmse14242378'}], 'title': '二、海洋数字孪生'}, {'en': 'Ocean Visualization', 'items': [{'abstract': '水下图像常因严重色偏与深海光照退化而质量下降，现有深度学习增强方法在极端场景下不稳定。该研究先提出面向水下环境的 Retinex 校正模型，纳入水体介质与噪声物质对成像的影响，再提出 RCG-Net，用噪声、反射率与光照三个估计分支估计模型分量，并以三域联合损失优化细节恢复、色彩校正与感知质量。无需大规模训练集，该模型在 5 个涵盖不同色偏与光照退化的真实数据集上达最优水平，并在专为水下色彩校正设计的 Color-checker7 上表现优异。（IEEE Journal of Oceanic Engineering，2026-12-01）', 'badge': '[论文]', 'date': '2026-12-01', 'source': 'IEEE Journal of Oceanic Engineering', 'title': 'RCG-Net：水下图像增强的 Retinex 校正引导网络，在 5 个真实数据集上达最优并通过 Color-checker7 色彩校正检验', 'url': 'https://doi.org/10.1109/joe.2026.3732926'}, {'abstract': '色偏与不均匀光照会改变水下目标外观，给目标检测带来困难。TP-UOD 用环境描述引导检测器训练，含水下场景感知净化与水下原型感知增强两个辅助模块：前者用冻结 CLIP 模型预测 7 个固定色偏与光照嵌入的图像相关权重，后者结合图像相关与共享原型提供互补的特征对齐约束。在 DUO、RUOD 与 S-UODAC2020 上平均精度分别为 70.1、64.0 与 30.2，分别比 YOLOv8s 基线高 3.2、2.0 与 2.0 个百分点，推理时辅助模块全部移除，仅留 1117 万参数、28.80 GFLOPs 的基线检测器。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-03）', 'badge': '[论文]', 'date': '2026-12-03', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'title': 'TP-UOD：场景感知文本提示特征净化做水下目标检测，DUO 数据集平均精度 70.1，比 YOLOv8s 高 3.2 个百分点', 'url': 'https://doi.org/10.1109/tgrs.2026.3759885'}, {'abstract': '合成孔径雷达舰船检测对海上监视至关重要，但标注 SAR 样本稀缺、海面杂波与斑点噪声使检测困难，而光学遥感图像更易标注。该框架先用 CycleGAN 生成中间域，把光学舰船语义向 SAR 域迁移以缩小模态差距，再用跨域感知空间结构模块保留局部舰船结构并建模长程海面上下文，最后用伪标签去噪模块以中心区域显著性校验过滤教师模型生成的伪标签。在多个公开数据集上的实验表明，该方法在不同光学到 SAR 适应设置下均提升跨域 SAR 舰船检测性能。（IEEE Geoscience and Remote Sensing Letters，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'title': '光学到 SAR 无监督域适应做舰船检测：CycleGAN 搭桥加伪标签去噪，缓解 SAR 标注样本稀缺', 'url': 'https://doi.org/10.1109/lgrs.2026.3759753'}, {'abstract': '意大利西西里岛西南部卡波圣马可浅滩位于北西西里海峡大型走滑断层区，伴有气体排放与泥火山。该研究综合三种仪器重建当地海底形态：岸基 X 波段海洋雷达监测海面并通过波浪频散关系反演浅水水深，低浊度条件下的 Sentinel-2 卫星影像利用可见光波段穿透水体，船载多波束测深仪直接高分辨率测绘海底。三类异构数据的综合比较给出详细的浅滩水深图，可识别 25 米水深以内的淹没结构，并评估了各技术的作业能力与局限。（IEEE Geoscience and Remote Sensing Letters，2026-12-04）', 'badge': '[论文]', 'date': '2026-12-04', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'title': '多传感器融合测绘西西里岛卡波圣马可浅滩水深：X 波段雷达、Sentinel-2 与多波束结合，识别 25 米以内的淹没结构', 'url': 'https://doi.org/10.1109/lgrs.2026.3760645'}], 'title': '三、海洋可视化'}, {'en': 'Ocean Data Quality', 'items': [{'abstract': '西黑海沿岸快速评估海岸洪水需在保留物理驱动联系的同时筛查多风暴情景。该研究结合海平面高频观测、哥白尼海洋波浪与黑海物理再分析、ERA5 大气强迫、水深与岸线数据及 14 次 XBeach 模拟，训练随机森林等 4 种树模型加权集成的代理模型，以 2023 年 11 月风暴训练、2024 年 12 月完整风暴检验：最大淹没水深均方根误差 0.082 米、R² 为 0.45，但岸线连通淹没范围的时间变化未被复现。一次 73 小时风暴的集成评估仅需 0.025 秒，而 XBeach 单次中位运行约 2 小时，作者明确该配置只宜快速筛查与识别需精细模拟的情形，尚不能作为独立的业务预报。（Ocean Science，2026-11-27）', 'badge': '[论文]', 'date': '2026-11-27', 'source': 'Ocean Science', 'title': 'XBeach 引导的机器学习代理模型快速筛查海岸洪水：73 小时风暴评估仅 0.025 秒，但只宜作筛查而非业务预报', 'url': 'https://doi.org/10.5194/os-22-3863-2026'}, {'abstract': '基于遥感重构海洋声速剖面时，个别剖面性能会下降，且上层海洋与声道结构恢复存在不确定性。CME-SSP 用验证约束的两阶段多专家门控框架，集成冻结主干、互补专家与独立结构估计模块，分别估计混合层深度与声道轴深度。在南海 5 个 Argo 平台的 179 条历史测试剖面上，完整模型均方根误差从 WOA23 的 2.0927 米/秒降至 1.7322 米/秒，降幅 17.23%，对 WOA23 的胜率从 64.80% 升至 72.07%，混合层深度与声道轴深度的平均绝对误差也均优于 WOA23，适用深度约 0 至 2000 米。（IEEE Geoscience and Remote Sensing Letters，2026-11-30）', 'badge': '[论文]', 'date': '2026-11-30', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'title': 'CME-SSP：遥感重构海洋声速剖面，南海 179 条 Argo 剖面均方根误差较 WOA23 降低 17.23%', 'url': 'https://doi.org/10.1109/lgrs.2026.3758681'}, {'abstract': '中尺度涡旋（10 至 100 千米）在海洋动力、气海相互作用与生物地球化学循环中居核心地位。该研究用涡旋检测算法与 SWOT 测高导出的地转流分析 6 个海区的涡旋合成：与 DUACS 多任务测高格点相比，SWOT 快照分辨的涡旋小 9% 至 46%，揭示了 DUACS 平滑掉的大量小涡旋；同等尺度下 SWOT 涡旋能量更强，相对涡度最高达 2.6 倍，源于更锐利的水平流速梯度。这凸显 SWOT 在观测表层流梯度与涡旋动力方面的变革性作用，对海流产品与气海相互作用研究有直接意义。（Geophysical Research Letters，2026-11-28）', 'badge': '[论文]', 'date': '2026-11-28', 'source': 'Geophysical Research Letters', 'title': 'SWOT 高分辨率观测揭示更小、更强的涡旋：较 DUACS 涡旋小 9% 至 46%，相对涡度最强达 2.6 倍', 'url': 'https://doi.org/10.1029/2026gl123665'}, {'abstract': '中尺度涡旋在半封闭海盆的动量、热量与营养盐再分配中起关键作用，但沿岸地区陆地污染与测高精度下降使卫星检测困难。该研究对比 SWOT 宽刈幅测高产品与传统多任务星下点测高产品在第勒尼安海的涡旋检出：SWOT 在各季节检出的中尺度涡旋系统性更多，反气旋结构增加尤为显著，且涡旋半径与振幅等几何与强度特征也有差异。冬季约 50% 的反气旋涡旋位于海岸 50 千米以内，而传统产品仅为 39%，表明 SWOT 揭示了此前未分辨的小尺度与沿岸反气旋涡旋。（Frontiers in Marine Science，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'Frontiers in Marine Science', 'title': 'SWOT 宽刈幅测高提升第勒尼安海沿岸中尺度涡旋检出：冬季约半数反气旋涡旋位于海岸 50 千米内', 'url': 'https://doi.org/10.3389/fmars.2026.1933023'}], 'title': '四、海洋数据质量'}, {'en': 'Ocean Data Processing', 'items': [{'title': '西北地中海浮游植物群落数十年尺度变化：2003–2019 年向小型化转变，颗粒有机碳输出下降', 'badge': '[论文]', 'abstract': '浮游植物群落结构的数十年尺度变化可改变初级生产路径与生物碳泵效率，但半封闭海盆的数十年尺度观测证据仍稀缺。该研究分析西北地中海利古里亚海 DYFAMED/BOUSSOLE 站多年代高效液相色谱色素时间序列，用诊断色素把群落分为微微型、纳米与微型浮游植物三类并去除季节性后估计趋势：2003 至 2019 年间各深度均向更小粒级转变，微微型浮游植物贡献增加，其色素特征与表层聚球藻、深层原绿球藻增强一致；微型浮游植物（主要为硅藻）显著下降，纳米级无趋势。200 米与 1000 米沉积物捕获器记录（2000–2018）显示 200 米质量通量与两深度颗粒有机碳输出均下降，与冬季混合减弱和寡营养化加剧一致。（Journal of Geophysical Research: Oceans，2026-12-10）', 'source': 'Journal of Geophysical Research: Oceans', 'url': 'https://doi.org/10.1029/2026jc024053', 'date': '2026-12-10'}, {'abstract': '极端海浪高分辨率预估对理解未来海岸脆弱性、设计韧性基础设施至关重要。该研究用 0.1 度 WAM 波浪模式与 6 个区域气候模式的高分辨率风场，预估渤海、黄海与东海在全球升温 1.5、2、3 与 4 摄氏度下的极端海浪，并用基于 N 维概率密度函数变换的多变量偏差订正校正有效波高与平均波周期。结果显示，升温水平越高，极端波浪事件平均强度增幅越显著，在东海尤为一致；事件频率则呈下降趋势但模式间一致性低。预估不确定性主要来自内部变率（占总量的 20% 至 90%），模式不确定性次之，排放情景不确定性最小。（Journal of Geophysical Research: Oceans，2026-11-26）', 'badge': '[论文]', 'date': '2026-11-26', 'source': 'Journal of Geophysical Research: Oceans', 'title': '中国近海极端海浪高分辨率预估：升温越高极端波浪强度增幅越大，不确定性主要来自内部变率', 'url': 'https://doi.org/10.1029/2026jc024108'}, {'abstract': '丹麦海峡溢流水是大西洋经向翻转环流下肢输送的关键水团，把气候信号传入深海。该研究用生物地球化学 Argo 浮标与系泊仪器的新型水文与氧观测，结合简单流管模型，研究溢流水性质的沿程变化与季节性：氧的沿程变化与夹卷环境水的混合一致；格陵兰法韦尔角外海全年系泊氧观测揭示的季节性与盐度季节性相似，可能反映丹麦海峡上游源区水的季节性，且异常可沿溢流路径被动传播，对密度影响有限。这凸显深层北大西洋通风对北欧海水团性质变化的敏感性。（Journal of Geophysical Research: Oceans，2026-11-26）', 'badge': '[论文]', 'date': '2026-11-26', 'source': 'Journal of Geophysical Research: Oceans', 'title': '丹麦海峡溢流水氧含量沿程变化与季节性：新型氧观测揭示深层北大西洋通风对北欧海源区水团性质敏感', 'url': 'https://doi.org/10.1029/2026jc024184'}, {'abstract': '浮游植物粒级是影响海洋有机碳生产及其在食物网中传递效率的关键指标，但南极许多海区采样不足。该研究利用夏季航次在很少采样的西北威德尔海陆架与开阔水域采集的数据，结合粒级分馏叶绿素 a、高效液相色谱色素与现场辐射观测：高效液相色谱与分馏过滤法对总叶绿素 a 与粒级叶绿素 a 的估计总体一致；其他南大洋海区发展的海色叶绿素 a 算法在该区表现良好，优于系统性低估的标准全球算法；中等粒级（纳米级）浮游植物在陆架与开阔水域均占主导。三组分模型参数与南极半岛西侧独立数据集相似，支持纳米级浮游植物在整个南极半岛周边占主导。（Ocean Science，2026-12-07）', 'badge': '[论文]', 'date': '2026-12-07', 'source': 'Ocean Science', 'title': '西北威德尔海浮游植物粒级结构：纳米级浮游植物在陆架与开阔水域均占主导，全球算法系统性低估叶绿素 a', 'url': 'https://doi.org/10.5194/os-22-3981-2026'}], 'title': '五、海洋数据处理'}, {'en': 'Data Management and Sharing', 'items': [{'abstract': '该数据集提供三套北极冰间水道日掩膜，源自 AMSR-E 与 AMSR2 卫星海冰产品，覆盖 2002 至 2024 年：第一套为 2002 至 2011 年，第二套为 2012 至 2018 年，第三套为 2018 至 2024 年，2011 至 2012 年的一年空缺源于 AMSR-E 向 AMSR2 的切换。所用产品为不来梅大学海冰遥感组的日海冰密集度数据，研究区为北纬 65 至 90 度的北极海，冬季定义为 11 月至次年 4 月，冰间水道阈值为海冰密集度的 50%，完整检测方法见 Wong 等 2026 年论文。（PANGAEA，2026-12-04）', 'badge': '[数据]', 'date': '2026-12-04', 'source': 'PANGAEA', 'title': 'PANGAEA 发布北极冰间水道日掩膜数据集（2002–2024）：AMSR-E/AMSR2 海冰密集度，冬季 11 月至次年 4 月', 'url': 'https://doi.org/10.1594/PANGAEA.998881'}, {'abstract': '冰面湖广泛分布于南极，通过反照率反馈调节地表能量平衡、通过水力破裂促进冰架解体并影响冰动力。以往监测多依赖 Landsat 与 Sentinel-2 等窄幅卫星数据，观测不连续、重访间隔长，难以捕捉冰面水文快速演变。该数据集在机器学习框架内融合高时间分辨率 MODIS 与高空间分辨率 Sentinel-2 数据，生成 2000 至 2023 年的 8 天分辨率南极冰面湖分数数据集：约 83% 的冰面湖像元在 23 个融化季中的平均持续率低于 5%，多年平均最大湖面面积估计为 4103±1479 平方千米，约 65% 的冰面湖位于接地线 10 千米以内。数据集公开存于 Zenodo。（Earth System Science Data，2026-12-04）', 'badge': '[论文]', 'date': '2026-12-04', 'source': 'Earth System Science Data', 'title': '南极冰面湖 23 年数据集：MODIS 结合 Sentinel-2 的 8 天分辨率记录，多年平均最大湖面约 4103 平方千米', 'url': 'https://doi.org/10.5194/essd-18-9315-2026'}, {'abstract': '《国家管辖范围以外区域海洋生物多样性协定》（BBNJ 协定）以标准化批次标识符为核心，建立了从采集前通报到利用的遗传资源追溯初步框架，但与专利制度的接口仍有缺口。世界知识产权组织《知识产权、遗传资源和相关传统知识条约》要求专利申请人披露遗传资源来源，却本身不能保证可追溯：来源含义不确定、允许声明不知情、缺乏强制真实性核查、制裁有限、生效时间不确定。比较欧盟、中国与印度表明，更强的披露义务未必带来更强的可追溯性。作者提出三层方案：短期统一利用通报格式并强化信息联接，中期在 WIPO 框架内制定非约束性示范指南，长期推动信息交换所开放平台与专利合作条约系统互操作，实现专利信息与遗传资源记录的双向检索。（Frontiers in Marine Science，2026-12-03）', 'badge': '[论文]', 'date': '2026-12-03', 'source': 'Frontiers in Marine Science', 'title': 'BBNJ 协定与专利制度如何衔接：仅靠披露来源无法实现国家管辖外海域遗传资源可追溯，需三层信息联通设计', 'url': 'https://doi.org/10.3389/fmars.2026.2031669'}, {'abstract': '该数据集研究温度与海水酸化对欧洲扁牡蛎从担轮幼体到稚贝各幼体阶段的联合影响，同时考察 pH 降低对细菌生长的潜在影响，以更全面理解酸化对幼体死亡率的作用。幼体与稚贝暴露于 4 个温度（18、22、26 与 30 摄氏度）与 4 个 pH 处理（环境 7.83–7.92 及三档降低），细菌实验采用同样的 4 个 pH 处理。数据集纳入国际原子能机构海洋酸化国际协调中心的数据汇编，用 seacarb R 包计算了完整一致的碳酸盐系统变量，原始值与重算参数一并存档，碳酸盐化学计算日期为 2026 年 12 月 4 日。（PANGAEA，2026-12-07）', 'badge': '[数据]', 'date': '2026-12-07', 'source': 'PANGAEA', 'title': 'PANGAEA 发布欧洲扁牡蛎幼体酸化实验数据集：4 个温度与 4 个 pH 处理下的存活、生长与细菌实验数据', 'url': 'https://doi.org/10.1594/PANGAEA.998911'}], 'title': '六、数据管理与共享'}, {'en': 'Open Cruises and Expeditions', 'items': [{'abstract': '船时 12 月 1 日 7 时 40 分（北京时间 10 时 40 分），搭载中国第 43 次南极考察队的“雪龙”号极地科考船抵达南极普里兹湾，在距南极中山站约 37 千米的陆缘冰区开始卸货，标志着考察队抵达中山站后相关任务即将全面开展。此次卸货计划持续 20 天，由“雪龙”号与“雪龙 2”号共同完成约 2000 吨业务科考、后勤与建设物资的卸运和近 120 名人员登陆，“雪龙 2”号预计 12 月 11 日抵达中山站。本次考察由自然资源部组织，来自国内 100 多家单位的 600 余名队员参加，预计 2027 年 4 月返航；“雪龙”号将于 12 月 21 日前离开普里兹湾前往秦岭站。（新华社，2026-12-02）', 'badge': '[航次]', 'date': '2026-12-02', 'source': '新华社', 'title': '第 43 次南极考察：“雪龙”号抵达中山站陆缘冰区开始卸货，约 2000 吨物资、近 120 人登陆，卸货计划持续 20 天', 'url': 'https://www.ceweekly.cn/tupgushi/2026/1202/503893.html'}, {'abstract': '南极科学的核心挑战是理解南极大陆、周围海洋、海冰与生态系统如何变化及其对全球气候、生物多样性与人类的影响。南大洋连接世界主要洋盆，吸收热量与二氧化碳，调节热量、淡水与营养盐分布，但许多过程因观测困难而认识不足。南大洋观测系统（SOOS）为多学科观测协调与数据共享提供框架，其韧性取决于持续参与、协调与投入；长期观测能区分自然变率与持续趋势、检验模式预测。2027 至 2029 年观测阶段的 Antarctica InSync 计划将协调南极洲与南大洋首次真正同步的环极观测，第五次国际极地年（2032–2033 年）则聚焦快速极地变化。（Science，2026-12-03）', 'badge': '[论文]', 'date': '2026-12-03', 'source': 'Science', 'title': 'Science 展望：南极科学的未来取决于持续观测与国际合作，南大洋观测系统与 2027–2029 年同步观测计划是关键', 'url': 'https://doi.org/10.1126/science.aen4327'}, {'abstract': '2026 年北极苔原因异常温暖与融雪而比卫星记录中任何一年都更绿，这是最新一期《北极报告卡》的多项气候变化显著指标之一。报告卡于 12 月 8 日在美国地球物理联合会年会上发布：2025 年 10 月至 2026 年 9 月，格陵兰冰盖损失冰量超 2000 亿吨，北冰洋海冰在最冷月份的覆盖范围创历史最低；由于二氧化碳上升导致的海洋酸化，北太平洋海盆成为首个出现大范围“腐蚀性”条件的海盆。报告卡自 2006 年起每年 12 月由 NOAA 发布，今年 8 月 NOAA 突然撤回支持后由美国地球物理联合会等机构接手，评审由北极理事会支持的北极监测与评估计划协调。（Nature，2026-12-08）', 'badge': '[要闻]', 'date': '2026-12-08', 'source': 'Nature', 'title': '2026 年北极报告卡：北极苔原绿度创卫星记录最高，格陵兰冰盖一年损失超 2000 亿吨冰', 'url': 'https://www.nature.com/articles/d41586-026-04018-7'}, {'abstract': '南大洋是全球气候系统与环流的关键组成，沿南极陆架与陆坡的涡旋驱动热通量与动量交换强烈影响海冰形成与融化、致密水团形成、洋盆间连通与全球经向翻转环流。该研究利用 169 个系泊站部署的 612 台仪器记录，做环南极一致的观测评估：陆坡上的涡动能约为陆架的 5 倍，纬向与经向涡旋热通量绝对值通常放大一个量级；垂直平均总纬向热通量在陆架上比经向热通量大约 90%，在陆坡上大约 20%。潮汐变率主导南极边缘大部分区域的涡动能谱，罗斯海西北部德雷加尔斯基海槽附近的涡旋活动为南极最高，涡动能与涡旋热通量比别处约高一个量级。（Journal of Geophysical Research: Oceans，2026-11-26）', 'badge': '[论文]', 'date': '2026-11-26', 'source': 'Journal of Geophysical Research: Oceans', 'title': '环南极涡旋通量观测评估：169 个系泊站、612 台仪器揭示罗斯海西北部涡旋活动为南极之最', 'url': 'https://doi.org/10.1029/2026jc024520'}], 'title': '七、开放航次与科考'}, {'en': 'Ocean Data Centers', 'items': [{'abstract': '热带气旋通过垂直混合使海面降温、次表层增暖，但次表层暖异常的长期演变此前从观测角度认识不足。该研究用多平台观测数据，对西太平洋开阔大洋热带气旋过境前后 30 天至 180 天做合成分析：夏季热带气旋引起的次表层暖异常至少持续 180 天，以多普勒频移罗斯贝波形式向西传播；混合层热收支分析表明，该异常约在过境 100 天后通过夹卷进入冬季混合层而使海面增暖。这说明夏季发展的热带气旋可通过再现过程影响随后冬季的区域气候。（Journal of Geophysical Research: Oceans，2026-12-01）', 'badge': '[论文]', 'date': '2026-12-01', 'source': 'Journal of Geophysical Research: Oceans', 'title': '夏季热带气旋留下的次表层暖异常可存留 180 天以上：以罗斯贝波西传，约 100 天后通过夹卷使海面增暖', 'url': 'https://doi.org/10.1029/2026jc024375'}, {'abstract': '太平洋经向翻转环流的回流路径仍是全球海洋最难解的组成之一：溶解氧通常随水团老化而耗尽，但西太平洋 2000 至 4000 米层却比中太平洋出现异常盈余。该研究用流速与氧再分析证明，菲律宾海与加罗林海盆的地形约束形成氧供给的垂直通道：2000 至 4000 米间垂直平流主导氧供给，4000 米以下水平平流占主导，构成翻转环流双支结构的独特生物地球化学指纹。这台“地形泵”把深渊入流转化为 2.80±1.55 Sv 的向上输运，助力翻转环流闭合；气候驱动的翻转减弱可能扼制该垂直泵，加速深太平洋内部的脱氧。（Geophysical Research Letters，2026-11-28）', 'badge': '[论文]', 'date': '2026-11-28', 'source': 'Geophysical Research Letters', 'title': '西太平洋地形约束形成深海氧输送的垂直通道：“地形泵”向上输运 2.80±1.55 Sv，助力太平洋经向翻转环流闭合', 'url': 'https://doi.org/10.1029/2026gl125195'}, {'abstract': '海洋冷事件是极端持续的海洋低温事件，可扰动海洋环境动力。该研究首次用高分辨率区域耦合气候模式分析地中海 1980 至 2014 年历史与 2015 至 2100 年未来（高排放 SSP5-8.5 情景、升温 1 至 4 度）的海洋冷事件季节特征与驱动：历史上除冬季以平流为主外，大气强迫主导多数季节的冷事件，混合驱动沿岸与局地夏季事件。相对固定历史基线，到升温 2 度时未来冷事件发生频次最多下降 87%、持续时间最多缩短 50%、强度最多增加 19%，事件日益局限于北地中海，到升温 3 度时冬春季基本消失；相对滑动基线，到升温 4 度时未来冷事件最多长 23%、强 11%。（Ocean Science，2026-12-01）', 'badge': '[论文]', 'date': '2026-12-01', 'source': 'Ocean Science', 'title': '地中海海洋冷事件的历史与未来：固定基线下到升温 2 度时发生频次最多下降 87%，事件向北地中海收缩', 'url': 'https://doi.org/10.5194/os-22-3937-2026'}, {'abstract': '近惯性波逆湾流传播时更易遇到临界层，破碎并沉积动量。该研究用一条 200 千米横穿湾流的高分辨率流速、CTD 与微结构湍流断面做观测个例，并用射线追踪探索不同起始频率与振幅下近惯性波与湾流相互作用的参数空间：假设每条射线完全逆流传播、其纬向拟动量的垂直与跨流分量在通过临界层期间完全发散，估计近惯性波拖曳上限。射线追踪预测的拖曳量级范围与湾流其他拖曳源（如局地地形形阻与风应力）相当，观测到的波在 1000 米深度可使局地流速降低 0.033 米/秒（约 7%），对应 0.03 牛/平方米的拖曳。（Journal of Physical Oceanography，2026-12-01）', 'badge': '[论文]', 'date': '2026-12-01', 'source': 'Journal of Physical Oceanography', 'title': '近惯性波在湾流中的拖曳：200 千米横断面观测与射线追踪估计拖曳可达 0.03 牛/平方米', 'url': 'https://doi.org/10.1175/jpo-d-26-0142.1'}], 'title': '八、海洋数据中心'}, {'en': 'Tools and Code Resources', 'items': [{'abstract': 'OceanStream 把来自船舶、无人水面艇与系泊的原始海洋学数据转为分析就绪数据集：Saildrone CSV、R2R 航次档案、NMEA 日志、SeaBird CTD 的 .hex 文件及 CMEMS、EMODnet 等来源的 CSV 转为按经纬度分区的 GeoParquet，附 STAC 元数据、轨迹 PMTiles 与 COG 热图；Simrad EK60/EK80 回声测深仪 .raw 文件转为 EchoData Zarr 存储并生成 Sv、去噪 Sv 与回声图；多波束 .all 文件转为逐日测深 Parquet 与水深/反向散射 COG 网格；ADCP .raw 文件转为集合平均流速剖面的 NetCDF。1.0.0rc4 于 12 月 8 日发布至 PyPI，支持 Python 3.11 至 3.13。（PyPI，2026-12-08）', 'badge': '[工具]', 'date': '2026-12-08', 'source': 'PyPI', 'title': 'OceanStream 1.0.0rc4：把船舶、无人艇、系泊与回声测深仪原始数据转为分析就绪数据集的 Python 工具', 'url': 'https://pypi.org/project/oceanstream/1.0.0rc4/'}, {'abstract': 'OpenDrift 是用于海洋漂移模拟的开源框架。v1.14.13 于 12 月 1 日发布：新增 drift:wind_drift_angle 配置项，可按给定角度（顺时针为正）旋转风致漂移，默认值为 0；新增 intermediate_simulation 参数（默认关闭）；新增 Tobis 模块；修复 OpenOil 中质量流量参数被覆盖的缺陷；OpenDrift 图形界面窗口高度现可自适应垂直屏幕；依赖更新为 cartopy 不低于 0.26 等版本。（OpenDrift，2026-12-01）', 'badge': '[工具]', 'date': '2026-12-01', 'source': 'OpenDrift', 'title': 'OpenDrift v1.14.13：海洋漂移模拟框架更新，新增风致漂移角配置与 Tobis 模块', 'url': 'https://github.com/OpenDrift/opendrift/releases/tag/v1.14.13'}, {'abstract': '水下自主导航因传感能力有限、难以构建准确地图而充满挑战。DUViN 用知识迁移的深度特征实现基于视觉的端到端 4 自由度运动控制，引导航行器避障并相对地形保持安全且感知友好的高度，无需预建地图。针对大规模水下导航数据集难采集的问题，训练分两阶段：先在仿真清晰图像数据集上用预训练深度特征提取器训练扩散视觉导航策略，再在水下深度估计任务上重训提取器并接入已训策略，实现从仿真到水下的域迁移。仿真与室内水池实验验证了该方法的有效性与 sim-to-real 迁移能力。（IEEE Transactions on Robotics，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'IEEE Transactions on Robotics', 'title': 'DUViN：基于扩散的水下视觉导航，用知识迁移的深度特征实现无地图水下航行器端到端 4 自由度运动控制', 'url': 'https://doi.org/10.1109/tro.2026.3758952'}, {'abstract': 'ROLLER 是用前视声呐做 3D 同步定位与建图（SLAM）的准确高效方法，引入主动滚动重建策略（类似层析成像）从二维前视声呐图像恢复散射体仰角：用受控滚动运动生成互补的仰角弧约束，补偿每次扫描中的车辆残余运动，用投影角多样性过滤弱约束体素，并提取伪前视子图用于配准纠正漂移。子图并入位姿图与 TSDF 地图做在线 SLAM。在仿真、有真值的水池与户外 flooded 采石场评估中，与水下运动捕捉系统与视觉运动恢复结构得到的参考轨迹与地图相比，该方法有效纠正惯性导航系统漂移，轨迹误差对齐后至多 11 厘米、绝对误差低于 0.6 米。（IEEE Transactions on Robotics，2026-12-04）', 'badge': '[论文]', 'date': '2026-12-04', 'source': 'IEEE Transactions on Robotics', 'title': 'ROLLER：用水下机器人旋转前视声呐解锁 3D SLAM，轨迹误差对齐后至多 11 厘米', 'url': 'https://doi.org/10.1109/tro.2026.3760662'}], 'title': '九、工具与代码资源'}]



def tr(text, bold=False, link=None):
    # 2026-10-18 修复：加粗与超链接必须放在 text_element_style 里。
    # 旧写法 text_run["style"] / text_run["link"] 均非合法字段，飞书静默忽略不报错，
    # 结果文档无加粗、无超链接（回读 text_element_style 全空）。
    style = {}
    if bold:
        style["bold"] = True
    if link:
        style["link"] = {"url": link}
    element = {"text_run": {"content": text}}
    if style:
        element["text_run"]["text_element_style"] = style
    return element


def paragraph(elements):
    return {"block_type": 2, "text": {"elements": elements, "style": {}}}


def heading(text, level=1):
    prefix = {1: "\u3010", 2: "  >> "}.get(level, "    ")
    suffix = {1: "\u3011", 2: ""}.get(level, "")
    return paragraph([tr(prefix + text + suffix, bold=True)])


def divider():
    return paragraph([tr("\u2500" * 50)])


def item_block(num, title, badge, abstract, source, date, url):
    blocks = []
    badge_text = badge if badge else ""
    title_text = f"{badge_text} {title}" if badge_text else title
    blocks.append(paragraph([tr(f"  {num}. ", bold=True), tr(title_text, bold=True, link=url)]))
    blocks.append(paragraph([tr(abstract)]))
    meta_parts = []
    if source:
        meta_parts.append(f"来源：{source}")
    if date:
        meta_parts.append(f"日期：{date}")
    if url:
        meta_parts.append(f"链接：{url}")
    blocks.append(paragraph([tr(" | ".join(meta_parts), bold=False)]))
    blocks.append(divider())
    return blocks


def section_block(title, en_title, items):
    blocks = []
    blocks.append(heading(title, 1))
    blocks.append(paragraph([tr(en_title, bold=False)]))
    blocks.append(divider())
    for i, item in enumerate(items, 1):
        blocks.extend(item_block(
            i,
            item.get('title', ''),
            item.get('badge', ''),
            item.get('abstract', ''),
            item.get('source', ''),
            item.get('date', ''),
            item.get('url', '')
        ))
    return blocks


def build_blocks():
    blocks = []
    blocks.append(heading(f"海洋AI技术日报 · {datetime.now().strftime('%Y年%m月%d日')}", 1))
    blocks.append(divider())
    for section in SECTIONS:
        blocks.extend(section_block(
            section['title'],
            section.get('en', ''),
            section.get('items', [])
        ))
    return blocks


def find_existing_doc(token, title):
    """在云空间里查找同名文档（分页拉全量 docx 后精确匹配标题）。

    2026-10-18 新增：修复「每次运行都新建文档」导致的堆积问题
    （清理前云盘里已有 137 个日报文档，其中 89 个是同一天重复建的）。
    """
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    files, page_token = [], ""
    while True:
        params = {"page_size": 200}
        if page_token:
            params["page_token"] = page_token
        d = requests.get("https://open.feishu.cn/open-apis/drive/v1/files",
                         headers=headers, params=params, timeout=30).json()
        if d.get("code") != 0:
            print(f"列文件失败，按新建处理: code={d.get('code')} msg={d.get('msg')}")
            return None
        data = d.get("data", {})
        files.extend([f for f in data.get("files", []) if f.get("type") == "docx"])
        if not data.get("has_more"):
            break
        page_token = data.get("next_page_token")
    for f in files:
        if f.get("name") == title:
            return f["token"]
    return None


def clear_doc_children(token, doc_id):
    """清空文档正文（只留页面根块），供同日复用时重写。"""
    headers = {"Authorization": f"Bearer {token}",
               "Content-Type": "application/json; charset=utf-8"}
    # 先数一下现有子块数量
    items, page_token = [], ""
    while True:
        params = {"page_size": 500}
        if page_token:
            params["page_token"] = page_token
        d = requests.get(f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks",
                         headers=headers, params=params, timeout=30).json()
        if d.get("code") != 0:
            return False
        data = d.get("data", {})
        items.extend(data.get("items", []))
        if not data.get("has_more"):
            break
        page_token = data.get("next_page_token")
    root = next((b for b in items if b.get("block_type") == 1), None)
    n_children = len(root.get("children") or []) if root else 0
    if n_children == 0:
        return True
    r = requests.delete(
        f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children/batch_delete",
        headers=headers, json={"start_index": 0, "end_index": n_children}, timeout=30)
    body = r.json()
    if r.status_code != 200 or body.get("code") != 0:
        print(f"清空旧内容失败: HTTP {r.status_code} code={body.get('code')} {body.get('msg')}")
        return False
    print(f"已清空旧内容 {n_children} 块")
    return True


def create_document_and_write(tenant_access_token):
    """同日已有文档则复用（清空重写），否则新建。避免文档堆积。"""
    title = f"海洋AI技术日报 {datetime.now().strftime('%Y-%m-%d')}"
    existing = find_existing_doc(tenant_access_token, title)
    if existing:
        print(f"复用当天已有文档: {existing}")
        if clear_doc_children(tenant_access_token, existing):
            return existing
        print("复用失败，改走新建")
    url = "https://open.feishu.cn/open-apis/docx/v1/documents"
    payload = {"title": title}
    headers = {
        "Authorization": f"Bearer {tenant_access_token}",
        "Content-Type": "application/json"
    }
    resp = requests.post(url, headers=headers, json=payload)
    resp.raise_for_status()
    doc_id = resp.json()["data"]["document"]["document_id"]
    print(f"文档创建成功: {doc_id}")
    return doc_id


def write_blocks_to_doc(token, doc_id, blocks, max_retries=3, batch_size=30):
    """分批写入内容块到飞书文档"""
    # 2026-10-18 修复：写入端点漏了 /{block_id}/children。
    # 错误写法 POST .../documents/{doc_id}/blocks            -> 404
    # 正确写法 POST .../documents/{doc_id}/blocks/{doc_id}/children
    # （doc_id 即页面根块 block_id，用 children 追加到文档末尾）
    base_url = f"https://open.feishu.cn/open-apis/docx/v1/documents/{doc_id}/blocks/{doc_id}/children"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # 分批处理
    total_batches = (len(blocks) + batch_size - 1) // batch_size
    for batch_idx in range(total_batches):
        batch_start = batch_idx * batch_size
        batch_end = min((batch_idx + 1) * batch_size, len(blocks))
        batch_blocks = blocks[batch_start:batch_end]
        
        for attempt in range(max_retries):
            try:
                payload = {
                    "children": batch_blocks
                }
                resp = requests.post(base_url, headers=headers, json=payload)
                resp.raise_for_status()
                # 2026-10-18 补强：HTTP 200 不代表业务成功，必须校验 code
                body = resp.json()
                if body.get("code") != 0:
                    raise RuntimeError(f"Feishu API 业务错误 code={body.get('code')} msg={body.get('msg')}")
                print(f"Batch {batch_idx + 1}/{total_batches}: blocks {batch_start}-{batch_end-1} written successfully")
                break
            except (requests.exceptions.RequestException, RuntimeError) as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    print(f"Batch {batch_idx + 1} attempt {attempt + 1} failed: {e}. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    print(f"Batch {batch_idx + 1} failed after {max_retries} attempts: {e}")
                    raise
    print(f"All {len(blocks)} blocks written to document {doc_id}")


def main():
    resp = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal", json={
        "app_id": APP_ID,
        "app_secret": APP_SECRET
    })
    resp.raise_for_status()
    token = resp.json()["tenant_access_token"]

    doc_id = create_document_and_write(token)
    blocks = build_blocks()
    write_blocks_to_doc(token, doc_id, blocks)

    doc_url = f"https://{TENANT_DOMAIN}/docx/{doc_id}"
    print(f"Document URL: {doc_url}")
    # 2026-10-18 修复：run_daily_report.py 依赖「stdout 含 SUCCESS」+「feishu_doc_url.txt」
    # 两个信号，旧版均未输出，导致上层永远判定文档链路失败。
    with open("feishu_doc_url.txt", "w", encoding="utf-8") as f:
        f.write(doc_url)
    print("SUCCESS Feishu document written.")


if __name__ == "__main__":
    main()
