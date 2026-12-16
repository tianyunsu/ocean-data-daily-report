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
SECTIONS = [{'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'abstract': 'ENSO 多年提前量预报须连续跨越春季可预报性障碍，现有数据驱动与物理模型尚难稳健做到。DeepENSO 将扩展非线性充放电振子物理嵌入深度学习，预测热带海洋三维温度场，ENSO 技巧预报提前量达 24–26 个月，并在 1982–2025 年所有起报季节中两次跨越障碍。模型还给出热带北大西洋、大西洋尼诺与印度洋偶极子的长提前量预测，并提前两年预报 2026 年厄尔尼诺发展。（Science Advances，2026-12-09）', 'badge': '[论文]', 'date': '2026-12-09', 'source': 'Science Advances', 'title': 'DeepENSO：物理约束深度学习做 ENSO 三维温度场两年预报，连续跨越两次春季可预报性障碍', 'url': 'https://doi.org/10.1126/sciadv.aej4669'}, {'abstract': '海冰上空微波穿透雪与海冰介质，使常规皮肤发射近似失效，表面敏感 ATMS 通道通常被筛除、信息丢失。该研究在韩国综合模式 KIM 同化系统中加入神经网络下边界方案，诊断通道相关的海冰发射层发射率与温度，并把表面发射参照到该层而非皮肤。配合海冰专用预处理调整，原先被排除的 ATMS 通道得以进入同化，为观测稀疏的北极补上对流层中低层约束。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-04）', 'badge': '[论文]', 'date': '2026-12-04', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'title': '穿透感知下边界方案让 ATMS 表面敏感通道进入北极海冰上空同化', 'url': 'https://doi.org/10.1109/tgrs.2026.3760549'}, {'abstract': '波浪观测受限于稀疏浮标，场重建与预报长期分开处理。该研究把稀疏浮标插补、粗网格统计重建与相位平均涌浪预报整合为统一机器学习模型，联合预测波周期、波高与波向。概念验证使用 2000–2010 年巴西东南部近海 ERA5 涌浪数据（22°S–29°S、41°W–49°W、0.5°网格）及其中抽取的虚拟浮标，比较多层感知机、LSTM 与卷积神经网络，并引入位置时间编码与物理损失。（Ocean Engineering，2026-12-08）', 'badge': '[论文]', 'date': '2026-12-08', 'source': 'Ocean Engineering', 'title': '稀疏浮标波浪场重建与预报一体化：插补、粗网格统计重建与涌浪参数联合预测', 'url': 'https://doi.org/10.1016/j.oceaneng.2026.129911'}, {'abstract': '声呐图像噪声复杂、信号衰减强、不同模态边界含糊，语义分割直接关系水下地形理解与自主导航。PGSANet 组合频谱感知动态卷积、边界感知可变形注意力与物理感知特征专家模块，分别抑制空间变化噪声、按边界与置信度调整感受野、并以自适应专家路由注入物理先验。三者端到端协同，面向多源声呐提升分割鲁棒性。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-11）', 'badge': '[论文]', 'date': '2026-12-11', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'title': 'PGSANet：物理引导的频谱自适应网络做多源声呐图像语义分割', 'url': 'https://doi.org/10.1109/tgrs.2026.3762628'}, {'abstract': '水下智能体需要静态场景感知、时序理解与闭环决策控制一体，现有方法多为单任务分开训练，且很少利用代价高昂的执行失败持续改进。UW-Evolve 在不更新权重的前提下，用经验证的自进化改进冻结基础模型：UW-Harness 整合感知与控制工具、工作流与记忆，UW-Evolver 从执行失败中自主精炼该框架。实验中水下视频理解超过最强基线 6.2 分、目标定位精度提高 23.1 分，船只跟随成功率由 10% 升至 57.8%。（arXiv，2026-12-15）', 'badge': '[论文]', 'date': '2026-12-15', 'source': 'arXiv', 'title': 'UW-Evolve：失败驱动的递归进化让水下智能体感知与控制一体改进，船只跟随成功率从 10% 升至 57.8%', 'url': 'https://arxiv.org/abs/2612.23990'}], 'title': '一、海洋人工智能'}, {'en': 'Ocean Digital Twin', 'items': [{'abstract': 'OCEANITY 是 CMCC 协调的三年期 Horizon Europe 创新行动，2026 年 9 月 1 日启动、运行至 2029 年 8 月，目标是把 EDITO 的数据与模型变成政府、产业与公众可直接用于决策的业务工具。项目将高分辨率物理海洋模型与在模拟和观测上训练的自学习 AI 模拟器耦合，支撑海岸与城市韧性、海洋空间规划、可持续海事运营三类可迁移应用。应用将在地中海、大西洋、北海与黑海四个海盆的 10 个用例中与用户共创验证，目标达到 TRL 8。（CMCC，2026-12-03）', 'badge': '[动态]', 'date': '2026-12-03', 'source': 'CMCC', 'title': 'OCEANITY 启动：三年 Horizon Europe 项目为 EDITO 欧洲数字孪生海洋做三类可迁移应用', 'url': 'https://www.cmcc.it/article/oceanity-project-sets-off-in-bologna-to-support-the-expansion-of-edito'}, {'abstract': '地球观测数据立方体擅长标准化数据访问与回顾性分析，但环境决策 需要动态、前瞻、面向决策的信息系统。运行自 2016 年的瑞士数据立方体正向基于 Living Earth 框架的国家环境数字孪生 Living Switzerland 演进，文章给出概念基础、系统架构与初步概念验证。系统利用地球观测基础模型、环境描述符与语义显式的陆地描述符，其数据立方体到数字孪生的演进路径对海洋数据中心做孪生底座有直接参照价值。（Big Earth Data，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'Big Earth Data', 'title': '从瑞士数据立方体到 Living Switzerland：国家环境数字孪生的架构与概念验证', 'url': 'https://doi.org/10.1080/20964471.2026.2759389'}, {'abstract': '该综述把参考级与低成本传感器、连接系统、边缘—云计算、节能运行、AI 与数字孪生放在一条测量到决策链上审视，覆盖主要为 2015–2026 年的文献。最终语料 121 个来源，包括 109 篇期刊论文、5 篇会议贡献与 7 份机构文件。综述指出校准能降低测量误差，但性能可能随站点与条件变化而下降，通信与能量选择存在应用特定的权衡。（Sensors，2026-12-11）', 'badge': '[论文]', 'date': '2026-12-11', 'source': 'Sensors', 'title': '从传感器到数字孪生的环境监测批判性综述：121 篇文献的测量到决策链（MDPI 集团刊，D 级）', 'url': 'https://doi.org/10.3390/s26247831'}], 'title': '二、海洋数字孪生'}, {'en': 'Ocean Visualization', 'items': [{'abstract': '珊瑚礁同时受自然与人类因素威胁，缺少定量变化指标。该研究用机器学习框架整合时序主动激光与被动光学影像，提出深度差、坡度、剖面曲率与表面粗糙度四个指标量化礁体水深变化。框架应用于南海五座典型珊瑚礁（三座有人岛、两座无人岛），指标分析显示人类活动对礁体结构的损害比台风等极端自然因素更快、更深、更不可逆，文中特别提到 2021–2024 年的填海与港口建设。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-11）', 'badge': '[论文]', 'date': '2026-12-11', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'title': '浅水珊瑚礁水深变化定量监测：激光与光学时序影像加四个地形指标，南海五礁对比', 'url': 'https://doi.org/10.1109/jstars.2026.3762649'}, {'abstract': 'SAR 影像中的船舶尾迹细长、微弱且常断裂，框级监督只能间接表达其整体范围、方向与内部路径。GeoWake-OBB 从专家尾迹轨迹联合学习这些几何属性，用多尺度扩张上下文模块聚合空间分离的尾迹响应，并以类别感知中心线热图与局部方向场监督可见路径覆盖与切线对齐。在 2,348 个 SAR 切片、5,228 个尾迹实例上，其结构 F1 为 54.2%、结构平均精度为 43.8%，分别高出 YOLO11m-OBB 9.2 与 7.1 个百分点。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-02）', 'badge': '[论文]', 'date': '2026-12-02', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'title': 'GeoWake-OBB：几何感知定向检测 SAR 船舶尾迹，结构 F1 达 54.2%', 'url': 'https://doi.org/10.1109/jstars.2026.3759559'}, {'abstract': 'AUV 穷尽式密集视觉调查时间、电池与成本开销大，常规底栖制图难以常态化。该框架用高斯过程模型，仅凭稀疏视觉数据连续映射水下生物热点存在，并预测像素级均值与不确定性。检测来自预训练神经网络处理下视立体相机影像，投影到海底并关联地理坐标，训练前以动态二维高斯平滑做空间正则化，把离散检测转为连续的全局参照图。（Applied Ocean Research，2026-12-10）', 'badge': '[论文]', 'date': '2026-12-10', 'source': 'Applied Ocean Research', 'title': '稀疏水下生物热点语义制图：高斯过程由 AUV 稀疏视觉检测生成连续概率与不确定性图', 'url': 'https://doi.org/10.1016/j.apor.2026.105373'}, {'abstract': '伊朗波斯湾沿岸红树林与潮间带生境同时承受自然与工业压力，但分类算法的系统对比很少。该研究在伊朗南部五个海岸站点，用最大似然、支持向量机、随机森林与 XGBoost 把大气校正后的 Sentinel-2 影像分为八类土地覆盖。每个分类器以 70/30 划分训练测试，比较六个原始波段与加四个光谱指数两组特征，并以 Sentinel-2 场景前后 2–5 天获取的高分辨率无人机正射影像交叉核查。（Earth Science Informatics，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Earth Science Informatics', 'title': '特征工程何时重要：Sentinel-2 四分类器在伊朗南部五个红树林潮间带站点的多站对比', 'url': 'https://doi.org/10.1007/s12145-026-02354-w'}], 'title': '三、海洋可视化'}, {'en': 'Ocean Data Quality', 'items': [{'abstract': '分布式声学传感 DAS 可沿海底光缆做空间高密度轴向应变测量，但定量海啸观测能力尚未确立。该研究对比日本三陆近海 DAS 与海底压力计在 2025 年堪察加 M8.8 地震海啸中的同址记录，这是首个被 DAS 与压力计同址观测的大型海啸。在数 mHz 频段两者高度相似且无相位差，表明光程变化贡献占主导；低于数 mHz 时相似度低，记录更可能受温度变化或仪器噪声支配，说明 DAS 只在特定频段能提供与压力计相当的海啸检测信息。（Earth and Planetary Science Letters，2026-12-09）', 'badge': '[论文]', 'date': '2026-12-09', 'source': 'Earth and Planetary Science Letters', 'title': '海底光缆 DAS 海啸监测验证：与同址海底压力计对比，数 mHz 频段高度一致且无相位差', 'url': 'https://doi.org/10.1016/j.epsl.2026.120518'}, {'abstract': 'ICESat-2 光子计数激光测高为海岸与半封闭海盆海面高度观测提供了新可能，而常规雷达测高在这些区域常受限。该研究用专用 Python 工作流处理 2018 年末至 2024 年利古里亚海 ICESat-2 数据，包括光子提取、质量过滤与潮汐校正，并生成季节与年产品。结果与热那亚验潮站季节变化相关系数 0.82、均方根误差 0.04 米，但反演的绝对海面高度场空间梯度大于预期，提示绝对量使用需谨慎。（IEEE Journal of Oceanic Engineering，2026-12-07）', 'badge': '[论文]', 'date': '2026-12-07', 'source': 'IEEE Journal of Oceanic Engineering', 'title': 'ICESat-2 利古里亚海海面高度质量评估：季节变化与验潮站相关 0.82、RMSE 0.04 米', 'url': 'https://doi.org/10.1109/joe.2026.3747432'}, {'abstract': '表层叶绿素与卫星水色直接相关，却不能揭示叶绿素在水柱中的分布。该研究用北太平洋 BGC-Argo 叶绿素剖面评估九个 CMIP6 生物地球化学模式的垂向结构，即使在模式与观测表层叶绿素已经一致处也做检验。观测深层叶绿素最大值中位深度 71 米，且不是单一特征而是一族垂向结构；相对观测，模式分配到次表层的叶绿素比例更小，系统性低估深层最大值。（Biogeosciences，2026-12-10）', 'badge': '[论文]', 'date': '2026-12-10', 'source': 'Biogeosciences', 'title': 'BGC-Argo 剖面检验九个 CMIP6 生物地球化学模式：深层叶绿素最大值被普遍低估', 'url': 'https://doi.org/10.5194/bg-23-8981-2026'}, {'abstract': '化学品船洗舱排放在大范围海域难以靠常规航空监视连续监测，AIS 轨迹虽不能提供直接排放证据，却可筛查指示洗舱作业的船舶运动。该研究提出 CAW-PRAD 聚类自适应加权预测—重构异常检测方法，由轨迹预测误差与重构误差共同生成异常分数。研究先做初步检测与案例分析，比较预测型与重构型分数的长短，再按运动特征对异常轨迹聚类，为后续核查提供筛查清单。（Reliability Engineering & System Safety，2026-12-07）', 'badge': '[论文]', 'date': '2026-12-07', 'source': 'Reliability Engineering & System Safety', 'title': 'AIS 轨迹异常检测筛查化学品船洗舱排放：聚类自适应加权的预测—重构方法', 'url': 'https://doi.org/10.1016/j.ress.2026.114060'}], 'title': '四、海洋数据质量'}, {'en': 'Ocean Data Processing', 'items': [{'abstract': 'SAR 可全天候观测船舶，但在严格划分下单靠影像难以细粒度分类；AIS 元数据判别力更强，却常缺失、错配或被故意关闭。该研究提出缺失感知门控多模态网络 AUSSC-Net，由 META 编码器与双向跨模态门控注意力组成，专为 AIS 不可靠条件设计。网络在融合时显式感知 AIS 缺失，避免常规多模态方法假设数据完整而在缺失时性能崩塌。（IEEE Geoscience and Remote Sensing Letters，2026-12-10）', 'badge': '[论文]', 'date': '2026-12-10', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'title': 'AUSSC-Net：AIS 不可靠场景下的缺失感知门控多模态 SAR 船舶细粒度分类', 'url': 'https://doi.org/10.1109/lgrs.2026.3762557'}, {'abstract': '雪深是关键气候指标，也是北极海冰反演的重要参数。该研究整合卫星测高、被动微波亮温与多源地面和机载数据，反演 2012–2021 年泛北极雪深。LightGBM、多元线性回归、随机森林与 LSTM 以 2018–2021 年测高雪深训练，生成 25 公里日与月产品；独立月尺度 OIB 对比中多元线性回归 RMSE 最低为 7.19 厘米、相关系数 0.67。（The Cryosphere，2026-12-08）', 'badge': '[论文]', 'date': '2026-12-08', 'source': 'The Cryosphere', 'title': '泛北极海冰雪深反演 2012–2021：多源数据加四种机器学习生成 25 公里日/月产品', 'url': 'https://doi.org/10.5194/tc-20-7341-2026'}, {'abstract': '云辐射效应估算需要与全天空观测时间一致的晴空辐射通量，但被动卫星不能直接观测云下晴空状态。CSRFormer 是物理约束深度学习框架，以 ERA5 大气剖面、MERRA-2 气溶胶与 NOAA 海表温度为输入，训练目标为 CERES 单扫描足迹晴空观测，估计全球海洋瞬时晴空短波与长波通量。独立晴空样本上短波 R² 为 0.81、长波为 0.99。（Earth System Science Data，2026-12-14）', 'badge': '[数据]', 'date': '2026-12-14', 'source': 'Earth System Science Data', 'title': 'CSRFormer 全球海洋瞬时晴空辐射通量数据集：物理约束深度学习，短波 R² 0.81、长波 0.99', 'url': 'https://doi.org/10.5194/essd-18-9571-2026'}, {'abstract': '该数据集由海洋二号海面高度异常 2021–2026 年数据生成，涡旋识别采用物理引导两阶段深度学习：U-Net 先以自监督掩码自编码预训练，再用物理导出的伪标签做分割微调，把海洋动力信息注入训练以减少人工标注依赖。与传统矢量几何算法相比，深度学习识别的涡旋结构更紧凑、半径与振幅更小。183,725 个匹配涡旋的定量互比显示中心位置与涡动能高度一致，但边界划定存在方法依赖差异。（Geoscience Data Journal，2026-12-10）', 'badge': '[数据]', 'date': '2026-12-10', 'source': 'Geoscience Data Journal', 'title': '海洋二号全球海洋涡旋数据集 2021–2026：物理引导两阶段深度学习，183,725 个匹配涡旋互比', 'url': 'https://doi.org/10.1002/gdj3.70123'}], 'title': '五、海洋数据处理'}, {'en': 'Data Management and Sharing', 'items': [{'abstract': '无人水下航行器任务结束后留下一批数据，法学研究多盯着航行器本身，把产出当作规制之外。该文追踪数据本身，问调查数据集的权属归谁、他人以何种条件访问并跨境移动。分析指出欧洲法已覆盖部分产出：同一任务返回的海底地形被多部有约束力规则主张，而声学与视觉记录主要经个人数据概念、在尚不明确的可识别性阈值上进入法律，这种不对称源于法规本为保护海底而制定。（Open Research Europe，2026-12-08）', 'badge': '[论文]', 'date': '2026-12-08', 'source': 'Open Research Europe', 'title': '无人水下航行器数据治理的欧盟视角：海底地形与声学影像记录的权属和跨境访问不对称', 'url': 'https://doi.org/10.68336/4jh5xe87'}, {'abstract': '海洋二氧化碳移除日益被视为气候减缓策略，但技术驱动路径在全球南方推进困难。该文估算红树林、盐沼、海草、海藻、贝类养殖与红树林综合养殖等海岸生态系统合计可移除约 0.234 Gt CO₂/年，相当于 1.5°C 路径所需年碳移除量的约 2.3%–4.7%。作者主张以多部门、基于自然的海岸碳路径同时交付生物多样性保护、海岸生计与气候韧性。（npj Ocean Sustainability，2026-12-14）', 'badge': '[论文]', 'date': '2026-12-14', 'source': 'npj Ocean Sustainability', 'title': '海岸生态系统扩增海洋二氧化碳移除：多部门路径估算约 0.234 Gt CO₂/年', 'url': 'https://doi.org/10.1038/s44183-026-00257-3'}, {'abstract': '本科论文库含有大量很少被常规科研产出与学术传播评估捕获的研究，其对学科发展、方法能力与知识扩散的贡献因此记录不足。该研究考察智利南部马加良斯大学 2008–2025 年完整的 80 篇海洋生物学本科论文，记录共 5,710 个编号页，去除参考文献后的全文分析语料 4,897 页。方法结合计算机辅助文本挖掘、人工内容整理、分类标准化，并识别由论文工作衍生的出版物与会议报告。（Frontiers in Research Metrics and Analytics，2026-12-11）', 'badge': '[论文]', 'date': '2026-12-11', 'source': 'Frontiers in Research Metrics and Analytics', 'title': '本科海洋生物学论文库作为知识生产记录：智利南部 80 篇论文、5,710 页的仓储分析', 'url': 'https://doi.org/10.3389/frma.2026.1968474'}], 'title': '六、数据管理与共享'}, {'en': 'Open Cruises and Expeditions', 'items': [{'abstract': '继上期报道“雪龙”与“雪龙2”会师后，新华社 12 月 15 日电报道中山站卸货的后续进展：“雪龙”号在“雪龙2”号晚到约 10 天、无双船协同下单船突破浮冰带，抵达距中山站直线约 37 公里、实际行驶 45 公里的固定冰作业点。第一阶段 7 天 24 小时不停歇作业，共 925.2 吨货物卸运到站。船时 12 月 10 日，“雪龙2”号将“雪龙”号破冰引航至距中山站 8 公里的固定冰中，双船合力卸货的第二阶段全面开启。（新华社，2026-12-15）', 'badge': '[航次]', 'date': '2026-12-15', 'source': '新华社', 'title': '“雪龙”号中山站卸货新进展：第一阶段 7 天卸运 925.2 吨，12 月 10 日双船合力开启第二阶段', 'url': 'https://sti.xizang.gov.cn/xwdt/kjdt/202612/t20261216_573655.html'}, {'abstract': '该四肢水下机器人把分布式鳍状推进器与气动人工肌肉驱动的脉冲喷射模块结合，兼顾持续推进与高瞬时推力。混合推进模型刻画肢体水动力载荷与周期性水囊形变的动量贡献，数值模拟显示鳍状推进器靠周期涡脱落维持分布式动量交换，水囊放水则产生集中射流尾迹与短时轴向动量增量。混合驱动下正冲量约为纯摆动推进的 2.65 倍，六轴力/力矩传感器定点测量与预测的周期平均推力变化逐点偏差在 8% 以内。（IEEE Robotics and Automation Letters，2026-12-14）', 'badge': '[论文]', 'date': '2026-12-14', 'source': 'IEEE Robotics and Automation Letters', 'title': '四肢水下机器人：鳍状推进器加气动人工肌肉脉冲喷射，正冲量约为纯摆动推进的 2.65 倍', 'url': 'https://doi.org/10.1109/lra.2026.3762850'}, {'abstract': '无人水下航行器上的单矢量传感器面临弱目标检测难题。该研究先建立深海环境噪声矢量场的空间相关模型指导虚拟阵列设计，再提出反向压缩位移互质阵列获得更大孔径扩展比，并推广矢量化共轭增广 MUSIC 算法实现 360° 高分辨到达角估计。仿真中在 −24 dB 信噪比下仍保持 99% 的 DOA 估计成功率、RMSE 更接近克拉美—罗下界，南海海试数据亦显示空间分辨率优于常规波束形成与单矢量传感器干涉方法。（IEEE Journal of Oceanic Engineering，2026-12-04）', 'badge': '[论文]', 'date': '2026-12-04', 'source': 'IEEE Journal of Oceanic Engineering', 'title': '单矢量传感器合成阵列高分辨目标检测：深海噪声相关模型加虚拟阵列，−24 dB 信噪比下 DOA 成功率 99%', 'url': 'https://doi.org/10.1109/joe.2026.3748755'}, {'abstract': '水声信道带宽有限且延迟大，领队—跟随编队控制通常假设领队状态定期更新。该研究把编队控制器与扩展卡尔曼滤波领队状态预测耦合，数据包、预测器与控制器围绕不含航向的 34 比特载荷协同设计。评估在 DAVE 仿真器 BlueROV2 模型上进行，含两个跟随者、三种编队类型与两种海流水平，比较 20–240 秒十三个通信间隔；EKF 预测在至 240 秒的所有周期性间隔下，中位距离 RMSE 均低于 15 米最小编队间距。（Applied Ocean Research，2026-12-04）', 'badge': '[论文]', 'date': '2026-12-04', 'source': 'Applied Ocean Research', 'title': '通信受限 AUV 编队控制的 EKF 领队状态预测：34 比特载荷、通信间隔至 240 秒仍守住间距', 'url': 'https://doi.org/10.1016/j.apor.2026.105367'}], 'title': '七、开放航次与科考'}, {'en': 'Ocean Data Centers', 'items': [{'abstract': '2012–2019 年，纳米比亚大学 Sam Nujoma 海洋与海岸资源研究中心的 Henties Bay 气溶胶观测站（22.09°S、14.26°E，海拔 30 米）开展了气溶胶质量浓度、无机组分、光学性质、气象与臭氧测量。该站填补纳米布沙漠与东南大西洋之间海岸界面边界层气溶胶的观测空白，当地常有矿物尘羽与持续海盐气溶胶造成的霾。部分数据此前已发表验证，本期论文把整套质量控制后的数据集公开。（Earth System Science Data，2026-12-14）', 'badge': '[数据]', 'date': '2026-12-14', 'source': 'Earth System Science Data', 'title': '纳米比亚 Henties Bay 海岸站气溶胶、臭氧与气象数据集 2012–2019 全量质控公开', 'url': 'https://doi.org/10.5194/essd-18-9631-2026'}, {'abstract': '微量营养元素铁调控大范围海洋生产力，沿岸溶解铁浓度反映外部来源与内部循环的平衡，但配体稳定与自生铁沉淀的作用约束不足。该数据集汇编美国西海岸 29 项研究 1987–2024 年的 3,990 个溶解铁测量与 7 项研究的 473 个配体类别测量。多数溶解铁测量位于上层 50 米、集中于中部海岸与夏季，浓度呈强跨岸梯度，由近岸约 30 nM 降至离岸 100 公里处约 0.1 nM。（Biogeosciences，2026-12-10）', 'badge': '[数据]', 'date': '2026-12-10', 'source': 'Biogeosciences', 'title': '加利福尼亚流溶解铁与有机配体区域数据集：29 项研究 3,990 个测量汇编', 'url': 'https://doi.org/10.5194/bg-23-8961-2026'}, {'abstract': '海表盐度是调控大洋环流与气候系统的关键参数，但 GODAE 提出的 0.1 psu 精度目标受射频干扰、空间分辨率与仪器稳定性限制仍具挑战。该文是中国海洋盐度任务及首星海洋四号 A 星的首份综合报告，该星 2024 年 11 月 14 日发射，采用二维 L 波段合成孔径微波辐射计与一维微波成像主被动结合仪的双载荷架构。文章系统介绍技术架构与在轨性能，为中国盐度卫星数据进入业务产品提供依据。（GIScience & Remote Sensing，2026-12-08）', 'badge': '[论文]', 'date': '2026-12-08', 'source': 'GIScience & Remote Sensing', 'title': '中国海洋盐度任务与海洋四号 A 星首份综合报告：双载荷架构与在轨性能', 'url': 'https://doi.org/10.1080/15481603.2026.2767964'}], 'title': '八、海洋数据中心'}, {'en': 'Tools and Code Resources', 'items': [{'abstract': '继 12-10 期收录 1.0.0rc4 后，OceanStream 于 12 月 15 日发布正式版 1.0.0。它把船舶、无人水面艇与系泊的原始海洋数据转为分析就绪数据集：轨迹与传感器数据生成按经纬度分区的 GeoParquet 并附 STAC 元数据，Simrad EK60/EK80 回声测深原始文件生成 EchoData Zarr 及 Sv、MVBS、NASC 与回波图，Kongsberg 多波束生成逐日测深 Parquet 与云优化 GeoTIFF 水深和反向散射网格，Teledyne RDI ADCP 生成系综平均流速剖面 NetCDF。正式版支持 Python 3.11–3.13，不同仪器以 extras 按需安装。（PyPI，2026-12-15）', 'badge': '[工具]', 'date': '2026-12-15', 'source': 'PyPI', 'title': 'OceanStream 1.0.0 正式版：船舶、无人艇与系泊原始数据转为 GeoParquet、Zarr 与 STAC', 'url': 'https://pypi.org/project/oceanstream/1.0.0/'}, {'abstract': 'OceanArray 0.7.0 于 12 月 6 日发布，较此前收录的 0.5.1 继续迭代，是面向系泊海洋观测的多阶段处理流水线，把原始仪器文件或他组 OceanSITES 与 RAPID RODB 文件处理为质量控制、CF 兼容的 NetCDF。它覆盖单套系泊仪器的 1–3 阶段、堆叠与压力网格化，每步生成 HTML 报告，并支持 OceanSITES 1.4 导出；一条 oceanarray run 命令即可从原始文件跑到网格产品与报告。校准浸入偏移由 caldip 处理，船载 CTD 处理由 ctdcast 负责，支持 Python 3.11–3.13。（PyPI，2026-12-06）', 'badge': '[工具]', 'date': '2026-12-06', 'source': 'PyPI', 'title': 'OceanArray 0.7.0：系泊观测多阶段处理流水线，原始仪器文件到带 QC 标记的 CF 兼容 NetCDF', 'url': 'https://pypi.org/project/oceanarray/0.7.0/'}, {'abstract': 'argoFloats 于 12 月 11 日在 CRAN 发布 1.0.11 版，继此前收录的 1.0.10 后继续更新。该 R 包支持 Argo 自主漂移剖面浮标海洋数据分析，提供数据文件下载与缓存、多种方式子集、质量控制旗标处理，以及按海洋学惯例绘图的功能，并附 Shiny 应用便于探索数据集。它设计为与 oce 包协同，提供海洋学分析特有的处理能力，要求 R 不低于 4.1.0。（CRAN，2026-12-11）', 'badge': '[工具]', 'date': '2026-12-11', 'source': 'CRAN', 'title': 'argoFloats 1.0.11：Argo 剖面浮标数据下载缓存、子集、质控旗标与绘图的 R 包更新', 'url': 'https://CRAN.R-project.org/package=argoFloats'}, {'abstract': 'PyBacktrack 是重建海洋钻探站位与工业井古水深的 Python 社区软件，结合构造沉降模型、沉积物去压实与均衡校正。1.5 版在 Python 3 上运行，经 PyPI、conda-forge 与 Docker 分发，并新增古水深网格模块，可重建和回溯现今所有淹没地壳至地质时期，生成随时间变化的古水深网格，还可与外部合成的俯冲地壳古水深合并。默认设置亦更新为更新近发表的模型，包括海洋年龄—深度关系等。（Geoscientific Model Development，2026-12-15）', 'badge': '[论文]', 'date': '2026-12-15', 'source': 'Geoscientific Model Development', 'title': 'PyBacktrack 1.5：重建钻探站位古水深与全球古水深网格的社区工具', 'url': 'https://doi.org/10.5194/gmd-19-11843-2026'}], 'title': '九、工具与代码资源'}]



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
