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
SECTIONS = [{'title': '一、海洋人工智能', 'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'title': 'SST-STCM：尺度感知时间耦合模型在统一时间框架内解耦大、小尺度海表温度演变', 'badge': '[论文]', 'abstract': '海表温度演变同时受平流与热守恒约束的大尺度物理过程、以及未分辨动力造成的小尺度随机扰动影响，单尺度建模难以在统一时间框架内兼顾大尺度物理一致性与小尺度变化的表征精度。该文受混合层热收支方程启发，提出尺度感知的时空建模框架，在同一时间架构内解耦并协调大尺度与小尺度的 SST 演变。（IEEE TGRS，2026-11-27）', 'source': 'IEEE TGRS', 'url': 'https://doi.org/10.1109/tgrs.2026.3757905', 'date': '2026-11-27'}, {'title': 'CG-IceNet：冻结视觉大模型 + CrossGateLoRA 融合 SAR/ERA5/AMSR2 做边界感知海冰分割并给出基准数据集', 'badge': '[论文]', 'abstract': '边缘冰区里风浪扰动下的开阔水面与海冰后向散射相近，仅靠 SAR 难以准确分割。该文提出参数高效的多源融合框架 CG-IceNet，联合 Sentinel-1A SAR 影像、ERA5 气象数据与 AMSR2 海冰密集度产品，以冻结的视觉基础模型为骨干；CrossGateLoRA 建模 SAR 与 ERA5 特征间的低秩交互，并用 AMSR2 密集度引导空间门控，在不确定区域强化环境补偿、在致密冰区限制扰动，另设计边界感知联合损失。（IEEE JSTARS，2026-11-24）', 'source': 'IEEE JSTARS', 'url': 'https://doi.org/10.1109/jstars.2026.3757047', 'date': '2026-11-24'}, {'title': 'C2MT-HRFuseNet：云条件多模态多任务网络在 1 km 网格上联合反演泛北极夏季海冰类型、密集度与融池比例', 'badge': '[论文]', 'abstract': '夏季北极海冰类型、密集度与融池比例的联合制图受云污染与融冰期类型歧义制约。该文把风云三号 D 星 MERSI-II 光学观测与 7 天 MWRI 亮温序列结合，由云况引导跨模态残差融合与冰类型判定，并用地理与季节信息支撑统一 1 km 网格上的联合预测。2024 年 8 个日期的泛北极评估给出总体精度 86.96%、mIoU 70.94%，mIoU 超过全部 6 个基线，较最强对照 U-Net-R34 高 3.81 个百分点。（IEEE JSTARS，2026-11-23）', 'source': 'IEEE JSTARS', 'url': 'https://doi.org/10.1109/jstars.2026.3756564', 'date': '2026-11-23'}, {'title': 'Sentinel-1 InSAR 相干性 + 深度学习：用 80,589 样本做泛北极固定冰范围自动制图', 'badge': '[论文]', 'abstract': 'InSAR 相干性可区分重复过境间相对静止的海冰，但基于该观测的高分辨率泛北极固定冰制图仍有限。该文构建决策级多时相框架，把 Sentinel-1 InSAR 相干性与深度学习语义分割结合，并建立覆盖 9 个北极区域、80,589 个样本的多区域多年数据集；训练与测试按地理不重叠区域划分以避免数据泄漏，多时相相干结果独立分割后以像元级并集融合，减少短期冰运动与局地变化造成的漏分。（IEEE JSTARS，2026-11-18）', 'source': 'IEEE JSTARS', 'url': 'https://doi.org/10.1109/jstars.2026.3755084', 'date': '2026-11-18'}, {'title': '把 GraphCast 改造成纯海洋模拟器：马氏距离损失显式考虑变量相关，中期预报技巧优于均方误差', 'badge': '[论文]', 'abstract': '该文把 GraphCast 架构改造为仅面向海洋的模拟器，由给定的大气条件驱动做中期预报，训练数据为 NOAA 的 UFS-Replay；采用 24 小时步长、单一初始条件，且不使用自回归训练。研究进一步用马氏距离作为损失函数，显式考虑目标变量倾向之间的相关性，相比均方误差损失提升了预报技巧；对预报场的空间相关分析显示，该相关性感知损失起到统计约束作用。（Geophysical Research Letters，2026-11-25）', 'source': 'Geophysical Research Letters', 'url': 'https://doi.org/10.1029/2026gl125225', 'date': '2026-11-25'}]}, {'title': '二、海洋数字孪生', 'en': 'Ocean Digital Twin', 'items': [{'title': '海洋工程世界模型综述：梳理 JEPA / AdaJEPA 与模型预测控制，点明基准、不确定性校准与安全自适应缺口', 'badge': '[论文]', 'abstract': '海洋机器人面临部分可观测、非平稳动力与稀疏通信，世界模型通过学习紧凑的预测状态支持规划。该综述给出面向海洋工程的世界模型功能分类，重点讨论联合嵌入预测架构（JEPA）与 AdaJEPA 在模型预测控制中的测试时自适应，并把它们对应到导航、自适应采样、数字孪生与生物多样性监测，同时明确区分已实证的能力与前瞻性应用；指出的缺口包括基准、不确定性校准与安全自适应，并提出以仿真与现场任务验证的物理信息、部署自适应研究议程。（arXiv，2026-11-21）', 'source': 'arXiv', 'url': 'https://doi.org/10.48550/arxiv.2611.28978', 'date': '2026-11-21'}, {'title': '海洋数字孪生用作海洋素养工具的机会与风险：技术复杂度与非技术用户需求的错配需靠共同设计化解', 'badge': '[论文]', 'abstract': '海洋数字孪生因交互能力与跨学科数据整合，被视为提升海洋素养的潜在工具，但也容易被误用或误读，反而妨碍用户成为负责任的海洋守护者。该文评估数字孪生能否作为有效的情感学习工具（作用于感受、态度、价值与动机，而非仅增加知识），特别关注技术复杂度与非技术终端用户需求之间的错配，强调应联合人机交互、信息设计等领域专家，面向明确用户群体共同设计。（Sustainable Futures，2026-11-25）', 'source': 'Sustainable Futures', 'url': 'https://doi.org/10.1016/j.sftr.2026.102298', 'date': '2026-11-25'}, {'title': '全球海龟热点与冷点汇总评估的数字孪生附录库开放：11 组附录、约 7.1 GB，逐目录附 ISO 元数据', 'badge': '[数据]', 'abstract': '该归档是《以数字孪生、开放数据、GIS 与机器学习集成开展全球海龟热点与冷点首次汇总评估》的附录数据库，由南安普顿大学与阿拉斯加大学费尔班克斯分校的研究者编辑，含 A 至 K 共 11 个压缩包、合计约 7.1 GB，每个文件夹提供 ISO 兼容元数据，并标注 Python 与 R 为所用编程语言。内容定位为全球机器学习集成保护分析的可复用附录资料，不含论文正文。（Zenodo，2026-11-28）', 'source': 'Zenodo', 'url': 'https://doi.org/10.5281/zenodo.24625825', 'date': '2026-11-28'}]}, {'title': '三、海洋可视化', 'en': 'Ocean Data Visualization', 'items': [{'title': 'OceanXL：分块划分 + 自适应剪枝把 3D Gaussian Splatting 扩展到大规模水下三维重建', 'badge': '[论文]', 'abstract': '大规模水下三维重建对海洋探索、生态监测与海底设施巡检都很关键，但受光衰减、散射与采集覆盖有限制约；3D Gaussian Splatting 虽能高质量实时渲染，在大范围水下场景仍面临显存占用高、优化效率低的问题。该文提出 OceanXL，以分治策略结合分块划分与自适应剪枝，构建快速且可扩展的水下重建框架。（SIGGRAPH Asia 2026 Conference Papers，2026-11-30）', 'source': 'SIGGRAPH Asia 2026', 'url': 'https://doi.org/10.1145/3829340.3842316', 'date': '2026-11-30'}, {'title': '3D ICE v0.4.1：浏览器端冰冻圈探索器新增海底水团、44 万余条海洋剖面与接地线可视化', 'badge': '[工具]', 'abstract': '3D ICE 是面向南极与格陵兰的浏览器端交互式冰冻圈探索器。v0.4.1 新增 ISMIP6 至 2300 年投影示例、报告图件脚本、观测海洋图层、接地线、格陵兰出口流域与科普版/专业版切换。海洋部分引入 OCEAN ICE 汇编：海底最低 150 米水团的保守温度或绝对盐度（约 81.9 万条船测、Argo 与海豹剖面，1972–2023），以及 1970–2025 年 442,829 条 CTD/Argo/海豹剖面按年份回放的点位图，点击可读取温盐垂向曲线。（Zenodo，2026-11-24）', 'source': 'Zenodo / 3D ICE', 'url': 'https://doi.org/10.5281/zenodo.24515887', 'date': '2026-11-24'}, {'title': 'GCOOS 上线 OceansMap：把数百个海洋与沿岸传感器汇入单一交互地图，对公众免费开放', 'badge': '[工具]', 'abstract': '美国墨西哥湾沿岸海洋观测系统（GCOOS）与 Tetra Tech 合作上线 OceansMap，把数百个浮标、潜标、自主航行器与卫星传感器的数据汇入单一地图供分析、建模与可视化。平台提供可定制图层、时间序列图、观测与预报模式对比、点位收藏、图件生成与选定数据下载；Share 工具可生成带视图设置的唯一链接供协作。飓风季可把预报海流与活跃风暴路径叠加，比较多个数据层并逐预报时段推进。平台对所有用户免费开放，于 11 月上旬 GCOOS 秋季成员会议期间上线，11 月 18 日发布公告。（GCOOS，2026-11-18）', 'source': 'GCOOS', 'url': 'https://gcoos.org/announcing-oceansmap/', 'date': '2026-11-18'}]}, {'title': '四、海洋数据质量', 'en': 'Ocean Data Quality', 'items': [{'title': 'ORCA ML：随机森林复现专家质量标记，业务化支撑 CORA 2026 主发布约 2,550 万条温盐剖面的延迟模式质控', 'badge': '[论文]', 'abstract': '全球海洋观测系统每年采集数以百万计的温盐剖面，延迟模式质控需海洋学家逐条复核自动标记，人力密集。ORCA ML 用随机森林复现专家给出的质量标记，针对 Copernicus CORA 原位数据集，按温度与盐度分别以 14 个工程特征训练，特征概括剖面的气候态、物理、垂向结构与时空特性。模型已业务化用于 CORA 2026 主发布的延迟模式质控（1950–2025，约 1,450 万条温度与 1,100 万条盐度剖面）。（Frontiers in Marine Science，2026-11-27）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.1987780', 'date': '2026-11-27'}, {'title': 'DCC–海洋双目标交叉定标：以 Terra/MODIS 为参考校准 FY-4A/AGRI 热红外波段，补齐低亮温端参考', 'badge': '[论文]', 'abstract': '针对低亮温条件下缺乏有效辐射参考、单目标定标亮温覆盖有限的问题，该文提出由深对流云（DCC）与海洋目标共同约束的热红外交叉定标方法：以 Terra/MODIS 第 31、32 波段为参考定标 FY-4A/AGRI 第 12、13 波段，DCC 用于低亮温端、晴空海洋提供暖亮温端约束。DCC 发射率谱由 IASI 高光谱观测反演，并按目标类型与波段结合发射率、ERA5 大气廓线、MODTRAN 模拟及传感器光谱响应计算光谱带调整因子，以校正两台传感器的光谱响应差异。（IEEE TGRS，2026-11-23）', 'source': 'IEEE TGRS', 'url': 'https://doi.org/10.1109/tgrs.2026.3756284', 'date': '2026-11-23'}, {'title': 'GOCI-II 首个白天云掩膜算法：联合可见光/近红外与 AMI 短波红外，用 CALIPSO 评估厚云与薄云识别', 'badge': '[论文]', 'abstract': '静止海洋水色成像仪 GOCI-II 目前没有官方云掩膜产品，而云掩膜是区分晴空与有云像元的前提。该文提出白天云检测算法，联合 GOCI-II 0.51 与 0.865 微米反射率以及先进气象成像仪（AMI）1.38、1.61 微米短波红外观测，并以 CALIPSO 垂直特征掩膜数据评估。厚云由 0.865 微米反射率与归一化差异水体指数的关系识别，薄云用 AMI 两波段的经验阈值检测；为减少陆地上空云量高估，另引入归一化差异雪指数。（IEEE TGRS，2026-11-25）', 'source': 'IEEE TGRS', 'url': 'https://doi.org/10.1109/tgrs.2026.3757283', 'date': '2026-11-25'}, {'title': '19 世纪以来的 Nansen 采水器温度剖面：三步质控把海洋热含量序列向前延伸', 'badge': '[数据]', 'abstract': '海洋热含量估计依赖次表层温度观测，而观测的数量、质量与精度随观测技术演进而变化。现有全球序列多起于 1950 年代国际地球物理年，但此前已积累可观的次表层温度资料。该研究对 Nansen 采水器温度剖面做三步质量控制，重点处理 1970 年以前时段，包含温度观测的自动与人工检查以及温度记录本身的质量控制，用以把海气系统变化的认识向更早时期延伸。（Earth System Science Data，2026-11-23）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-8693-2026', 'date': '2026-11-23'}]}, {'title': '五、海洋数据处理', 'en': 'Ocean Data Processing', 'items': [{'title': 'SeaMTSR：混合 Mamba-Transformer 做多变量全球海表数据超分辨率，补齐海洋变量专门模型缺口', 'badge': '[论文]', 'abstract': '全球变暖与极端天气频发，使海表温度、盐度、纬向与经向海流等变量的高分辨率监测需求上升；但既有深度学习超分辨率方法多面向自然图像、遥感影像或医学影像，针对海洋变量的研究有限。该文系统评估 CNN、Transformer 与 Mamba 类主流架构，提出混合 Mamba-Transformer 框架 SeaMTSR，用于多变量全球海表数据的超分辨率重建。（IEEE TGRS，2026-11-23）', 'source': 'IEEE TGRS', 'url': 'https://doi.org/10.1109/tgrs.2026.3756067', 'date': '2026-11-23'}, {'title': '从 C 波段迁移到 L 波段：ALOS-2 冬季高分辨率海冰密集度反演 mIoU 由 0.604 提升至 0.685', 'badge': '[论文]', 'abstract': '星载 SAR 是高分辨率海冰制图的重要工具，但既有深度学习冰/水分离方法多集中于 C 波段，近期与即将发射的 L 波段系统值得单独评估。该研究把已有 C 波段模型迁移初始化 L 波段模型，以海冰密集度估计为目标，与随机初始化训练的 L 波段基线相比，mIoU 从 0.604 提升到 0.685，验证了跨 SAR 频段知识迁移的价值，并与独立光学反演的密集度数据集作了比对。（IEEE GRSL，2026-11-16）', 'source': 'IEEE GRSL', 'url': 'https://doi.org/10.1109/lgrs.2026.3754286', 'date': '2026-11-16'}, {'title': '全球海洋放射性碳数据集（1700–2024）：68,543 条 Δ14C 观测，船测瓶样与生物碳酸盐双流互补', 'badge': '[数据]', 'abstract': '海洋 Δ14C 是年代际至世纪尺度环流、通风与碳循环交换的关键示踪物。该数据集汇编 1700–2024 年全球海洋 Δ14C 观测 68,543 条，来自两条互补来源：1955–2024 年船测溶解无机碳瓶样 58,216 条，以及 1700–2020 年珊瑚、双壳类、腹足类与硬海绵等生物碳酸盐 10,327 条。船测部分在 GLODAP 基础上补充额外水文航次与 68 篇同行评议研究；碳酸盐记录提供单点时间分辨观测，把覆盖延伸到直接测量之前的历史时期以及近岸、热带与较深生境。（Earth System Science Data，2026-11-26）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-8949-2026', 'date': '2026-11-26'}, {'title': '重力异常测深反演：空间域/频率域/物理改正域 21 维特征 + 随机森林替代线性传递函数', 'badge': '[论文]', 'abstract': '基于卫星测高重力异常反演水深是大尺度海底地形建模的关键手段，但常规方法依赖线性传递函数假设或先验约束，在地形复杂区易受噪声、延拓深度与尺度失配影响，反演精度与稳定性受限。该文提出多域特征融合的随机森林反演方法：从重力异常的空间域、频率域与物理改正域构造 21 维特征向量，用随机森林建立到水深高程的非线性映射，以规避线性假设带来的误差放大。（Research Square 预印本，2026-11-24）', 'source': 'Research Square', 'url': 'https://doi.org/10.21203/rs.3.rs-11726025/v1', 'date': '2026-11-24'}, {'title': '跳过反演直接同化 AMSR2 亮温：用辐射传输模型更新北极海冰–海洋耦合模式场', 'badge': '[论文]', 'abstract': '业务海洋预报系统通常同化由卫星亮温反演得到的海冰密集度，但有界变量违反同化中常用的高斯假设，不同反演算法在边缘冰区还会引入不一致，且亮温所带的海冰年龄信息在密集度产品中丢失。该研究在冬季个例中，把 AMSR2 一级亮温直接同化进北极海冰–海洋耦合数值模式；因亮温不是模式变量，引入辐射传输模型并采用四种有效发射率参数化方案。（EGUsphere 预印本，2026-11-16）', 'source': 'EGUsphere', 'url': 'https://doi.org/10.5194/egusphere-2026-6669', 'date': '2026-11-16'}]}, {'title': '六、数据管理与共享', 'en': 'Data Management & Sharing', 'items': [{'title': 'FAIR 海洋 eDNA 数据出版工作流：序列、出现记录与补充文件分属多仓储，完整发表需跨平台建立可靠关联', 'badge': '[论文]', 'abstract': '海洋环境 DNA 日益融入生物多样性监测，产生从采样、实验室处理、生物信息学直到衍生生物多样性观测的互连数据产品，但没有任何单一仓储能容纳全部环节：序列数据通常存于 SRA 或 ENA，衍生出现记录存于 OBIS 或 GBIF，补充文件放在机构或通用仓储。完整发表一项研究因此需向多个平台提交，并在成果之间建立可靠链接；该文梳理这一出版工作流面临的挑战与可用的标准、工具支持。（Biodiversity Information Science and Standards，2026-11-27）', 'source': 'Biodiversity Information Science and Standards', 'url': 'https://doi.org/10.3897/biss.10.221856', 'date': '2026-11-27'}, {'title': '欧洲海洋公民科学的数据管护缺口：117 个倡议调查显示采集能力扩张、治理实践仍碎片化', 'badge': '[报告]', 'abstract': '欧洲海洋与沿岸公民科学项目正产生越来越多的环境数据，支撑生物多样性监测、海洋污染评估、生境制图与更广泛的海洋观测，移动应用、传感器、GPS 与图像上报等数字工具降低了参与门槛。基于 CS-MACH1 项目对 117 个倡议的全欧调查与 10 次深度访谈，该文考察这些数据当前如何采集、管理、验证与共享，指出明显失衡：采集能力快速扩张，而数据管护实践在各倡议间仍碎片化、水平不一。（Memorial University Research Repository，2026-11-25）', 'source': 'Memorial University Research Repository', 'url': 'https://doi.org/10.48336/d3f8-ky50', 'date': '2026-11-25'}, {'title': 'CalCOFI 综合数据库 v2026.11.18：16 个数据集统一 schema，以带 sha256 目录的版本化 Parquet 发布', 'badge': '[数据]', 'abstract': 'CalCOFI 综合数据库把该计划的 16 个数据集（采水瓶、CTD、溶解无机碳、走航气象、鱼卵仔鱼、CUFES 鱼卵、浮游动物、磷虾、叶状幼体、浮游植物、微微型浮游生物、中层鱼类、海鸟与海洋哺乳动物、邓杰内斯蟹大眼幼体等）整合进统一 schema，以版本化 Parquet 形式发布在 Google Cloud Storage。该 Zenodo 记录归档发布标签对应的流水线仓库、catalog.json（逐对象路径、大小与 sha256）、metadata.json 与发布说明，Parquet 对象本身存于 GCS 并可通过目录核验；数据库采用 CC BY 4.0，流水线代码为 MIT。10-05 期已报道该数据库 v2026.10.01 首个可引用版本，本条为 v2026.11.18 的版本化增量发布。（Zenodo / Scripps / NOAA Fisheries，2026-11-19）', 'source': 'Zenodo / CalCOFI', 'url': 'https://doi.org/10.5281/zenodo.24358383', 'date': '2026-11-19'}, {'title': '青岛海洋数据资产化后续：词元团体标准与「词元模盒」发布，海洋牧场建成 9 个高质量数据集与 3 个行业大模型', 'badge': '[要闻]', 'abstract': '青岛日报 11 月 18 日报道 11-04 期已报的部市共建海洋大数据应用中心揭牌之后的资产化新增进展：发布《基于词元的数据资产价值评价方法》团体标准与配套「词元模盒」设备，为海洋数据资产的价值评估提供可操作方法；海洋牧场方向建成 9 个高质量数据集与 3 个海洋人工智能大模型，相关项目获 2026 年「数据要素×」大赛现代农业赛道全国一等奖。去重说明：中心揭牌、「海数通」上线、700 余项目录与首批 4 个场景已在 11-04 期报道，全国首个海洋 Token 工厂已在 09-20、10-05 期报道，本条仅记录上述标准与数据集/模型等新增成果，不复述揭牌与目录事实。（青岛日报 / 齐鲁网，2026-11-18）', 'source': '青岛日报 / 齐鲁网', 'url': 'https://news.iqilu.com/shandong/shandonggedi/20261118/5962538.shtml', 'date': '2026-11-18'}]}, {'title': '七、开放航次与科考', 'en': 'Open Cruises & Oceanographic Expeditions', 'items': [{'title': '全海深水下滑翔机作移动水声中继：菲律宾海沟海试跑通深渊海底实验站上下行链路', 'badge': '[论文]', 'abstract': '为深渊海底实验站建立稳定、近实时的通信中继仍是待解技术难题。该文提出由实验站、全海深水下滑翔机、卫星与岸站组成的中继架构，滑翔机作为移动水声中继平台，并设计直线与螺旋运动轨迹形成闭环运行机制。为验证架构有效性，在菲律宾海沟海域开展了一系列联合海试，结果表明该架构可同时完成上行数据传输与下行指令下达，并做了对比研究。（Ships and Offshore Structures，2026-11-26）', 'source': 'Ships and Offshore Structures', 'url': 'https://doi.org/10.1080/17445302.2026.2768889', 'date': '2026-11-26'}, {'title': 'R/V Ángeles Alvariño 2024 年船载气象数据集：1 分钟分辨率、逐值 SeaDataNet L20 质量标记后按 MEDAR/MEDATLAS 开放', 'badge': '[数据]', 'abstract': '该数据集收录西班牙科考船 Ángeles Alvariño（ICES 平台代码 29AJ）2024 年全年以 1 分钟分辨率采集、经质量控制的船载海洋气象观测，变量含气压、气温、相对湿度与太阳辐射，覆盖伊比利亚半岛与加那利群岛水域的开阔航段与靠港时段。原始数据送西班牙海洋研究所 IEO-CSIC 数据中心/国家海洋数据中心做延迟模式处理与长期归档；质控按 SeaDataNet 标准半自动完成，含格式与语法核验、区域与全球范围/尖峰/梯度检查、专家图形复核，逐值赋予 L20 词表质量标记，最终按 MEDAR/MEDATLAS ASCII 规范格式化并遵循 FAIR 原则开放。与 11-24 期已报的该船 2025 年数据集（DOI 10.17882/121534）属同一船、同批发布的不同年份独立数据集，本条为 2024 年卷（DOI 10.17882/121533），并非重复收录。（SEANOE，2026-11-20）', 'source': 'SEANOE', 'url': 'https://doi.org/10.17882/121533', 'date': '2026-11-20'}, {'title': 'ICES WGFAST 2026 工作组报告：25 国 119 人参会，渔业声学转向可扩展、自动化与 FAIR 的数据生态', 'badge': '[报告]', 'abstract': '国际海洋考察理事会（ICES）渔业声学、科学与技术工作组（WGFAST）2026 年会议报告显示：来自 25 国的 119 人注册，其中 83 人在荷兰瓦赫宁恩现场参会（20 国）、36 人远程参会（14 国）；五天会期设三个报告场次与一场海报场次，共 31 篇声学数据处理/新方法与自动化报告、20 篇目标声学特性报告、20 篇新技术与新发现报告及 6 张海报。报告指出渔业声学正快速转向可扩展、自动化、可互操作的数据生态，重点涉及大数据处理流水线、开源 FAIR 数据原则与面向声学分类的机器学习。（ICES，2026-11-25）', 'source': 'ICES', 'url': 'https://doi.org/10.17895/ices.pub.35122186', 'date': '2026-11-25'}]}, {'title': '八、海洋数据中心', 'en': 'Ocean Data Centers', 'items': [{'title': 'Stratum 与 Ocean Power Technologies 启动第一阶段合作，评估波浪/风/光供电的海上数据中心资产', 'badge': '[动态]', 'abstract': 'Stratum Holdings（NASDAQ: SRTM）与 Ocean Power Technologies（NYSE American: OPTT）宣布签署协议，启动此前公布的战略合作第一阶段，评估开发由波浪、风能与太阳能等海上可再生能源供电的海上数据中心资产。该 Zenodo 记录归档这一合作公告，目前属规划与可行性评估阶段，尚未披露建成设施或运行数据。（Zenodo，2026-11-27）', 'source': 'Zenodo / OPT', 'url': 'https://doi.org/10.5281/zenodo.24583613', 'date': '2026-11-27'}, {'title': '大海洋生态系统位能异常气候态：1980–2024 逐月层化场并拆分温度与盐度分量', 'badge': '[数据]', 'abstract': '近岸海洋在全球气候调节、生态系统功能与生态系统服务中作用关键，而水体层化与稳定性（以位能异常 φ 量化）控制着近岸动力、混合过程与生态系统功能。该数据集提供逐月气候态的位能异常场，并给出温度分量 φ_T 与盐度分量 φ_S；底层观测取自 EN4.2.2 全球次表层温盐数据集，由 1980–2024 年逐条温度与盐度剖面计算得到，面向大海洋生态系统尺度的层化变化比较。（Zenodo，2026-11-27）', 'source': 'Zenodo', 'url': 'https://doi.org/10.5281/zenodo.24585567', 'date': '2026-11-27'}, {'title': 'CMEMS 北极业务产品首次引入 AI 后处理：深度学习订正海冰密集度数据集上线', 'badge': '[数据]', 'abstract': 'CMEMS 2026 年 11 月产品更新在 Arctic Ocean Physics Analysis and Forecast（ARCTIC_ANALYSISFORECAST_PHY_002_001）中新增一个 AI 订正海冰密集度数据集，单独发布为 cmems_mod_arc_phy_anfc_6km-detided-corrected_P1D-m：TOPAZ5 物理预报系统输出的海冰密集度经深度学习模型后处理，模型预报因子含 TOPAZ5 海冰预报、预报起始前的被动微波观测与 ECMWF 天气模式预报，目标变量为卫星海冰密集度观测。这是该北极业务分析预报产品中首次以深度学习后处理输出独立数据集，对使用海冰密集度做同化或验证的下游流程构成口径变化。去重说明：同一次 11 月产品更新中的 3 km 潮汐产品、11 月 24 日样品开放、CIGAR 全球再分析与碳/酸化数据已分别在 11-04、11-14、11-24 期报道，本条仅记录该发布内此前未报的 AI 订正海冰密集度数据集。（Copernicus Marine Service，2026 年 11 月产品更新，roadmap 页末次更新 11-24）', 'source': 'Copernicus Marine Service', 'url': 'https://marine.copernicus.eu/user-corner/product-roadmap/transition-information?text=ARCTIC_ANALYSISFORECAST_PHY_002_001', 'date': '2026-11-24'}]}, {'title': '九、工具与代码资源', 'en': 'Tools & Code Resources', 'items': [{'title': 'Copernicus Marine Toolbox v2.5.2 发布（PyPI 11-25 / GitHub 同日 tag），官方 release notes 已复核', 'badge': '[工具]', 'abstract': 'Copernicus Marine Toolbox 于 2026-11-25 在 PyPI 发布 2.5.2，GitHub 同日发布 v2.5.2 tag；官方 release notes 将其列为常规版本发布并给出与 v2.5.1 的完整变更对比，文档站的 changelog 页目前仍停留在 2.0.0。该工具是访问 CMEMS 全部产品的官方 CLI 与 Python API，支持时空子集化与批量下载。历史 04-15 / 04-16 期报道过 2.4.0b2 与 2.3.0，本条为按「工具版本须查官方 release notes」口径核实的版本迭代，未据第三方汇总站推断具体变更。（GitHub / PyPI，2026-11-25）', 'source': 'GitHub / PyPI', 'url': 'https://github.com/mercator-ocean/copernicus-marine-toolbox/releases/tag/v2.5.2', 'date': '2026-11-25'}, {'title': 'OmniEarth v1.6.0：开源多模态地球观测数据引擎更新，海洋水色与测高纳入统一发现/下载接口', 'badge': '[开源]', 'abstract': 'OmniEarth 是开源的 Python / Node.js SDK 与 CLI，用于跨全球开放仓储发现、流式读取与下载光学、SAR、高光谱、气象、土壤、高程、土地覆盖、大气痕量气体、火点、海洋水色、卫星测高、降水、水文与夜间灯光等数据。v1.6.0 于 2026-11-25 发布 Zenodo 软件归档并同步 GitHub tag；GitHub releases 显示 11-20 至 11-25 间连续发布 v1.5.1、v1.5.2、v1.5.3 与 v1.6.0。11-24 期已收录 v1.5.1，本条为最新版本增量与官方版本号核实。（Zenodo / GitHub，2026-11-25）', 'source': 'Zenodo / GitHub', 'url': 'https://doi.org/10.5281/zenodo.24527380', 'date': '2026-11-25'}, {'title': 'ProFSea Assets v1.1：运行 ProFSea v3.0 空间化模块所需的海平面变化型式与冰盖指纹数据', 'badge': '[数据]', 'abstract': '该归档收录运行 ProFSea v3.0 空间化模块所需的全部数据，在实例化 Spatial 类时载入，内容含由 CMIP6 相对全球热膨胀导出的局地海平面变化型式（steric_patterns ESMValTool recipe）、GIA 指纹与 GRD 指纹；GRD 指纹较 v1.0 文档新增西南极与东南极冰盖指纹，以及取自 Kopp 等（2023）FACTS 输入数据集的格陵兰冰盖指纹。对应代码仓库为 MetOffice/ProFSea-tool，编程语言 Python，作者来自牛津大学。（Zenodo，2026-11-22）', 'source': 'Zenodo / ProFSea', 'url': 'https://doi.org/10.5281/zenodo.20427060', 'date': '2026-11-22'}, {'title': 'OneOcean：以统一时空海洋环境产品为核心的数据驱动仿真套件与海洋机器人任务基准', 'badge': '[论文]', 'abstract': '海洋机器人仿真常在视觉真实度、高通量实验与依据真实数据的海洋环境真实性之间取舍。OneOcean 提出以统一时空海洋环境产品为核心的数据驱动仿真套件与基准，把水深与数据驱动的流场、潮汐对齐，并可选加载污染场用于清理类评测。在此之上定义任务阶梯：流场下的导航与定点保持、航路点与航线跟随、深度剖面跟踪、区域扫描、管线巡检，以及多智能体编队航行、鱼群保护与巡逻、水面污染定位/围控/清理，支持 2 至 10 台载具。（arXiv，2026-11-25）', 'source': 'arXiv', 'url': 'https://doi.org/10.48550/arxiv.2611.34925', 'date': '2026-11-25'}, {'title': '北印度洋热带气旋集合预报不确定性表征：复现图件的 Python 脚本与衍生表格开放', 'badge': '[开源]', 'abstract': '该归档收录复现《北印度洋热带气旋机器学习与物理集合预报中的不确定性表征》一文图件所需的 Python 脚本与衍生表格，README 逐图列出生成命令。原始 GenCast 与 ECMWF 集合预报数据未包含在内，README 说明下载脚本与数据来源，便于独立复算。（Zenodo，2026-11-27）', 'source': 'Zenodo', 'url': 'https://doi.org/10.5281/zenodo.24573071', 'date': '2026-11-27'}]}]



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
