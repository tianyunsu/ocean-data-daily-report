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
SECTIONS = [{'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'abstract': '该研究用 IRI ENSO 集合预报档案（2002–2025 年、50 个模式）评估真实实时预报技巧如何随 ENSO 多样性与中太平洋海温变率变化。Niño3.4 异常相关在所有提前量上提高，7–9 个月尤为明显，但长提前量均方根误差的下降有限；Niño4 方差偏高与更大的长提前量误差相联系。动力模式总体优于统计模式，但优势在 6 个月提前量之后收窄。（Geophysical Research Letters，2026-12-19）', 'badge': '[论文]', 'date': '2026-12-19', 'source': 'Geophysical Research Letters', 'title': 'ENSO 预报技巧受中太平洋变率与事件多样性约束：50 个模式实时预报档案评估', 'url': 'https://doi.org/10.1029/2026gl126089'}, {'abstract': 'Transformer 检测器已广泛用于 SAR 船舶检测，但密集场景下查询在各特征层间的分配未充分考虑船只尺度分布，某些尺度的紧邻目标得不到足够表示，相邻船只响应互相干扰也使边界与定位不确定。该研究提出带自适应查询选择的检测 Transformer，用分布建模处理密集 SAR 船舶检测的尺度与定位问题。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-15）', 'badge': '[论文]', 'date': '2026-12-15', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'title': '自适应查询选择的 DETR 做密集 SAR 船舶检测：按尺度分布分配查询', 'url': 'https://doi.org/10.1109/jstars.2026.3764064'}, {'abstract': '多波束测深能大面积连续观测海底，但原位沉积物样本有限，标注数据稀缺且沉积物空间异质性加剧类别不平衡。该研究提出混合样本增强与集成学习框架，并用簇尺度迭代自净化方法按簇特征差异化评估异常，处理样本扩增引入的噪声与边界模糊样本。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'title': '样本增强加集成学习做多波束海底沉积物分类：对付标注稀缺与类别不平衡', 'url': 'https://doi.org/10.1109/jstars.2026.3763867'}, {'abstract': '该研究用双向耦合波浪—海流模拟考察海表湍动能对南海热带气旋三维海洋响应的影响，其中波浪破碎引起的海表湍动能通量由机器学习参数化给出。方案以 XGBoost 学习 2020–2023 年 SWIM 全球波谱观测中的波浪破碎效应，再嵌入耦合数值模式。（Journal of Sea Research，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Journal of Sea Research', 'title': '机器学习参数化海表湍动能通量进 FVCOM–SWAVE：热带气旋下波浪破碎效应', 'url': 'https://doi.org/10.1016/j.seares.2026.102786'}, {'abstract': '海洋垃圾特别是塑料污染威胁印度洋生物多样性、沿岸生态系统与渔业社区，陆源排放、渔业、航运与季节环流共同造成漂浮垃圾的累积与再分布。该研究用卫星影像调查印度洋泰米尔纳德邦沿岸的海洋垃圾分布，结合光谱空间 Transformer 与 YOLOv8 检测并估算塑料占比。（Scientific Reports，2026-12-15）', 'badge': '[论文]', 'date': '2026-12-15', 'source': 'Scientific Reports', 'title': '光谱空间 Transformer 加 YOLOv8 检测印度洋海洋垃圾并估塑料占比', 'url': 'https://doi.org/10.1038/s41598-026-83475-6'}], 'title': '一、海洋人工智能'}, {'en': 'Ocean Digital Twin', 'items': [{'title': '耦合冰盖—海洋模式校准：用冰动力与底部融化观测约束西南极融化参数', 'badge': '[论文]', 'abstract': '耦合冰盖—海洋模式越来越多用于研究西南极冰动力与海洋强迫的复杂相互作用，但参数不确定性限制了长期海平面投影的可信度，其中海洋模式融化率通常只用静态冰架几何下的底部融化观测校准，忽略冰几何演化的反馈。该研究用历史耦合冰—海模拟集合校准海洋融化率参数，同时考虑冰动力与底部融化观测。（The Cryosphere，2026-12-17）', 'source': 'The Cryosphere', 'url': 'https://doi.org/10.5194/tc-20-7639-2026', 'date': '2026-12-17'}, {'abstract': '该研究发布大堡礁区域耦合大气与海洋模式 ACCESS-EMS-GBR v1.0，由澳大利亚 ACCESS 大气模式区域配置（6–31°S、141–163°E）与 CSIRO 环境模拟套件的 GBR 水动力和生物地球化学模式（7–28°S、142–157°E）耦合而成。模式为礁区数字孪生与情景评估提供区域耦合底座。（Geoscientific Model Development，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Geoscientific Model Development', 'title': '大堡礁区域耦合大气—海洋模式 ACCESS-EMS-GBR v1.0 发布', 'url': 'https://doi.org/10.5194/gmd-19-11969-2026'}, {'abstract': '阿蒙森海与别林斯高晋海是南大洋变化最快的区域之一，关系到南极冰架质量损失与全球海平面上升，但模式配置与参数多样使互比和跨学科使用受限。该研究发布基于 MITgcm 的 ECCO 降尺度区域海洋模式配置，面向大气、海洋、海冰与冰架相互作用研究。（Geoscientific Model Development，2026-12-14）', 'badge': '[论文]', 'date': '2026-12-14', 'source': 'Geoscientific Model Development', 'title': 'ECCO 降尺度的阿蒙森—别林斯高晋海区域模拟：MITgcm 配置公开', 'url': 'https://doi.org/10.5194/gmd-19-11819-2026'}, {'abstract': '欧洲地球系统数字孪生快速发展，支撑欧洲绿色协议、数字欧洲计划与 Destination Earth 等倡议，被定位为气候、生物多样性与城市等领域循证政策的关键技术。该研究用关键词内容分析绘制欧盟研究创新与政策环境中的地球系统数字孪生版图，考察项目投入与可见度、影响之间的对齐程度。（Research Ideas and Outcomes，2026-12-18）', 'badge': '[论文]', 'date': '2026-12-18', 'source': 'Research Ideas and Outcomes', 'title': '欧盟地球系统数字孪生版图：研究投入与政策可见度是否对齐', 'url': 'https://doi.org/10.3897/rio.12.e214917'}], 'title': '二、海洋数字孪生'}, {'en': 'Ocean Visualization', 'items': [{'abstract': 'PRISM 是开源免费的实时交互多学科可视化平台，2024 年开始研制，2026-12-17 在 CIESM 大会正式发布。平台提供 2D 地图与 3D 地球双视图，可从全球缩放至最高 1 米分辨率的局地调查，浏览器直接运行、免安装，读取海洋界常用数据服务与文件格式。（CIESM，2026-12-17）', 'badge': '[动态]', 'date': '2026-12-17', 'source': 'CIESM', 'title': 'CIESM PRISM 平台上线：海底地形、模式、观测与生物网络同屏交互', 'url': 'https://ciesm.org/prismonline/'}, {'abstract': '北极海冰反照率是地球辐射收支的关键参数，近几十年明显下降，但光学数据集受云遮挡存在大量缺口，制约长期趋势定量。该研究融合光学与被动微波亮温观测，重建 2000–2024 年逐日无缺口北极海冰反照率数据集，并评估数据缺口对趋势估计的影响。（GIScience & Remote Sensing，2026-12-17）', 'badge': '[论文]', 'date': '2026-12-17', 'source': 'GIScience & Remote Sensing', 'title': '无缝重建 2000–2024 北极海冰反照率日数据：数据缺口低估了长期下降', 'url': 'https://doi.org/10.1080/15481603.2026.2778823'}, {'title': '风云三号 E/F 双星 GNSS-R 联合反演北极海冰厚度与类型：多任务 Transformer', 'badge': '[论文]', 'abstract': '北极海冰厚度是关键气候变量，GNSS 反射测量可监测海冰，但反演受经验模型、L 波段穿透不确定性与辅助数据依赖制约。该研究提出基于特征分词 Transformer 的多任务深度学习框架 Ice2TModel，用风云三号 E/F 双星 GNSS-R 观测联合反演海冰厚度并分类海冰类型，分类任务起隐式物理约束作用。（ISPRS Open Journal of Photogrammetry and Remote Sensing，2026-12-15）', 'source': 'ISPRS Open Journal of Photogrammetry and Remote Sensing', 'url': 'https://doi.org/10.1016/j.ophoto.2026.100171', 'date': '2026-12-15'}, {'abstract': '深海多金属结核开采临近商业化，但优势深渊巨型动物的栖息地偏好仍不清楚。该研究用海底影像与高斯过程模型绘制西北太平洋皮加费塔盆地海参分布与丰度图，预测因子包括结核覆盖、地形粗糙度、水深与近底流速，重要性分析显示结核覆盖与水深居前。（Marine Pollution Bulletin，2026-12-17）', 'badge': '[论文]', 'date': '2026-12-17', 'source': 'Marine Pollution Bulletin', 'title': '可解释高斯过程绘制西北太平洋海参分布图：结核覆盖与水深是主控因子', 'url': 'https://doi.org/10.1016/j.marpolbul.2026.120735'}], 'title': '三、海洋可视化'}, {'en': 'Ocean Data Quality', 'items': [{'abstract': '2021 年 9 月，固定翼无人机系统 MASC-V 在德国湾近海 Sentinel-1B 过境期间获取原位大气测量，记录 30–100 米高度的风、温度与湿度廓线，平均风速 4–6.5 米每秒。观测用于评估 SAR 低层风速产品在不稳定大气层结下的表现。（Journal of Atmospheric and Oceanic Technology，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Journal of Atmospheric and Oceanic Technology', 'title': '无人机原位观测验证 SAR 低层风速：德国湾 Sentinel-1B 过境同步比对', 'url': 'https://doi.org/10.1175/jtech-d-25-0089.1'}, {'abstract': '微塑料污染已抵达南极最偏远区域，但南大洋断面表层水的污染此前未见记录。该研究在 2021/2022 年夏季于南极水域与智利蓬塔阿雷纳斯城市化沿岸各设 5 个采样点，比较表层水微塑料的空间污染格局。（Antarctic Science，2026-12-11）', 'badge': '[论文]', 'date': '2026-12-11', 'source': 'Antarctic Science', 'title': '南大洋表层水微塑料对比调查：南极断面与城市化沿岸同法采样', 'url': 'https://doi.org/10.1017/s0954102026100923'}, {'abstract': '全球海洋上空大气水汽观测远少于陆地，船载 GNSS 反演的整层水汽是弥补这一缺口的成熟手段。该数据集处理 2015–2024 年八艘法国科考船航次中 GNSS 天线采集的原始数据，给出多年船载整层水汽记录。（Earth System Science Data，2026-12-17）', 'badge': '[数据]', 'date': '2026-12-17', 'source': 'Earth System Science Data', 'title': '八艘法国科考船船载 GNSS 整层水汽数据集 2015–2024 公开', 'url': 'https://doi.org/10.5194/essd-18-9691-2026'}, {'abstract': '许多长期开发渔业只有历史期生物学数据，监测中断后渔获仍在记录，现状评估须把种群按重建捕捞量向前投影，而这类推断的可靠性很少被评估。该研究建立数据受限种群综合评估的不确定性评价框架，并应用于巴西红刺龙虾与绿刺龙虾。（Fisheries Research，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Fisheries Research', 'title': '数据受限种群评估的不确定性框架：巴西刺龙虾历史数据外推检验', 'url': 'https://doi.org/10.1016/j.fishres.2026.107956'}], 'title': '四、海洋数据质量'}, {'en': 'Ocean Data Processing', 'items': [{'abstract': '该研究提出首个基于正演模型的微波辐射计北极雪深反演方法，面向 10 GHz 以上多通道辐射计，正演模型用雪微波辐射传输框架构建，并以 MOSAiC 2019 年 11 月至 2020 年 3 月雪冰测量训练调参。对 MOSAiC 验证数据，18.7/36.5 GHz 组合偏差为 0.0 厘米，优于基线算法的 +6.5 至 +20.8 厘米。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-08）', 'badge': '[论文]', 'date': '2026-12-08', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'title': '物理正演模型由 AMSR2 反演多年冰上雪深：18.7/36.5 GHz 组合偏差近零', 'url': 'https://doi.org/10.1109/tgrs.2026.3760359'}, {'abstract': 'X 波段海事雷达图像的暗阴影图案此前用于估有效波高，周期与方向则取自强度谱。该研究从同一阴影统计导出周期、方向与方向扩展：144 个光线追踪海况中波高恢复中位比 0.96–1.06，方向误差在 5.4–9.1 度内，并应用于沿岸雷达 6,087 个突发记录。（IEEE Geoscience and Remote Sensing Letters，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'title': '沿岸 X 波段雷达阴影统计同源反演波周期、波向与波高', 'url': 'https://doi.org/10.1109/lgrs.2026.3764556'}, {'abstract': '表观耗氧量 AOU 广泛用于评估海洋脱氧与碳循环变化，估算有机质降解耗氧与释放的溶解无机碳，其计算假设水团形成下沉时表层氧与大气平衡。该研究用专门设计的模式示踪剂检验这一假设，提出量化生物碳汇贡献的务实氧基方法。（Biogeosciences，2026-12-15）', 'badge': '[论文]', 'date': '2026-12-15', 'source': 'Biogeosciences', 'title': '用氧的务实路线量化生物对海洋碳汇的贡献：AOU 假设再检视', 'url': 'https://doi.org/10.5194/bg-23-9103-2026'}, {'abstract': '亚马孙河淡水通量全球最大，羽流扩散路径与垂向结构受潮汐、风与斜压梯度非线性相互作用控制。该研究耦合 ROMS 与 OpenDrift 拉格朗日模式，用十组实验分解潮汐、信风与北巴西海流对羽流轨迹的作用。（Ocean Dynamics，2026-12-15）', 'badge': '[论文]', 'date': '2026-12-15', 'source': 'Ocean Dynamics', 'title': '亚马孙河羽流路径与垂向盐度方差：ROMS 与 OpenDrift 十组实验分解潮汐风流', 'url': 'https://doi.org/10.1007/s10236-026-01884-7'}], 'title': '五、海洋数据处理'}, {'en': 'Data Management and Sharing', 'items': [{'abstract': '1906–2021 年美国大西洋陆架 100 多种海鸟、40 多万条个体观测、265 个调查与数据集组成的目录经 OBIS-SEAMAP 公开，20 多年历史上首次实现 FAIR。新增在线提交接口后，数据可直接进入大西洋海鸟密度模型。（Atlantic Marine Birds Cooperative，2026-12-16）', 'badge': '[数据]', 'date': '2026-12-16', 'source': 'Atlantic Marine Birds Cooperative', 'title': '西北大西洋海鸟目录经 OBIS-SEAMAP 公开：40 多万条观测首次 FAIR', 'url': 'https://atlanticmarinebirds.org/northwest-atlantic-marine-bird-catalog-now-publicly-accessible-through-obis-seamap/'}, {'abstract': '波兰以 7 家机构联盟组建新的国家海洋数据中心，另新增 6 个关联数据单元，其中 3 家在巴拿马。OBIS 自 2025 年 3 月以来新增 8,800 万条记录，ODIS 已注册 66 个节点，OceanTeacher 覆盖 137 国 9,900 多名学员。（UNESCO-IOC，2026-12-11）', 'badge': '[要闻]', 'date': '2026-12-11', 'source': 'UNESCO-IOC', 'title': 'IODE-29 全球海洋数据网络扩容：波兰成新国家海洋数据中心', 'url': 'https://www.ioc.unesco.org/en/articles/new-leaders-and-new-members-iode-29-grows-global-ocean-data-network'}, {'abstract': '欧盟海洋战略框架指令要求成员国在全部海域实现良好环境状态，但传统原位监测的时空代表性有限，评估范围却延伸至专属经济区外缘。该研究针对富营养化描述符提出空间显式评估方法，整合原位监测数据与 Copernicus 模式。（Frontiers in Marine Science，2026-12-18）', 'badge': '[论文]', 'date': '2026-12-18', 'source': 'Frontiers in Marine Science', 'title': '空间显式富营养化评估：原位监测与 Copernicus 模式整合进 MSFD 判定', 'url': 'https://doi.org/10.3389/fmars.2026.1944405'}], 'title': '六、数据管理与共享'}, {'en': 'Open Cruises and Expeditions', 'items': [{'abstract': '秘鲁第 33 次南极考察为期 94 天，73 名船员与 30 名国内外研究人员执行 23 个科研项目，重点研究南极环流与秘鲁沿岸 ENSO 的关系，并维护马丘比丘站，计划 2027-03-17 返回卡亚俄。（秘鲁总统府，2026-12-14）', 'badge': '[航次]', 'date': '2026-12-14', 'source': '秘鲁总统府', 'title': '秘鲁 Carrasco 号出航第 33 次南极考察：94 天研究环流与 ENSO 联系', 'url': 'https://www.gob.pe/institucion/presidencia/noticias/1487863-presidenta-keiko-fujimori-investigacion-en-la-antartida-permitira-anticiparnos-a-fenomenos-como-el-nino'}, {'abstract': '水下声学通信多径、多普勒与信道快速变化使传统信噪比自适应受限。该框架把时变冲激响应直接映射到最优调制编码方案，结合双向 LSTM 自编码器信道嵌入、边际推荐网络与基于重放的调制解调评估链，并把 OFDM 物理约束嵌入训练，在高保真虚拟信道与海上实测中改善吞吐。（IEEE Journal of Oceanic Engineering，2026-12-09）', 'badge': '[论文]', 'date': '2026-12-09', 'source': 'IEEE Journal of Oceanic Engineering', 'title': '水下声学信道快速自适应调制编码：由时变冲激响应直接映射最优方案', 'url': 'https://doi.org/10.1109/joe.2026.3741923'}, {'abstract': '水下声学网络传播延迟长、带宽有限、信道强时变，固定通信方案难以适应。该综述梳理 25 年自适应水下声学通信进展，组织为物理层自适应、高层自适应组网、多模态自适应、自主性赋能自适应与软件定义调制解调器五域，并以统一成熟度指数评估各域。（IEEE Journal of Oceanic Engineering，2026-12-09）', 'badge': '[论文]', 'date': '2026-12-09', 'source': 'IEEE Journal of Oceanic Engineering', 'title': '自适应水下通信系统 25 年综述：五大研究域与成熟度指数', 'url': 'https://doi.org/10.1109/joe.2026.3749466'}, {'abstract': '海冰范围强烈影响白令海北部与楚科奇海南部季节性海冰区浮游动物的多样性、生产与物候，但机制仍不清楚。该研究用 2008、2017、2018 与 2023 年样品考察海冰早融、浮游植物水华时序与冷水团增暖的影响，聚类识别出五类浮游动物群落。（Elementa: Science of the Anthropocene，2026-12-18）', 'badge': '[论文]', 'date': '2026-12-18', 'source': 'Elementa: Science of the Anthropocene', 'title': '白令海与楚科奇海南部浮游动物响应海冰变化：四年样品五类群落', 'url': 'https://doi.org/10.1525/elementa.2026.00008'}], 'title': '七、开放航次与科考'}, {'en': 'Ocean Data Centers', 'items': [{'abstract': 'GOMD 新增 Copernicus GlobCurrent 月平均海表流数据，含总流、地转与 Ekman 分量，自 1993 年起、8 个指标乘 18 个区域、月更新，地中海与黑海使用 GLORYS12。动画页提供地中海与黑海每 3 小时一帧及全球每日卫星观测流场，每日刷新。（GOMD，2026-12-16）', 'badge': '[数据]', 'date': '2026-12-16', 'source': 'GOMD', 'title': 'GOMD 新增 1993 年以来月平均海表流场与流场动画页', 'url': 'https://gomd.pirireis.edu.tr/updates.php?lang=en'}, {'abstract': 'Google Earth Engine 数据目录新增 COPERNICUS/MARINE/GLOBAL_SEA_SURFACE/NRT_DAILY_V2，为多观测全球海表盐度与海表密度日产品近实时版，CC-BY-4.0 许可。发布说明条目日期为 2026-12-10。（Google Earth Engine，2026-12-10）', 'badge': '[数据]', 'date': '2026-12-10', 'source': 'Google Earth Engine', 'title': 'Copernicus 海表盐度与密度近实时 V2 产品进入 Google Earth Engine', 'url': 'https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_MARINE_GLOBAL_SEA_SURFACE_NRT_DAILY_V2'}, {'abstract': '卫星测高是全球海洋观测系统的三大支柱之一。该工作 20 年来维护逐日更新的卫星测高与辅助数据档案，并由沿轨测高生成分发格点化高层产品，形成 IMOS-OceanCurrent 格点海面高度异常数据集，目标是让澳大利亚具备使用国际测高卫星星座的自主能力。（Marine and Freshwater Research，2026-12-07）', 'badge': '[数据]', 'date': '2026-12-07', 'source': 'Marine and Freshwater Research', 'title': 'IMOS-OceanCurrent 格点海面高度异常数据集：遥感与原位融合的澳大利亚能力', 'url': 'https://doi.org/10.1071/mf26056'}], 'title': '八、海洋数据中心'}, {'en': 'Tools and Code Resources', 'items': [{'abstract': 'pelagic 0.6.5 可在 Python、MATLAB、Octave 与命令行运行二维 BELLHOP 与 KRAKEN/KRAKENC，结果对照官方 Acoustics Toolbox v2023.5 校验。预编译覆盖 Windows、macOS 与 Linux 并内置 HDF5，附 24 个算例，不含 BELLHOP3D 与 FIELD3D。（PyPI，2026-12-10）', 'badge': '[工具]', 'date': '2026-12-10', 'source': 'PyPI', 'title': 'PyPI pelagic 0.6.5：免编译 Fortran 的水下声学模型 Python 包', 'url': 'https://pypi.org/project/pelagic/0.6.5/'}, {'abstract': 'seastartool 0.20 由英国国家海洋学中心 IFCB 浮游植物成像组出品，处理海上采集的生物多样性数据，目前聚焦 IFCB 仪器数据。工具支持与 EcoTaxa、CRAB 交互，可生成 EcoTaxa 表格。（PyPI，2026-12-10）', 'badge': '[工具]', 'date': '2026-12-10', 'source': 'PyPI', 'title': 'PyPI seastartool 0.20：海上生物多样性数据处理命令行工具', 'url': 'https://pypi.org/project/seastartool/0.20/'}, {'abstract': 'senselib 0.0.1 把不同仪器与厂商的原始数据经 reader 插件转成标准化一级数据集，内存中为 xarray Dataset，写出带 CF 与 ACDD 元数据的 netCDF，保留原始名与溯源，不做科学解释、质控或订正。核心源自海洋传感器库 SeaSenseLib，示例含 CTD 剖面，现为实验性 alpha。（PyPI，2026-12-16）', 'badge': '[工具]', 'date': '2026-12-16', 'source': 'PyPI', 'title': 'PyPI senselib 0.0.1：异构传感器数据标准化为 CF/ACDD netCDF', 'url': 'https://pypi.org/project/senselib/'}], 'title': '九、工具与代码资源'}]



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
