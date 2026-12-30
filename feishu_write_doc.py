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
SECTIONS = [{'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'abstract': '侧扫声呐样本稀缺、目标特征弱且尺度异质，易致误检漏检。该方法以 YOLOv8 置信度筛选 CycleGAN 合成图像构建高质量样本集，并改进轻量化特征提取与融合；在 Seabed Objects-KLSG 数据集上 mAP 达 91.8%，较原 YOLOv8s 提高 6.4%，参数量减少 4.01M。（IEEE Journal of Oceanic Engineering，2026-12-24）', 'badge': '[论文]', 'date': '2026-12-24', 'source': 'IEEE Journal of Oceanic Engineering', 'title': '侧扫声呐水下复杂目标检测：CycleGAN 合成样本加 YOLOv8 改进', 'url': 'https://doi.org/10.1109/joe.2026.3760325'}, {'abstract': '该模型以跨序贯轴向窗口自注意力融合卷积与 Transformer，面向全球 1–7 天海温预报，RMSE 为 0.185–0.457℃，全球平均 0.354℃；7 天预报 RMSE 最高降低 11.5%，局地海温预报最高降低 22.5%。（IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing，2026-12-28）', 'badge': '[论文]', 'date': '2026-12-28', 'source': 'IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing', 'title': 'CaTUnet 全球一周海温预报：CNN-Transformer 混合架构', 'url': 'https://doi.org/10.1109/jstars.2026.3768604'}, {'abstract': '粗分辨率业务海洋产品难以给出沿岸细节，高分辨率区域模拟又耗算力。该两阶段框架以 Copernicus Marine 全球产品 GLO12 的逐时流场为输入、1 公里 COAWST 模拟为参照，用瓶颈傅里叶神经算子 U-Net 结合合成预训练与轻量跨产品适配做统计降尺度。（Frontiers in Marine Science，2026-12-28）', 'badge': '[论文]', 'date': '2026-12-28', 'source': 'Frontiers in Marine Science', 'title': '沿岸表层流学习型降尺度：瓶颈 FNO-U-Net 从粗产品重建公里尺度结构', 'url': 'https://doi.org/10.3389/fmars.2026.1982044'}, {'abstract': '该系统耦合可学习先验变分推断条件非线性最优扰动与扩散集合生成，以三个确定性深度学习模型为骨干，先生成受约束的海温扰动，再以 Niño3.4 指数对齐并条件化扩散模型生成集合；2020–2024 年测试中集合离散度与集合平均误差的平衡优于单组件系统。（Applied Ocean Research，2026-12-28）', 'badge': '[论文]', 'date': '2026-12-28', 'source': 'Applied Ocean Research', 'title': 'ENSO-ENS 集合预报系统：同时计入初值与模式不确定性', 'url': 'https://doi.org/10.1016/j.apor.2026.105401'}, {'abstract': '该自监督框架以 2003–2023 年大尺度卫星观测预训练，把连续观测离散化分箱以自然处理缺测，并建立掩码重建与示踪物输运方程的联系，为表征学习提供物理解释，面向海洋生物地球化学下游预测任务。（arXiv 预印本，2026-12-23）', 'badge': '[论文]', 'date': '2026-12-23', 'source': 'arXiv', 'title': 'OcMAE 海洋掩码自编码器：卫星观测自监督预训练服务生物地球化学预测', 'url': 'https://arxiv.org/abs/2612.39547'}], 'title': '一、海洋人工智能'}, {'en': 'Ocean Digital Twin', 'items': [{'abstract': '在 FESOM 与 MITgcm 涡许可气候模拟中，21 世纪 AMOC 减弱预估的 60%–80% 与数值混合减少相关，物理贡献相对稳定；跨 1° 至 0.09° 分辨率与不同参数化方案的敏感性试验显示数值贡献可减小但不能消除，混合坐标模式如 MOM6 或可降低该偏差。（Nature，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Nature', 'title': 'AMOC 减弱预估多源于数值混合而非物理混合：Nature 指出模式结构偏差', 'url': 'https://doi.org/10.1038/s41586-026-11446-y'}, {'abstract': '南极固定海冰在多数全球气候模式中表征不足。该研究以泛南极 1/4° 独立海冰模式系统测试屈服曲线椭圆纵横比、抗拉强度与冰强度等流变参数，并引入基于观测的新搁浅冰山数据集与分布给定方法，量化其对维持固定海冰的作用。（Geoscientific Model Development，2026-12-22）', 'badge': '[论文]', 'date': '2026-12-22', 'source': 'Geoscientific Model Development', 'title': '南极陆架固定海冰模拟：流变参数与搁浅冰山分布的敏感性', 'url': 'https://doi.org/10.5194/gmd-19-12121-2026'}, {'abstract': '该系统以浮标惯性测量单元双重积分加速度反演波高，与参照观测相关约 0.9，再以经验模态分解提取长周期海啸分量；检出后在 Unity 数字孪生环境中以光滑粒子流体动力学模拟海啸生成、传播与沿岸作用，支撑预警与疏散。（Coastal Engineering Proceedings，2026-12-21）', 'badge': '[论文]', 'date': '2026-12-21', 'source': 'Coastal Engineering Proceedings', 'title': '海啸预警数字孪生：浮标惯性传感器替代 GPS 测波高并驱动疏散模拟', 'url': 'https://doi.org/10.9753/icce.v39.management.64'}, {'title': '拉布拉多海冬季混合层在潮汐强迫下变浅：5 公里全球模拟', 'badge': '[论文]', 'abstract': '以 5 公里分辨率 ICON-O 全球海洋模式 15 年显式潮汐强迫模拟显示，潮汐使拉布拉多海冬季平均混合层深度变浅约 110 米（30%），源于上层 1000 米层结增强，并减小模式与 WOA18 盐度密度及卫星海冰密集度的偏差。（Journal of Geophysical Research: Oceans，2026-12-27）', 'source': 'Journal of Geophysical Research: Oceans', 'url': 'https://doi.org/10.1029/2026jc024691', 'date': '2026-12-27'}], 'title': '二、海洋数字孪生'}, {'en': 'Ocean Visualization', 'items': [{'abstract': "基于 Lloyd's List 船舶运动数据重建 1880–2020 年全球海运网络，分析显示网络连接全球市场的效率提高，但拓扑与空间结构日益稀疏，对核心节点定向攻击更脆弱，港口基础设施与货流高度集中于少数枢纽。（Nature Communications，2026-12-20）", 'badge': '[论文]', 'date': '2026-12-20', 'source': 'Nature Communications', 'title': '全球海运网络 140 年结构变迁：更高效但更稀疏脆弱', 'url': 'https://doi.org/10.1038/s41467-026-81236-7'}, {'title': '显微镜浮游生物群落组装分析工作流：分类学代理系统发育树', 'badge': '[论文]', 'abstract': '群落组装的系统发育零模型通常需要分子序列建树，限制了长期显微镜监测记录的使用。该可复现工作流以分类学构建单位枝长代理系统发育树，使浮游生物显微镜数据可做基于树距离的组装分析，并以中宇宙配对显微镜与扩增子测序数据评估。（Ecological Informatics，2026-12-24）', 'source': 'Ecological Informatics', 'url': 'https://doi.org/10.1016/j.ecoinf.2026.104229', 'date': '2026-12-24'}, {'abstract': '该 Streamlit 交互平台用于探索、比较海水同位素与水文数据，面向海洋地球化学的探索性分析与可复现研究流程；1.3.6 版于 2026-12-22 发布至 PyPI，推荐 Python 3.12 环境安装运行。（PyPI，2026-12-22）', 'badge': '[工具]', 'date': '2026-12-22', 'source': 'PyPI', 'title': 'EnvGeo-Seawater 1.3.6：海水同位素与水文数据交互可视化平台', 'url': 'https://pypi.org/project/envgeo-seawater/1.3.6/'}, {'abstract': '该政策与实践综述对比 Skerki Bank 合作、Titanic 保护、北大西洋中脊规划草案与中国深水考古保护区框架四类场景，提出评估转介、空间分析等三条衔接路径，使考古与文化显著性信息进入海洋空间决策。（Frontiers in Marine Science，2026-12-22）', 'badge': '[论文]', 'date': '2026-12-22', 'source': 'Frontiers in Marine Science', 'title': '水下文化遗产纳入海洋评估与空间规划：四类政策场景对比', 'url': 'https://doi.org/10.3389/fmars.2026.2045301'}], 'title': '三、海洋可视化'}, {'en': 'Ocean Data Quality', 'items': [{'abstract': '植被、水文条件与传感器限制使盐沼遥感高程带垂直偏差。该综述系统梳理误差来源并评估植被调整、机器学习与多传感器融合等订正方法，指出订正虽提升精度但跨生态系统可迁移性有限，并提出以高程误差与局地潮差之比衡量不确定性影响的新指标。（Remote Sensing of Environment，2026-12-29）', 'badge': '[论文]', 'date': '2026-12-29', 'source': 'Remote Sensing of Environment', 'title': '沿岸盐沼遥感高程偏差：成因、订正方法与跨生态系统可迁移性限度', 'url': 'https://doi.org/10.1016/j.rse.2026.115851'}, {'abstract': '对比 Envisat 与 CryoSat-2 时期四个公开南极雷达高度计产品族，冬季平均产品间海冰干舷离散度在西威德尔海约 0.10 米、罗斯海与印度洋扇区 0.04–0.05 米，六个扇区均超过季节循环振幅与冬季均值年际范围，产品选择直接传导至海冰厚度估计。（The Cryosphere，2026-12-21）', 'badge': '[论文]', 'date': '2026-12-21', 'source': 'The Cryosphere', 'title': '南极海冰干舷产品间离散度超过季节信号：雪参数 harmonisation 实验', 'url': 'https://doi.org/10.5194/tc-20-7749-2026'}, {'abstract': '该数据集合并韩国波浪信息网 69 站与韩国水道测量院 3 个海洋研究站 1996–2025 年有效波高观测，共 8269717 个值，保留原始 10、30 或 60 分钟间隔并以 UTC 给出，附范围、变化率、尖峰、平线等六类自动检查旗与遵循 QARTOD 约定的终旗，数值不删除。（Zenodo，2026-12-16）', 'badge': '[数据]', 'date': '2026-12-16', 'source': 'Zenodo', 'title': '韩国波浪信息网质控有效波高数据库：8269717 个值带 QARTOD 终旗', 'url': 'https://doi.org/10.5281/zenodo.25308543'}, {'abstract': '基于 2006–2009 年南波罗的海六个光学差异海区 209 个表层水样，检验颗粒后向散射比的光谱变异；混合效应分析证实区域、波长、二者交互与季节均显著，波长无关假设会给辐射传输计算与生物光学解释引入不确定性。（Scientific Reports，2026-12-16）', 'badge': '[论文]', 'date': '2026-12-16', 'source': 'Scientific Reports', 'title': '波罗的海颗粒后向散射比的光谱与区域变异：波长无关假设的误差来源', 'url': 'https://doi.org/10.1038/s41598-026-84555-3'}], 'title': '四、海洋数据质量'}, {'en': 'Ocean Data Processing', 'items': [{'abstract': '该框架以 SWOT KaRIn 250 米分辨率归一化雷达截面与 COAWST 中国海 0.05° 逐时后报配对一万余样本，先以多层感知机反演有效波高，再结合调制传递函数由雷达截面谱反演一维波谱，物理约束嵌入第二级网络。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-23）', 'badge': '[论文]', 'date': '2026-12-23', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'title': 'SWOT 成像高度计一维波谱深度学习反演：中国海一万余匹配样本', 'url': 'https://doi.org/10.1109/tgrs.2026.3767005'}, {'abstract': '单视角 GNSS-R 延迟多普勒图风向反演约束弱、易镜像模糊。该框架以多普勒质心为几何条件方向特征，用计入风况与观测几何的地球物理模式函数参数化其方向响应，再把双星观测的局地函数在统一绝对风向空间联合约束以消除模糊。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-24）', 'badge': '[论文]', 'date': '2026-12-24', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'title': '星载 GNSS-R 海面风向去模糊：空间解耦双星联合约束', 'url': 'https://doi.org/10.1109/tgrs.2026.3767721'}, {'abstract': 'GDR-POM 数据集以 OC-CCI v6.0 海色与 Copernicus 再分析物理变量为输入，用约 3110 个现场匹配样本训练高斯过程回归反演颗粒有机碳与有机氮，1998–2023 年 4 公里日尺度；离散余弦变换惩罚最小二乘填补后全球海洋日有效像元覆盖由 17.03% 升至 70.49%。（Earth System Science Data，2026-12-23）', 'badge': '[数据]', 'date': '2026-12-23', 'source': 'Earth System Science Data', 'title': '全球日尺度颗粒有机碳氮重建数据集：覆盖率由 17% 提升至 70%', 'url': 'https://doi.org/10.5194/essd-18-9823-2026'}, {'abstract': '该广义谱聚类框架应用于全球 Argo 数据集，并结合 FTLE、LAVD 等动力系统诊断，得到 1 公里深度相干水团簇，揭示南极绕极流、阿古拉斯、赤道流、湾流与黑潮的强混合特征，以及北冰洋、阿拉伯海、孟加拉湾等海域的混合抑制。（Journal of Geophysical Research: Oceans，2026-12-28）', 'badge': '[论文]', 'date': '2026-12-28', 'source': 'Journal of Geophysical Research: Oceans', 'title': 'Argo 全球水团相干聚类：广义谱聚类刻画 1 公里深度输运格局', 'url': 'https://doi.org/10.1029/2025jc023765'}], 'title': '五、海洋数据处理'}, {'en': 'Data Management and Sharing', 'items': [{'abstract': '现行海洋治理主要依赖功利主义伦理与工具价值。该研究综述六种伦理理论与工具、内在、关系三类价值取向，分析其与现有治理概念政策的衔接，提出以伦理为先的设计路径与四种愿景实践，支撑更包容的海洋政策。（npj Ocean Sustainability，2026-12-22）', 'badge': '[论文]', 'date': '2026-12-22', 'source': 'npj Ocean Sustainability', 'title': '海洋治理的伦理意识构建：六种伦理理论与三类价值取向', 'url': 'https://doi.org/10.1038/s44183-026-00267-1'}, {'abstract': '该研究以 22 位专家访谈与共创因果回路图解析多金属结核采矿的决策环境，识别经济政治需求、社会生态治理争议与知识生产三个强化子系统，并指出以监管严格性、阈值与适应性治理为核心的管护动态。（Marine Policy，2026-12-23）', 'badge': '[论文]', 'date': '2026-12-23', 'source': 'Marine Policy', 'title': '国家管辖外深海采矿决策图景：22 位专家访谈与因果回路图', 'url': 'https://doi.org/10.1016/j.marpol.2026.107402'}, {'abstract': 'FAIR 原则之外，生态学开放数据再利用带来公平与伦理的连带后果，并影响科学质量。该文梳理奖励数据采集者、改善归档、加强合作与控制等既有方案的不足，提出数据再利用参与与归属模型 DREAM，并主张包容性署名结合分级或受限访问。（Journal of Applied Ecology，2026-12-28）', 'badge': '[论文]', 'date': '2026-12-28', 'source': 'Journal of Applied Ecology', 'title': '比 FAIR 更公平：开放数据需要包容与伦理的再利用机制', 'url': 'https://doi.org/10.1111/1365-2664.70717'}], 'title': '六、数据管理与共享'}, {'en': 'Open Cruises and Expeditions', 'items': [{'abstract': '12 月 25 日深海一号携蛟龙号从深圳蛇口起航，搭载 7 个国家和地区约 20 位科学家，赴中印度洋执行中国大洋 101 航次，围绕洋中脊热液区、海山与断裂带典型生境开展综合调查，样品和数据按约定共享；航次为数字化深海典型生境大科学计划第二个国际合作航次。（佛山新闻传媒中心，2026-12-25）', 'badge': '[航次]', 'date': '2026-12-25', 'source': '佛山新闻传媒中心', 'title': '中国大洋 101 航次从深圳起航：蛟龙号赴中印度洋约 50 天', 'url': 'https://www.foshanplus.cn/news/1091040.html'}, {'abstract': '该研究以南海北部神狐峡谷上下段两台海底地震仪 34 天连续波形与 14 天海底静水压力数据，识别 2377 个短时事件，主频集中于 6–8 赫兹与 12–15 赫兹，分析其与海底甲烷渗漏活动及压力变化的联系。（Geophysical Journal International，2026-12-24）', 'badge': '[论文]', 'date': '2026-12-24', 'source': 'Geophysical Journal International', 'title': '神狐峡谷海底甲烷渗漏的地震信号：双海底地震仪 34 天连续观测', 'url': 'https://doi.org/10.1093/gji/ggag552'}, {'abstract': '2019/2020 年南半球夏季沿 GO-SHIP/WOCE 断面在中印度洋与邻近南大洋开展全水深稳定氧同位素观测，刻画其随水团的空间结构；凯普达恩利底层水同位素值显著低于周边南极底层水，显示陆架来源气象水比例更高。（Journal of Geophysical Research: Oceans，2026-12-25）', 'badge': '[论文]', 'date': '2026-12-25', 'source': 'Journal of Geophysical Research: Oceans', 'title': '印度洋与南大洋断面氧同位素全水深观测：GO-SHIP 55/80°E 断面', 'url': 'https://doi.org/10.1029/2026jc024806'}, {'abstract': '该报告为 Falkor (too) 号智利边缘峡谷、热液与冷泉科学航次的最终考察报告，航次 2024 年 10 月 11 日自瓦尔帕莱索出发、12 月 5 日抵蓬塔阿雷纳斯，报告于 2026-12-21 在 Zenodo 发布。（Zenodo，2026-12-21）', 'badge': '[报告]', 'date': '2026-12-21', 'source': 'Zenodo', 'title': 'Schmidt Ocean 智利边缘峡谷热液冷泉航次最终报告发布', 'url': 'https://doi.org/10.5281/zenodo.25501354'}], 'title': '七、开放航次与科考'}, {'en': 'Ocean Data Centers', 'items': [{'abstract': '自然资源部与青岛市共建的全国首个海洋大数据应用中心已汇聚 26 家部市单位 600 项海洋数据目录，发布海洋公共数据分类分级、目录编制两项团体标准；海数通平台落地 18 项核心功能与数据自动路由机制，已支撑 3 个应用场景数据安全流通。（齐鲁网，2026-12-18）', 'badge': '[动态]', 'date': '2026-12-18', 'source': '齐鲁网', 'title': '青岛海洋大数据应用中心与海数通平台：600 项目录与 18 项核心功能', 'url': 'https://news.iqilu.com/shandong/shandonggedi/20261218/5972532.shtml'}, {'abstract': 'Copernicus Marine 产品路线图 12 月 22 日更新，新增北大西洋平均海水 pH 海洋监测指标，区域平均 pH 年序列覆盖 1985–2024 年，由全球表层碳产品网格计算，数据集名为 omi_health_ph_atlantic_carbon_ph_area_averaged。（Copernicus Marine Service，2026-12-22）', 'badge': '[数据]', 'date': '2026-12-22', 'source': 'Copernicus Marine Service', 'title': 'Copernicus Marine 新增北大西洋海水 pH 监测指标：1985–2024 年序列', 'url': 'https://marine.copernicus.eu/user-corner/product-roadmap/transition-information?roadmap_category=OMI'}, {'abstract': '多数海洋气候指标源于研究项目，限制了连续、可追溯、及时的信息供给。该文指出业务化需系统转型至持续服务，观测、数据管理与处理流程应例行快速更新、透明维护、质量控制并可靠及时交付，并梳理及时气候质量观测获取等关键障碍。（Advances in Atmospheric Sciences，2026-12-21）', 'badge': '[论文]', 'date': '2026-12-21', 'source': 'Advances in Atmospheric Sciences', 'title': '海洋气候监测从研究走向业务：持续、可追溯与及时服务的转型路径', 'url': 'https://doi.org/10.1007/s00376-026-6677-1'}], 'title': '八、海洋数据中心'}, {'en': 'Tools and Code Resources', 'items': [{'abstract': 'Samudra 是全球海洋仿真器，可再现海面高度、水平流速、温度与盐度的全深度关键变量；0.5.0 版于 2026-12-30 发布至 PyPI，提供训练与评估海洋模式仿真器的命令行与 Python 库接口，含公开 2° OM4 数据的快速上手流程。（PyPI，2026-12-30）', 'badge': '[工具]', 'date': '2026-12-30', 'source': 'PyPI', 'title': 'PyPI samudra 0.5.0：全球海洋模式仿真器训练与评估包', 'url': 'https://pypi.org/project/samudra/0.5.0/'}, {'abstract': '该包以 Rust 并行核心检测一至四维海洋标量变量的上下尾极端，对海温对应海洋热浪与海洋冷事件，同一引擎适用于盐度、pH、溶解氧、二氧化碳与叶绿素，支持站点序列至全球格点与深度分辨再分析；1.0.0 版于 2026-12-30 发布。（PyPI，2026-12-30）', 'badge': '[工具]', 'date': '2026-12-30', 'source': 'PyPI', 'title': 'PyPI marine-extremes 1.0.0：Rust 加速的海洋极端事件检测包', 'url': 'https://pypi.org/project/marine-extremes/1.0.0/'}, {'abstract': '该包以 TEOS-10 吉布斯函数方法计算海水与海冰性质，面向使用 Python 的海洋学家、气候科学家与工程师，支持 CPython 3.11 及以上单 abi3 轮子，底层调用 Rust crate；0.1.2 版于 2026-12-17 发布至 PyPI。（PyPI，2026-12-17）', 'badge': '[工具]', 'date': '2026-12-17', 'source': 'PyPI', 'title': 'PyPI pyrmathteos10 0.1.2：TEOS-10 海水与海冰性质计算包', 'url': 'https://pypi.org/project/pyrmathteos10/0.1.2/'}], 'title': '九、工具与代码资源'}]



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
