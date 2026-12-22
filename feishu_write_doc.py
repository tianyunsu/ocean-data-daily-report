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
SECTIONS = [{'title': '一、海洋人工智能', 'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'title': '海底沙波脊线自动提取：多尺度差分融合加地形形态分析', 'badge': '[论文]', 'abstract': '传统海底沙波脊线提取依赖人工交互、多尺度特征融合不足且易受曲率场计算异常影响。该方法整合多尺度差分融合模型、差分增强融合模型与地形形态分析，以台湾浅滩 5 米分辨率数字高程模型为实验数据自动提取脊线。（Frontiers in Marine Science，2026-12-21）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.2068150', 'date': '2026-12-21'}, {'title': '气候态锚定的高分辨率海洋热浪检测：扩散重建 Himawari 海温至 0.02°', 'badge': '[论文]', 'abstract': '热红外海温空间细但受云影响、记录短，长时完整海温记录又较粗，难以定义高分辨率热浪基线。该框架以扩散生成模型重建 0.02° 日 Himawari 海温，以 OSTIA 提供大尺度背景与长期气候态阈值，再做热浪重检测，无需数十年高分辨率记录。（IEEE Transactions on Geoscience and Remote Sensing，2026-12-16）', 'source': 'IEEE Transactions on Geoscience and Remote Sensing', 'url': 'https://doi.org/10.1109/tgrs.2026.3764447', 'date': '2026-12-16'}, {'title': 'SACNet 尺度感知 SAR 船舶检测：注意力下采样保小目标', 'badge': '[论文]', 'abstract': 'SAR 船舶检测中下采样易丢失小目标、全局上下文又不足。SACNet 以轻量空间—通道注意力下采样模块保留关键空间与通道信息，再以全局—局地感知模块融合多尺度特征，面向多尺度船舶的定位与识别。（IEEE Geoscience and Remote Sensing Letters，2026-12-09）', 'source': 'IEEE Geoscience and Remote Sensing Letters', 'url': 'https://doi.org/10.1109/lgrs.2026.3761820', 'date': '2026-12-09'}, {'title': '海底巨砾分割从测深栅格到调查尺度粒径分布', 'badge': '[论文]', 'abstract': '波罗的海南部软底海域的地质硬基质是生物多样性热点，但多波束测深中巨砾的像素级开源分割方法缺失。该研究以 nnU-Net 与随机森林 APOC-25 在多波束测深数据上训练巨砾分割，产出调查尺度的粒径分布。（Science of Remote Sensing，2026-12-16）', 'source': 'Science of Remote Sensing', 'url': 'https://doi.org/10.1016/j.srs.2026.100562', 'date': '2026-12-16'}, {'title': 'AI 渔业监测的问责框架：看见非法捕捞不等于能执法', 'badge': '[论文]', 'abstract': 'AI 能揭示海洋保护区内的捕捞活动，但监管行动还取决于机构如何解释与回应。该研究结构化比较阿森松岛、特里斯坦-达库尼亚与加拉帕戈斯海洋保护区，归纳离岸监测伙伴、外部分析支持本地执法、法定信息产品等制度配置。（Frontiers in Marine Science，2026-12-21）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.2036339', 'date': '2026-12-21'}]}, {'title': '二、海洋数字孪生', 'en': 'Ocean Digital Twin', 'items': [{'title': '韩国耦合地球系统弱耦合海气同化：同化周期内交换界面信息', 'badge': '[论文]', 'abstract': '韩国综合模式自 2020 年业务运行，正扩展为大气—陆面—海洋—海冰耦合系统。该研究建立弱耦合资料同化，在同化周期内交换海气界面信息，并与非耦合同化对比，评估耦合能否减少界面不一致、改善中短期至延伸期预报。（Monthly Weather Review，2026-12-21）', 'source': 'Monthly Weather Review', 'url': 'https://doi.org/10.1175/mwr-d-26-0125.1', 'date': '2026-12-21'}, {'title': '地中海风暴潮 45 年后报：3 公里 Delft3D 以高分辨率大气强迫驱动', 'badge': '[论文]', 'abstract': '该研究以约 3 公里结构网格 Delft3D 水动力模式生成地中海 1979–2023 年风暴潮后报，由约 10 公里 WRF 逐小时 10 米风与海平面气压驱动，并以沿岸 68 个验潮站记录验证。（Applied Ocean Research，2026-12-12）', 'source': 'Applied Ocean Research', 'url': 'https://doi.org/10.1016/j.apor.2026.105382', 'date': '2026-12-12'}, {'title': '北太平洋四维变率：1/12° 再分析三维 EOF 揭示次表层模态', 'badge': '[论文]', 'abstract': '热带与北太平洋变率研究多看表层，忽略物理与生态上重要的次表层。该研究用 1994–2021 年 1/12° 全球海洋再分析，以三维经验正交函数分析北太平洋约 500 米以浅温度变率的前导模态及其区域影响。（arXiv，2026-12-17）', 'source': 'arXiv', 'url': 'https://doi.org/10.48550/arxiv.2612.29575', 'date': '2026-12-17'}, {'title': '东北大西洋海洋热浪时空格局：TOPAZ 再分析 1991–2025', 'badge': '[论文]', 'abstract': '该研究用 TOPAZ 再分析 1991–2025 年逐日海温，量化北海、挪威海与巴伦支海表层海洋热浪的空间特征、时间趋势与主导模态，并评估其与大尺度气候变率的联系及挪威特别重要脆弱区的暴露。（Ocean Science，2026-12-21）', 'source': 'Ocean Science', 'url': 'https://doi.org/10.5194/os-22-4049-2026', 'date': '2026-12-21'}]}, {'title': '三、海洋可视化', 'en': 'Ocean Visualization', 'items': [{'title': '气候模式高估温带海洋热浪空间足迹：中尺度破碎化未分辨', 'badge': '[论文]', 'abstract': '海洋热浪的空间结构决定生态暴露，但气候模式中的表征仍受约束不足。标准分辨率配置系统性高估温带海洋热浪空间尺度，与中尺度破碎化分辨不足一致；更高分辨率缩短去相关尺度，使模拟更接近观测。（Nature Climate Change，2026-12-16）', 'source': 'Nature Climate Change', 'url': 'https://doi.org/10.1038/s41558-026-02818-3', 'date': '2026-12-16'}, {'title': 'NOAA El Niño 指数看板新增 5 条序列：潜流、极涡与三区纬向风', 'badge': '[数据]', 'abstract': 'NOAA 物理科学实验室 El Niño 指数看板新增赤道潜流、平流层极涡，以及 850 hPa 西、中、东三区平均纬向风共 5 条时间序列，用于跟踪当前海气事件进程并与历史事件对比。（NOAA Physical Sciences Laboratory，2026-12-10）', 'source': 'NOAA Physical Sciences Laboratory', 'url': 'https://psl.noaa.gov/data/notices/', 'date': '2026-12-10'}, {'title': '无人平台多波束 LiDAR 海浪感知：水槽验证波高周期波向', 'badge': '[论文]', 'abstract': '非接触海浪表征可支持移动海事与无人作业而无需水中传感器。该研究在受控水槽中以两台旋转多波束 LiDAR 点云经配准、滤波与曲面重建，估计有效波高、峰值周期与主波向，并比较三种早期融合策略。（ISPRS Archives，2026-12-14）', 'source': 'ISPRS Archives', 'url': 'https://doi.org/10.5194/isprs-archives-l-2-w1-2026-145-2026', 'date': '2026-12-14'}, {'title': '鲸载 CTD 揭示数据稀疏海域中尺度涡上层结构', 'badge': '[论文]', 'abstract': '中尺度涡三维结构观测受后勤限制，南大洋等偏远海域数据缺口大。该研究用 2023–2024 年布放在南露脊鲸上的 CTD 标签获取涡结构原位测量，扩展了数据稀疏海域的观测系统。（Deep Sea Research Part I，2026-12-11）', 'source': 'Deep Sea Research Part I', 'url': 'https://doi.org/10.1016/j.dsr.2026.104795', 'date': '2026-12-11'}]}, {'title': '四、海洋数据质量', 'en': 'Ocean Data Quality', 'items': [{'title': '环境分层时空嵌套交叉验证：随机重采样低估海洋机器学习误差', 'badge': '[论文]', 'abstract': '对聚类、时空自相关的海洋数据随机重采样会低估样本外误差。该框架把每个环境层拆到空间不重叠的折中、内层季节镜像，以黑海溶解氧（再分析配 BGC-Argo、LightGBM）评估，显示随机重采样低估了真实误差。（Ecological Informatics，2026-12-17）', 'source': 'Ecological Informatics', 'url': 'https://doi.org/10.1016/j.ecoinf.2026.104198', 'date': '2026-12-17'}, {'title': '残差自适应 Huber 损失做稳健海底地形反演', 'badge': '[论文]', 'abstract': '船载测深参考数据含仪器异常与恶劣海况造成的离群值与测量误差，激进清洗又会删掉有效观测。该研究提出残差自适应 Huber 损失优化方法，在保留有效信息的同时抑制离群值对海底地形反演精度的影响。（Marine Geodesy，2026-12-09）', 'source': 'Marine Geodesy', 'url': 'https://doi.org/10.1080/01490419.2026.2768315', 'date': '2026-12-09'}, {'title': '滑翔机 CTD 盐度水槽瓶样校正：布放回收免科考船定标', 'badge': '[论文]', 'abstract': '滑翔机 CTD 电导池在工厂校准之间漂移，表现为盐度偏移，新校准传感器在运输存放中也会产生偏移。常规瓶样或船载 CTD 定标需科考船、成本高且难排期；该研究提出水槽瓶样校正，在布放与回收时确定偏移。（Frontiers in Marine Science，2026-12-21）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.1993387', 'date': '2026-12-21'}, {'title': 'nrtqc-diff v0.29.2：Copernicus 现场剖面近实时 QC 标志差异看板', 'badge': '[工具]', 'abstract': '该静态仪表盘对比 Copernicus Marine 现场 CTD 剖面随附的近实时 QC 标志与 nrtqclib 对同一观测计算的标志差异，构建链以 Python 生成小体积 parquet、Quarto 站点在浏览器端用 DuckDB WASM 查询，发布包 563.7 kB。（Zenodo，2026-12-13）', 'source': 'Zenodo', 'url': 'https://zenodo.org/records/25155482', 'date': '2026-12-13'}]}, {'title': '五、海洋数据处理', 'en': 'Ocean Data Processing', 'items': [{'title': '可解释跨传感器高分辨率海温重建：Landsat 以 Sentinel-3 为参照', 'badge': '[论文]', 'abstract': '河口近岸细尺度热变率需要高分辨率海温，公里级产品不够。该研究在珠江口整合 Landsat-8/9 TIRS 一级观测与质控后的 Sentinel-3 SLSTR 海温，构建 2234 个匹配样本，做可解释的跨传感器海温重建。（Frontiers in Marine Science，2026-12-16）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.2040691', 'date': '2026-12-16'}, {'title': '多尺度小波卷积生成对抗网络重建地震数据', 'badge': '[论文]', 'abstract': '地震采样不足引入混叠伪影、降低成像质量。MS-WTCGAN 以小波卷积层捕获多尺度频率特征，生成器结合 U-Net 与残差块，用重建、结构相似、对抗与全变分联合损失优化缺失道重建。（Geophysical Journal International，2026-12-12）', 'source': 'Geophysical Journal International', 'url': 'https://doi.org/10.1093/gji/ggag539', 'date': '2026-12-12'}, {'title': 'Copernicus GlobCurrent 升至 1/8°：新增潮流分量与不确定度', 'badge': '[数据]', 'abstract': '新版 MULTIOBS_GLO_PHY_UV_3D_MYNRT_015_003 以 1/8° 分辨率替代旧 1/4° 产品，新增 6 个数据集，总流速加入 FES-2022 潮流分量，表层与 15 米层同时给出地转、Ekman、潮流分量及不确定度；近实时双分发至 1 月 14 日，下载脚本须改数据集名。（Copernicus Marine Service，2026-12-17）', 'source': 'Copernicus Marine Service', 'url': 'https://marine.copernicus.eu/user-corner/product-roadmap/transition-information?text=MULTIOBS_GLO_PHY_MYNRT_015_003', 'date': '2026-12-17'}, {'title': '水下到空气成像重建综述：动态水气界面的折射畸变校正', 'badge': '[论文]', 'abstract': '水下相机透过动态水气界面观测水上目标时，随机表面波动造成时空变化的折射畸变。该综述把现有方法分为物理建模、时间序列、结构光辅助与学习四类，指出物理方法经界面估计与逆光线追踪可解释，但精度强依赖表面法向估计。（Frontiers in Marine Science，2026-12-11）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.2040324', 'date': '2026-12-11'}]}, {'title': '六、数据管理与共享', 'en': 'Data Management and Sharing', 'items': [{'title': '海洋核算全球盘点：68 项倡议、50 国，约束在制度不在技术', 'badge': '[论文]', 'abstract': '海洋可持续性度量承诺增多，但多数国家缺系统框架跟踪海洋资产。该研究以国民账户与环境经济核算标准适配海洋情境，做首次全球盘点：50 国 68 项倡议与 7 项区域努力，实施不均且约束主要在制度而非技术。（npj Ocean Sustainability，2026-12-20）', 'source': 'npj Ocean Sustainability', 'url': 'https://doi.org/10.1038/s44183-026-00260-8', 'date': '2026-12-20'}, {'title': 'OBIS 上线格鲁吉亚黑海沿岸浮游与底栖数据集', 'badge': '[数据]', 'abstract': '数据集含 Poti、Kobuleti、Gonio 3 站位 2012–2014 年浮游植物、浮游动物与底栖记录，共 396 条提交、381 条接受、37 个分类单元，由 SeaDataNet 记录转 Darwin Core 供 EurOBIS 与 EMODnet Biology 使用，CC-BY 4.0；页面同时披露深度单位矛盾与坐标不确定度缺失。（OBIS，2026-12-18）', 'source': 'OBIS', 'url': 'https://obis.org/dataset/dd811fa3-0de4-41f7-8bdc-890ee99f3508', 'date': '2026-12-18'}, {'title': '海域分层立体利用通知：7 类用海原则上立体设权', 'badge': '[政策]', 'abstract': '自然资源部印发自然资规〔2026〕10号，除填海造地外，新设立和续期的跨海桥梁、海上风电、海上光伏、温冷排水、养殖、海底电缆管道、海底隧道 7 类用海原则上须分层立体设权，并要求三维地籍调查、不动产单元代码一码关联共享数据、纳入国土空间规划一张图。（自然资源部，2026-12-10）', 'source': '自然资源部', 'url': 'https://www.csgpc.org/detail/28485.html', 'date': '2026-12-10'}]}, {'title': '七、开放航次与科考', 'en': 'Open Cruises and Expeditions', 'items': [{'title': 'MOSAiC 中央北冰洋微生物群落：组成稳定与季节专化', 'badge': '[论文]', 'abstract': 'MOSAiC 考察 2019–2020 年随 Polarstern 号穿越中央北冰洋漂移。该研究以 16S/18S 宏条形码表征北极浮游原核与真核微生物多样性及对环境变率的时间响应，发现高分类层级组成高度稳定。（Elementa，2026-12-09）', 'source': 'Elementa: Science of the Anthropocene', 'url': 'https://doi.org/10.1525/elementa.2025.00132', 'date': '2026-12-09'}, {'title': 'Scripps 获 1500 万美元资助拟布放约 50 台 Deep Argo', 'badge': '[动态]', 'abstract': '资助总额 1500 万美元，用于深海监测、环境 DNA 调查与冰川研究，其中约 50 台 Deep Argo 浮标可下潜至 6000 米测温盐压，由 Scripps、WHOI 与 NOAA PMEL 布放、NOAA 负责数据管理，优先覆盖当前无观测海域。（Maritime Technology Review，2026-12-10）', 'source': 'Maritime Technology Review', 'url': 'https://maritimetechnologyreview.com/posts/15m-scripps-grant-unlocks-deep-ocean-climate-secrets/', 'date': '2026-12-10'}, {'title': '南大洋 Redfield 化学计量系统偏离：数据约束重建碳与营养盐场', 'badge': '[论文]', 'abstract': 'Redfield 范式长期用于估算海洋生产力与碳循环，但元素化学计量随区域季节变化、南大洋尤甚。该框架独立重建碳与营养盐浓度场、不预设固定比值，应用于南大洋系泊与 BGC-Argo 观测，揭示广泛偏离经典比值。（Scientific Reports，2026-12-12）', 'source': 'Scientific Reports', 'url': 'https://doi.org/10.1038/s41598-026-84337-x', 'date': '2026-12-12'}, {'title': 'BGC-Argo 与夏威夷时间序列网页整合揭示 ALOHA 站温跃层脱氧', 'badge': '[论文]', 'abstract': '海洋脱氧评估需组合异构分布式观测。该研究以浏览器工作流 webODV 整合 BGC-Argo 浮标与夏威夷海洋时间序列长期记录，分析 1988 年以来主站 ALOHA 附近温跃层脱氧的相干变化。（Frontiers in Marine Science，2026-12-14）', 'source': 'Frontiers in Marine Science', 'url': 'https://doi.org/10.3389/fmars.2026.1973657', 'date': '2026-12-14'}]}, {'title': '八、海洋数据中心', 'en': 'Ocean Data Centers', 'items': [{'title': '广东湾数平台阳江专区上线：上架 41 套数据集聚焦海上风电', 'badge': '[动态]', 'abstract': '阳江专区为全省首批 8 个地市专区之一，聚焦海上风电与绿色能源，归集风电场运行、海上气象海况等数据，已上架数据集 41 套、数据资源 23 项、标准规范 2 个、工具 2 个，提供供给、核验、标注、测评、流通全链条服务。（阳江日报，2026-12-13）', 'source': '阳江日报', 'url': 'https://www.yjrb.com.cn/content/c358780.html', 'date': '2026-12-13'}, {'title': '13 个冬季深度感知北极海冰发射率数据集：AMSR2 神经网络反演', 'badge': '[论文]', 'abstract': '被动微波可全天候监测北极海冰，但常规发射率产品假设表面发射，低频辐射实际来自非等温次表层。该数据集给出 2012–2025 年冬季低频海冰发射率与对应发射温度，以神经网络算法反演微波发射层。（Earth System Science Data，2026-12-18）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-9715-2026', 'date': '2026-12-18'}, {'title': '无人船 GNSS-A 高精度海底大地测量：强流区作业能力提升', 'badge': '[论文]', 'abstract': 'GNSS 声学定位是唯一能以厘米级精度探测海底绝对地壳形变的方法，但海面平台作业能力限制观测频率。该研究开发高作业能力无人水面艇的 GNSS-A 观测技术，面向高速海流区域提高观测频次。（Scientific Reports，2026-12-10）', 'source': 'Scientific Reports', 'url': 'https://doi.org/10.1038/s41598-026-81504-y', 'date': '2026-12-10'}]}, {'title': '九、工具与代码资源', 'en': 'Tools and Code Resources', 'items': [{'title': 'PyPI radcalnet-oc 1.3.0：海洋水色卫星定标验证辐射传输包', 'badge': '[工具]', 'abstract': '该包将 AERONET-OC 站位实测离水辐亮度经辐射传输查找表传播至大气层顶，输出 350–2500 纳米高光谱反射率并可卷积至 Sentinel-2/3、Landsat 等波段；完整查找表约 900 MB，首次使用时从 Zenodo 下载校验。（PyPI，2026-12-12）', 'source': 'PyPI', 'url': 'https://pypi.org/project/radcalnet-oc/1.3.0/', 'date': '2026-12-12'}, {'title': 'PyPI xvortices 0.3.0：移动涡旋柱坐标诊断包', 'badge': '[工具]', 'abstract': '基于 xarray 的移动涡旋诊断包把经纬网格数据插值到随涡旋移动的柱坐标系，适用于中尺度涡、海洋环流与热带气旋，含轨迹运动与运动切变相对坐标旋转，核心插值由 Rust 扩展加速。（PyPI，2026-12-13）', 'source': 'PyPI', 'url': 'https://pypi.org/project/xvortices/0.3.0/', 'date': '2026-12-13'}, {'title': 'PyPI copernicusmarine-delivery 1.1.0：数据生产者汇交上传工具', 'badge': '[工具]', 'abstract': '面向数据生产者的命令行与 Python 库，用于向 Copernicus Marine 数据商店上传数据，上传后经验证发布至数据湖，支持提交上传与删除交付并查询状态，是数据汇交侧官方工具链一环。（PyPI，2026-12-14）', 'source': 'PyPI', 'url': 'https://pypi.org/project/copernicusmarine-delivery/1.1.0/', 'date': '2026-12-14'}]}]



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
