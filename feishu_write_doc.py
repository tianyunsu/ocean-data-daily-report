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
SECTIONS = [{'title': '一、海洋人工智能', 'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'title': '特权时间信息蒸馏从单帧测高分离平衡与非平衡运动：弱信号相关系数提升逾 0.11', 'badge': '[论文]', 'abstract': '卫星测高观测的海面高度同时包含平衡运动与非平衡运动，分离二者是量化海洋能量收支的关键，但时间采样有限使传统方法难以兼顾。该研究提出特权时间信息蒸馏框架 PTID：多帧 Teacher 在训练时用时间上下文通过辅助注意力分支指导单帧 Student，推理时分支移除、输入仍为单帧。在 LLC4320 一年模拟、西北太平洋 28 个动力差异区的实验中，PTID 对两类运动的精度均高于已有单帧方法，弱平衡运动与弱非平衡运动的 Pearson 相关系数分别提高 0.112 与 0.117；SWOT 式观测噪声会明显削弱分解效果。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-10）', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'url': 'https://doi.org/10.1109/jstars.2026.3762016', 'date': '2026-12-10'}, {'title': '多卫星 U-Net 重建无云高分辨率海温：模拟测试全局误差 0.035°C，优于业务产品', 'badge': '[论文]', 'abstract': '高分辨率海表温度对理解次中尺度海洋动力过程至关重要，但红外辐射计无法穿透云层，观测常有缺口。该研究提出多卫星 U-Net（MUSE），把两天内 8 幅 6 小时间隔的多卫星红外与微波观测融合为无云的 0.02° 海温，用 MITgcm LLC4320 1/48° 模拟的无云海温作训练目标。在模拟留出测试上，8 时次多卫星模型全局重建误差 0.035°C，优于同网络单时次与单卫星配置；在真实卫星数据上，区域重建误差 0.156°C，优于业务高分辨率产品 MUR 0.01°。（Ocean Science，2026-12-11）', 'source': 'Ocean Science', 'url': 'https://doi.org/10.5194/os-22-4033-2026', 'date': '2026-12-11'}, {'title': '单尺度声呐目标检测 SFD-DETR：UATD 数据集 mAP@0.5 达 90.61%，每秒 154 帧', 'badge': '[论文]', 'abstract': '声呐图像目标常尺寸小、边缘模糊，现有检测器在单尺度特征上难以兼顾精度与速度。该研究提出单尺度检测器 SFD-DETR，用多尺度空洞卷积增强感受野、空间增强注意力抑制背景噪声、单尺度自适应分配处理正负样本不平衡。在 UATD 数据集上，该模型 mAP@0.5 达 90.61%、小目标 mAPsmall@0.5 达 51.32%，较 RT-DETR 分别提升 4.99 与 9.16 个百分点，1100 万参数下推理速度 154 帧/秒。（IEEE Geoscience and Remote Sensing Letters，2026-12-09）', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'url': 'https://doi.org/10.1109/lgrs.2026.3761963', 'date': '2026-12-09'}, {'title': '预报海温与海冰边界条件驱动 NeuralGCM：季节降水预报在美国西部与青藏高原优于 SEAS5', 'badge': '[论文]', 'abstract': '季节降水预报对气候风险准备至关重要，混合动力—人工智能大气模式能否从预报演变的边界条件中获益尚待检验。该研究用预报的海表温度与海冰异常叠加于再分析气候态驱动 NeuralGCM，并与持续性强迫及提供边界条件的动力系统 SEAS5 对比。演变强迫较持续性强迫提升了环流与降水技巧；与 SEAS5 相比总体精度相当、不确定性标定更优，冬季美国西部与夏季青藏高原地区的降水技巧局部高于 SEAS5，增益与急流相关变率及背景流偏差有关。（arXiv，2026-12-03）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.06156', 'date': '2026-12-03'}, {'title': '地理与时间双距离优化 pCO2 神经网络加权回归：空间留出检验平均绝对误差较基线低 9.7%', 'badge': '[论文]', 'abstract': '表层海洋二氧化碳分压重建是估算海气碳交换的基础，但观测稀疏且分布不均，局地预测需为可用观测赋予合理权重。该研究在地理—时间神经网络加权回归基础上，把季节周期性与环境相似性纳入距离计算，提出双距离优化模型 DDO-GTNNWR：时间不相似度结合季节相位与流逝时间，空间不相似度结合地理距离与协变量差异，组合系数由目标特征学习。在北太平洋表层 pCO2 观测的空间与随机留出检验中，该模型均方根误差与平均绝对误差均低于全部四个基线，空间留出下平均绝对误差较 GTNNWR 低 9.7%。（arXiv，2026-12-07）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.11400', 'date': '2026-12-07'}]}, {'title': '二、海洋数字孪生', 'en': 'Ocean Digital Twin', 'items': [{'title': 'ACCIBERG：冰山轨迹预报 OpenBerg 与海冰预报 ICECAP 接入数字孪生海洋平台 EDITO', 'badge': '[动态]', 'abstract': 'ACCIBERG 项目在 12 月 8—9 日的最终会议上展示了两项接入数字孪生海洋平台 EDITO 的新应用：OpenBerg 用 OpenDrift 模块与 GPS 浮标数据预报冰山漂移轨迹，曾对 2025 年 9 月标记的朱丽叶冰山做预报；ICECAP 提供基于 TOPAZ5、GLO4ENS 与 SEAS5 的 10 天至 13 个月海冰预报。两项应用均面向北极航运与海上作业的冰情决策，演示数据已在 EDITO 平台上线。（Copernicus Arctic Hub，2026-12-08）', 'source': 'Copernicus Arctic Hub', 'url': 'https://www.arctic.hub.copernicus.eu/news-events/two-new-acciberg-use-cases', 'date': '2026-12-08'}, {'title': 'DTO-WISE 启动：26 方合作共建面向海洋战略框架指令与海洋空间规划的数字孪生海洋应用', 'badge': '[动态]', 'abstract': '欧盟地平线项目 DTO-WISE 于 12 月 1 日启动，旨在把数字孪生海洋从研究原型推向海洋战略框架指令与海洋空间规划的业务应用。项目为期 42 个月、预算约 649 万欧元、26 个合作方，由中东技术大学协调，将开发 DTO4MSFD 与 MSP-Navigator 两项应用，覆盖 4 大海盆的 9 个用例。项目强调与政策制定者、产业界和公民社会共同设计，让数字孪生直接服务于海洋管理决策。（ae4ria，2026-12-11）', 'source': 'ae4ria', 'url': 'https://ae4ria.org/horizon-eu-dto-wise-co-designed-what-if-scenario-applications-for-sustainable-ocean-management/', 'date': '2026-12-11'}, {'title': 'AI 驱动数字孪生赋能智慧港口结构综述：3628 篇文献梳理出感知—决策链与六级成熟度框架（MDPI 集团刊，D 级）', 'badge': '[论文]', 'abstract': '港口日益把多源感知、人工智能、仿真与数字基础设施整合进运行决策支持，但相关文献分散在彼此脱节的研究流中。该综述以感知—验证—融合—同步—预测/优化—解释/治理—行动的感知—决策链组织文献：Scopus 回溯检索得到 3628 条记录，经两轮确定性标题摘要评估筛选出 806 篇候选。研究提出六级感知—决策成熟度框架 S2D-MF（M0–M5），把感知质量与同步同可解释建议、操作员权限、网络安全与不确定性要求连接起来。（Journal of Marine Science and Engineering，2026-11-30）', 'source': 'Journal of Marine Science and Engineering', 'url': 'https://doi.org/10.3390/jmse14232276', 'date': '2026-11-30'}]}, {'title': '三、海洋可视化', 'en': 'Ocean Visualization', 'items': [{'title': 'PRCNN 重力反演南海北部水深：标准差 28.53 m，较传统方法精度提升逾 50%', 'badge': '[论文]', 'abstract': '卫星测高重力反演水深是获取浅海地形的重要手段，但传统方法在复杂海底地形区的精度有限。该研究提出物理约束残差卷积网络 PRCNN，把重力异常与水深的物理关系嵌入网络结构，在南海北部开展反演。结果标准差 28.53 m，较传统解析方法提升 54.97%、较重力地质法提升 23.79%，较 topo_27.1 与 GEBCO_2025 分别提升 31.48% 与 46.99%，且 20 km 以下短波段谱能量更高，细节更丰富。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-09）', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'url': 'https://doi.org/10.1109/jstars.2026.3761410', 'date': '2026-12-09'}, {'title': '摄影测量—经验混合高分辨率卫星测深：南海珊瑚岛礁水深反演均方根误差 0.857 m', 'badge': '[论文]', 'abstract': '卫星测深是珊瑚岛礁等浅水区制图的重要手段，但纯摄影测量法受水体与底质影响、纯经验法依赖现场数据。该研究提出摄影测量—经验混合方法：先用 WorldView-2 立体影像的摄影测量水深作训练样本，再训练经验模型推广到整景。在南海珊瑚岛的验证中，混合方法均方根误差 0.857 m、平均绝对误差 0.553 m，优于纯摄影测量法，且对底质变化更稳健。（IEEE Geoscience and Remote Sensing Letters，2026-12-09）', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'url': 'https://doi.org/10.1109/lgrs.2026.3761986', 'date': '2026-12-09'}, {'title': '舰船目标高精度 SAR 成像：联合三维空间变异相位误差补偿，六项指标优于现有方法', 'badge': '[论文]', 'abstract': '舰船目标高精度 SAR 成像需同时补偿舰船运动引起的四阶时变相位误差与三维空间变异相位误差，现有方法常只处理其一。该研究提出联合方法：先用改进四阶分数阶傅里叶变换估计并补偿时变相位误差，再用三维空间变异表示建模剩余相位误差并做二维聚焦。仿真与实测数据表明，该方法在六项成像质量指标上均优于现有方法，对机动舰船目标的成像更清晰。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-04）', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'url': 'https://doi.org/10.1109/tgrs.2026.3760539', 'date': '2026-12-04'}]}, {'title': '四、海洋数据质量', 'en': 'Ocean Data Quality', 'items': [{'title': 'BGC-Argo+ v1.0：2429 个生物地球化学 Argo 浮标化学量二次质控的全球统一数据集', 'badge': '[数据]', 'abstract': '生物地球化学 Argo 浮标已成为海洋生物地球化学观测的最大单一来源，但浮标寿命常逾 5 年，数据质量随时间漂移，难以提供一致质控的数据。该研究针对氧、硝酸盐与 pH 开发自动与人工离群值检测方法，应用于截至 2025 年 1 月部署的 2429 个生物地球化学 Argo 浮标，建成统一数据集 BGC-Argo+ v1.0，含剖面与格点数据及被剔除离群值的信息。数据通过存档库与 bgc-argo-plus.info 公开，便于直接观测、制图与建模使用。（Earth System Science Data，2026-12-08）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-9429-2026', 'date': '2026-12-08'}, {'title': '深 Argo 揭示西南大西洋深层内潮空间异质性：粗糙深渊地形上振幅增强', 'badge': '[论文]', 'abstract': '深层内潮是深海混合与能量耗散的重要来源，但其空间结构长期缺乏直接观测。该研究利用 Deep Argo 浮标在约 3000–4000 m 停留深度采集的温压数据，首次系统考察西南大西洋深层内潮的空间异质性：由等温面位移的谱方差量化昼与半昼内潮振幅。结果显示深层内潮振幅空间差异显著，粗糙深渊地形上变率增强、平坦海盆区较弱，且与深渊地形复杂度对应更密切，为深层内潮的空间结构与海底地形联系提供了新的实测证据。（Geophysical Research Letters，2026-12-12）', 'source': 'Geophysical Research Letters', 'url': 'https://doi.org/10.1029/2026gl123187', 'date': '2026-12-12'}, {'title': '上层海洋观测不确定性向水下探测性能传播：卫星海温不确定性是主导源（MDPI 集团刊，D 级）', 'badge': '[论文]', 'abstract': '水下探测性能受海洋观测不确定性制约，不确定性经声速剖面反演、声传播预测与声呐性能估计非线性传播，难以定量归因。该研究构建可微端到端框架：贝叶斯深度集成做声速剖面反演、物理约束傅里叶神经算子做声传播、解析声呐方程模块估计探测概率，全部以 PyTorch 2.3 自动微分实现。在南海北部涡旋活跃区、SCSORA 再分析与独立滑翔机观测验证下，卫星海温观测不确定性是探测性能不确定性的主导源，基线先验下 100 Hz–1 kHz 的一阶指数约为 0.44–0.57。（Journal of Marine Science and Engineering，2026-12-04）', 'source': 'Journal of Marine Science and Engineering', 'url': 'https://doi.org/10.3390/jmse14232350', 'date': '2026-12-04'}]}, {'title': '五、海洋数据处理', 'en': 'Ocean Data Processing', 'items': [{'title': 'SWOT 测高密度去噪改进潮滩地形重建：江苏海岸 10 m 地形均方根误差 0.17–0.21 m', 'badge': '[论文]', 'abstract': 'SWOT 宽刈幅测高为潮滩地形重建提供了新的高密度观测，但像素云数据噪声大、需有效去噪。该研究提出基于密度与空间滤波的去噪方法 DBSF，用江苏海岸与瓦登海潮滩的 SWOT 像素云数据重建 10 m 数字高程模型。经 ICESat-2 验证，江苏海岸均方根误差 0.17–0.21 m、决定系数 0.70–0.84，瓦登海均方根误差 0.14 m、决定系数 0.85；无人机激光雷达验证均方根误差 0.21 m、决定系数 0.94。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-11-30）', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'url': 'https://doi.org/10.1109/jstars.2026.3758649', 'date': '2026-11-30'}, {'title': '海洋锋三阶段跟踪框架：曲线匹配法最长跟踪 80 天，平均匹配寿命 3.70 天', 'badge': '[论文]', 'abstract': '海洋锋的生消与移动影响营养盐输运与渔业生产，但现有跟踪方法常在锋分裂合并时断裂。该研究提出三阶段跟踪框架：先检测锋线、再用曲线匹配关联相邻时刻的锋、最后以动态时间规整补全断裂轨迹，并在一年的海表温度数据上验证。曲线匹配法表现最佳，交并比 33.76%，平均匹配寿命 3.70 天、最长 80 天；消融实验表明动态时间规整可显著改善轨迹连续性。（IEEE Geoscience and Remote Sensing Letters，2026-11-30）', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'url': 'https://doi.org/10.1109/lgrs.2026.3758587', 'date': '2026-11-30'}, {'title': '贝叶斯 Extra Trees 辅助渔港海底高程时空预测：决定系数 0.98，均方根误差约 0.3 m', 'badge': '[论文]', 'abstract': '渔港的安全运行日益受海底侵蚀、淤积与人为压力导致的床面变化威胁，需准确预测海底高程时空演变。该研究以实测水深调查为先，开发贝叶斯 Extra Trees（BET）算法，结合 Extra Trees 与贝叶斯优化捕捉海底高程的时空模式，在土耳其 Sandiktas 渔港 2019—2022 年 7 次调查与风场数据上验证。BET 决定系数 0.98、均方根误差约 0.3 m，较差分统计基线均方根误差降低约 51%，且比贝叶斯随机森林与网格调参模型更高效简洁；SHAP 分析表明海底高程本身是首要驱动因素，风场为次要因素。（Applied Ocean Research，2026-12-11）', 'source': 'Applied Ocean Research', 'url': 'https://doi.org/10.1016/j.apor.2026.105374', 'date': '2026-12-11'}]}, {'title': '六、数据管理与共享', 'en': 'Data Management and Sharing', 'items': [{'title': '系统思考改进小规模渔业参与式管理：秘鲁与智利章鱼渔业中可追溯性合规影响最大', 'badge': '[论文]', 'abstract': '系统思考可应对复杂社会—生态挑战，但许多方法难以融入参与式管理场景。该研究开发实用的决策支持框架，整合参与式因果回路图、随机令牌扩散建模与网络中心性分析，应用于秘鲁与智利的小规模章鱼渔业：两地渔业均受非正规捕捞、市场压力、定量数据有限与不合规困扰。参与式研讨中，利益相关方共同绘制因果图、设定共享目标并探索干预情景；可追溯性在两国均产生最高的合规影响得分与最快的初期提升，网络中心性分析识别出上岸价格、捕捞努力量等候选监测变量。（npj Ocean Sustainability，2026-12-08）', 'source': 'npj Ocean Sustainability', 'url': 'https://doi.org/10.1038/s44183-026-00259-1', 'date': '2026-12-08'}, {'title': '渔业对话式 AI 原型测试：多模态访谈模拟的隐私、语境推断与行为不稳定性教训', 'badge': '[论文]', 'abstract': '对话式多模态人工智能可通过实时、语境丰富的交互改变社会科学数据收集，但其在渔业访谈中的实际表现与伦理风险尚待梳理。该观点文章分享多模态 AI 原型的开发与测试教训：原型在研究者主导的模拟中开展了五种渔业情景的视频与音频访谈。文章不作确定性性能宣称，而是提炼隐私、语境推断、行为不稳定性与透明度方面的方法学与伦理洞见，指导负责任的使用。（npj Ocean Sustainability，2026-12-04）', 'source': 'npj Ocean Sustainability', 'url': 'https://doi.org/10.1038/s44183-026-00256-4', 'date': '2026-12-04'}, {'title': 'RGBS2K：1971 对 RGB—声呐配对图像的水下场景语义分割数据集', 'badge': '[数据]', 'abstract': '水下相机与声呐成像机制互补，融合二者可提升场景理解的稳健性，但现有水下分割数据集多为单模态，制约了多模态语义分割方法的发展。该研究发布 RGBS2K 数据集：在受控大型水池中采集 1971 对 RGB 与声呐图像，覆盖 10 类目标，带高质量逐像素语义标注。8 种前沿多模态分割方法的实验验证了数据集的实用性与挑战性。（Scientific Data，2026-11-30）', 'source': 'Scientific Data', 'url': 'https://doi.org/10.1038/s41597-026-08847-z', 'date': '2026-11-30'}, {'title': '伯利兹特纳夫环礁珊瑚礁底栖与鱼类监测数据：2010—2025 年 16 年连续记录', 'badge': '[数据]', 'abstract': '珊瑚礁支撑关键海洋生物多样性并提供经济与海岸防护服务，长期监测是评估礁体如何随环境变化、人类活动与气候事件改变的基础。该数据集覆盖伯利兹特纳夫环礁海洋保护区 2010—2025 年共 16 年，遵循中美洲堡礁系统综合监测计划与大西洋和海湾快速礁评估协议，包含底栖点截线、大型底栖无脊椎动物、珊瑚补充、珊瑚群落特征与礁鱼数据。数据集记录了结构、数据整合与标准化、验证与协议转换过程，测量结果可与区域内其他监测工作比较，支持珊瑚礁群落的时间分析与中美洲礁系统对比。（Scientific Data，2026-12-06）', 'source': 'Scientific Data', 'url': 'https://doi.org/10.1038/s41597-026-09031-z', 'date': '2026-12-06'}]}, {'title': '七、开放航次与科考', 'en': 'Open Cruises and Expeditions', 'items': [{'title': '雪龙号与雪龙2号在中山站会师：12 月 9 日雪龙2号抵达，兄弟船首次南极联合卸货', 'badge': '[航次]', 'abstract': '12 月 9 日船时 20 时，雪龙2号抵达中山站附近固定冰缘，与 12 月 1 日先期抵达的雪龙号会师——此前 12 月 10 日期已收雪龙号抵达消息，本条为两船会师的新进展，中国第 42 次南极考察的两艘破冰船首次在南极联合开展卸货作业。雪龙号 7 天内已卸运约 930 吨物资，后续雪龙2号还将卸运约 640 吨燃油与 200 吨干货；12 月 10 日，两船举行第 42 次与第 43 次南极越冬队交接仪式。雪龙号计划 12 月 21 日前离港前往秦岭站，雪龙2号继续承担中山站卸货与科考任务。（新华社，2026-12-10）', 'source': '新华社', 'url': 'https://finance.sina.cn/2026-12-10/detail-inkcsihi5329797.d.html', 'date': '2026-12-10'}, {'title': '多 AUV 海岸锋调查质量约束重规划：预报失配下仍提升目标覆盖', 'badge': '[论文]', 'abstract': '海岸锋调查须在预报失配时调整航线，同时保留科学目标，现有重规划方法常顾此失彼。该研究提出偏好引导的质量约束重规划 PQC-Replan：为每艘自主水下航行器保留边际预报覆盖增益达到最优值规定比例的预报可行航线，再用几何裕度阈值结合已获观测、预报锋强度与下一时段航线可用性筛选。蒙特利湾仿真以西海岸业务预报系统预报做规划、以延迟现报做导航与评估：在相同已实现能耗下，PQC-Replan 在最低测试航速下提升平均差异覆盖，且优于信息增益与方差缩减策略。（Applied Ocean Research，2026-12-10）', 'source': 'Applied Ocean Research', 'url': 'https://doi.org/10.1016/j.apor.2026.105381', 'date': '2026-12-10'}, {'title': '物理信息扩展卡尔曼滤波交叉协方差感知水下导航：未见测试数据上精度提升 34%', 'badge': '[论文]', 'abstract': '水下导航常用惯性传感器与多普勒测速仪，物理信息惯性航位推算曾为导航滤波引入外部更新，却使量测与过程噪声协方差相关，传统扩展卡尔曼滤波的独立性假设不再成立。该研究提出交叉协方差感知的物理信息扩展卡尔曼滤波框架，在滤波中显式纳入交叉协方差，改进不确定性建模与状态估计一致性。在真实自主水下航行器轨迹上验证，未见测试数据的导航精度较基线提升 34%。（arXiv，2026-12-01）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.01340', 'date': '2026-12-01'}]}, {'title': '八、海洋数据中心', 'en': 'Ocean Data Centers', 'items': [{'title': 'ChinaTidalVSC：中国潮汐湿地植被结构复杂度 10 m 数据集，2017—2025 年九期成图', 'badge': '[数据]', 'abstract': '滨海湿地植被结构支撑多项生态系统功能，但适用于滨海湿地的植被结构复杂度指标仍有限。该研究提出基于相对熵的激光雷达植被结构相对熵指数 VSRE，用上海崇明岛 18 个水位控制实验样地的无人机激光雷达观测与实测生物量验证，并与五种传统激光雷达指标对比。结合全国海岸线 1337 个实测激光雷达样本、AlphaEarth 基础模型嵌入与多层感知机，生成 2017—2025 年中国潮汐湿地年度 10 m 植被结构复杂度图，留出法决定系数 0.921；数据集含九期成图、1273 个样本的质量控制数据集与 53 个标准化激光雷达样本，通过 Figshare 公开。（Earth System Science Data，2026-12-08）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-9407-2026', 'date': '2026-12-08'}, {'title': '多平台高分辨率观测南海中尺度涡与亚中尺度特征：拖曳体水平分辨率约 600 m', 'badge': '[数据]', 'abstract': '中尺度涡占海洋动能约 80%，在热量、营养盐与碳输运中起关键作用，但其高分辨率三维结构与相关亚中尺度锋面过程长期难以观测。该研究在南海针对一个活跃反气旋中尺度涡及其亚中尺度锋面组织多平台高分辨率航次：船载 CTD、快速采样拖曳体 Triaxus、GPS 表面漂流浮标、船载 ADCP 与自动气象站，在近实时卫星高度计与涡旋预报引导下自适应采样。拖曳体以约 600 m 水平分辨率、约 3 分钟时间分辨率反复穿越涡旋与锋区，成功捕获亚中尺度细丝、强侧向浮力梯度与活跃锋面不稳定性，提供了罕见的三维准同步中尺度—亚中尺度观测。（Scientific Data，2026-12-06）', 'source': 'Scientific Data', 'url': 'https://doi.org/10.1038/s41597-026-09000-6', 'date': '2026-12-06'}, {'title': '生成式 AI 提升北极海冰记录分辨率：历史被动微波观测回溯至 1987 年的高分辨率重建', 'badge': '[数据]', 'abstract': '被动微波卫星观测是北极海冰长期连续记录的最重要来源，已有 40 余年不间断观测，但分辨率粗，2002 年前无法研究精细尺度变化。该研究用条件生成式机器学习，把历史 SSM/I 观测重建为高分辨率类 AMSR 多频亮温，重建结果能再现现代卫星观测的精细空间结构，并以多组可能实现表达不确定性。新的降尺度框架把现代被动微波能力回溯至 1987 年，建立跨越 30 余年的一致高分辨率卫星记录；重建的海冰范围小于现有记录，对气候数据记录有启示。（arXiv，2026-12-02）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.04572', 'date': '2026-12-02'}]}, {'title': '九、工具与代码资源', 'en': 'Tools and Code Resources', 'items': [{'title': 'MovingShip：8759 个船只通行水下声学事件级数据集，覆盖 2240 艘船只', 'badge': '[数据]', 'abstract': '船只是人为水下噪声的主要来源，但少有事件级数据集提供连续的船只通行声学记录与对应的船只轨迹。该数据集整合加拿大乔治亚海峡两个海洋网络加拿大水听器站点的长期水下声学记录与同步船舶自动识别系统数据，经航迹重建、最近接近点估计、音频提取与质量控制建成。数据集含 8759 个事件、2240 艘不同船只、19 种船型、约 2023 小时音频（统计为质量控制完成前的初步值），每个事件含无损 FLAC 音频、重建的连续航迹、事件元数据与来源信息，支持船只接近、通过与远离全过程的声学变化分析。（arXiv，2026-12-03）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.10556', 'date': '2026-12-03'}, {'title': 'hoosier_model：智能体 AI 辅助下不到一年建成的可微物理季节预报地球系统模型', 'badge': '[论文]', 'abstract': '综合地球系统模式的开发与验证常需以人千年计，限制了模式种类、新科学的纳入与计算进步的适配。该研究展示了一个小型团队借助智能体 AI 的系统化使用，在不到一年内建成完整的基于物理的地球系统模型 hoosier_model：大气、陆面、海洋与海冰分量均在 GPU 上可微，季节预报技巧与运行时间与现有物理模式相当。作者强调，智能体模式开发不能替代大型建模团队，而是依靠并补充其工作，大幅拓展地球系统建模的研究与教育使命。（arXiv，2026-12-07）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.11637', 'date': '2026-12-07'}, {'title': 'TIDE ACOMMs：海洋动力学能否解锁近实时水下声通信，35 Hz 三维声速场重建', 'badge': '[论文]', 'abstract': '水下声通信的失败多不在调制解调器而在介质：链路规划对决定声传播的动态海洋结构视而不见。该研究提出 TIDE ACOMMs 框架，主张从被动信道估计转向按环境预测做信道规划：条件生成式架构把稀疏噪声观测映射为温度、盐度、流速与声速结构的三维物理一致场，用于优化水下声通信。初步内部基准显示，该方法以高于 128³ 的分辨率、35 Hz 推理速度、约 6 GB 内存占用重建三维体积场，轻到足以部署于边缘决策环路。（arXiv，2026-12-07）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.11612', 'date': '2026-12-07'}]}]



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
