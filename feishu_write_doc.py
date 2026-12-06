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
SECTIONS = [{'title': '一、海洋人工智能', 'en': 'Ocean AI / Marine Artificial Intelligence', 'items': [{'title': 'OceanCBM：首个时空海洋概念瓶颈模型，用地转流体力学概念层诊断海洋热浪前兆的形成机制', 'badge': '[会议]', 'abstract': '极端海洋现象不仅难以预测、也难以诊断：预报准确并不揭示其物理驱动。OceanCBM 是首个面向时空预测与海洋动力机制 interrogation 的概念瓶颈模型，以混合监督预测混合层热含量（海洋热浪的关键前兆），信息被强制经由一层由地转流体力学导出的预设概念与一个「自由」概念传递，在不施加过强约束的前提下注入软物理结构；自由概念同时正则化概念预测并吸收残余物理过程。集成初始化实验显示，混合监督能学到一致的机制表征，而仅预测或仅预设的基线学到的隐结构高度不稳定。（NeurIPS 2026 主会 Spotlight，会议 2026-12-06 开幕；预印本 arXiv:2605.12639 首发 2026-05-12，虚拟页 2026-12-03 更新）', 'source': 'NeurIPS 2026', 'url': 'https://nips.cc/virtual/2026/poster/150573', 'date': '2026-12-06'}, {'title': '事件中心感知：多模态大模型把水下声呐弱信号流重构为结构化事件，正事件召回从 0.041 提升至 0.914', 'badge': '[会议]', 'abstract': '水下成像声呐、低能见度热视频等物理传感流弱、噪、不完整，有用证据在时间上稀疏分布，任务目标是重构具有物理意义的事件而非逐帧分析。该工作以事件中心感知把传感流映射为带时间支撑、空间上下文、方向、计数与量级的结构化事件，并用共享事件表示连接智能体推理与轻量事件对齐适配：前沿多模态大模型以智能体工作流做局部检视与跨窗证据整合，紧凑模型以事件对齐适配让弱观测参与事件预测。声呐基准上，适配后正事件召回由 0.041 提升至 0.914，归一化事件误差由 0.973 降至 0.335。（NeurIPS 2026 主会，会议 2026-12-06 开幕；虚拟页首发 2026-09-25、2026-11-24 更新）', 'source': 'NeurIPS 2026', 'url': 'https://neurips.cc/virtual/2026/poster/153700', 'date': '2026-12-06'}, {'title': '深度学习降尺度是否改变次季节—季节预报技巧：UFS 中期回算的系统评估', 'badge': '[论文]', 'abstract': '业务用户需要的往往不是全球指标的抽象改善，而是更细尺度上可解释、可行动的预报。该文系统评估深度学习降尺度是否以及如何影响次季节—季节（S2S）预报表现：统一预报系统（UFS）中期次季节回算在第 1 至第 4 周对温度与水汽压差保持一致的预报技巧，风速预报周间一致但高值与变率表征不足。结论是 UFS 次季节预报可支撑野火场景的热量与湿度决策，但风场表征仍是短板，降尺度的收益需按变量与用途分别检验。（Artificial Intelligence for the Earth Systems，2026-11-25）', 'source': 'Artificial Intelligence for the Earth Systems', 'url': 'https://doi.org/10.1175/aies-d-26-0020.1', 'date': '2026-11-25'}, {'title': 'Nature Reviews Earth & Environment 综述：人工智能与机器学习用于短中期天气预报的发展与可信度挑战', 'badge': '[论文]', 'abstract': '传统数值天气预报在提高空间分辨率、扩大集合规模时面临计算成本约束。该综述总结 AI 与机器学习在短中期天气预报中的发展与应用，系统讨论 AI 天气预报系统的演进、与传统模式的集成方式，以及准确性、可靠性与可信度方面的挑战。综述对象为天气预报而非海洋专论，但其关于 AI 预报可信度评估与模式集成的讨论对海洋 AI 预报的方法迁移有直接参考价值。（Nature Reviews Earth & Environment，2026-11-25）', 'source': 'Nature Reviews Earth & Environment', 'url': 'https://www.nature.com/articles/s43017-026-00849-0', 'date': '2026-11-25'}, {'title': '我国首艘极地远洋 AI 探鱼无人艇研制成功：5.7 米艇体、48 小时续航，AI 声呐自主侦测鱼群并回传', 'badge': '[动态]', 'abstract': '上海海洋大学与中水集团远洋股份有限公司联合研制的极地远洋 AI 探鱼无人艇于 12 月 2 日正式发布。无人艇长 5.7 米、续航 48 小时、最大航速 25 节，可在 4 级海况安全航行，集成高精定位、多传感器融合导航、AI 声呐探鱼、边缘计算与卫星通信，能在远洋极地复杂海况下全自主巡航、远距离精准侦测鱼群并实时回传数据。艇载渔业 AI 模型可在强噪声、目标特征多变环境下自动识别鱼群分布与栖息深度、量化评估生物资源规模，提前离船侦查并引导母船精准下网，替代母船大量无效巡航以降低燃油消耗与碳排放。（科技日报，2026-12-03）', 'source': '科技日报', 'url': 'https://www.ncsti.gov.cn/kjdt/kjrd/202612/t20261203_267268.html', 'date': '2026-12-03'}]}, {'title': '二、海洋数字孪生', 'en': 'Ocean Digital Twin', 'items': [{'title': '改进的局地时空海表高度（LST-SSH）模型：优化海表参考面填补 ICESat-2 ATL10 数据空缺，年有效观测增加 55.16%', 'badge': '[论文]', 'abstract': '总海冰干舷是海冰厚度反演与极地气候监测的关键量，但 ICESat-2 标准 ATL10 产品以分段线性回归估计局地海表高度，造成干舷反演的严重空间不连续；当分析窗缺乏有效开阔水冰间水道样本时，ATL10 会删除整段干舷数据，形成大面积空间空缺。该文构建三模块局地时空海表高度（LST-SSH）模型，不直接插值干舷、而是优化冰高转换的海表参考基准：填补了 2019 年 7 月 9–26 日的关键数据空缺，年有效观测数增加 55.16%；与 Operation IceBridge 数据验证相比，平均偏差降低 39.97%、平均绝对误差降低 10.91%，与官方 ATL10 产品多数月份 R² 高于 0.85，并剔除物理上不合理的极端干舷异常值。（International Journal of Digital Earth，2026-12-02）', 'source': 'International Journal of Digital Earth', 'url': 'https://doi.org/10.1080/17538947.2026.2773194', 'date': '2026-12-02'}, {'title': '陆海耦合模式 + 遥感验证：珠江口 2002—2020 年藻华减弱由陆源总磷通量下降驱动', 'badge': '[论文]', 'abstract': '沿海藻华受复杂陆海相互作用驱动，构成全球生态威胁。该文构建陆海耦合建模框架，把三角洲河流作为关键过渡带，定量陆源水与营养盐通量，研究珠江口 2002—2020 年藻华动力学。模式揭示陆源溶解无机氮与磷酸盐的持续输入，而研究期内珠江口藻华严重程度呈下降趋势，主要由珠江流域污水处理加强与植树造林带来的陆源总磷通量减少所驱动；遥感观测为模式验证提供了低成本手段。（Water Resources Research，2026-11-30）', 'source': 'Water Resources Research', 'url': 'https://doi.org/10.1029/2026wr043609', 'date': '2026-11-30'}, {'title': '深海结核采集仿真框架：数字资产解耦 + 机器人中心流式加载，峰值内存降低 77.8%', 'badge': '[论文]', 'abstract': '深海多金属结核采集需要在大面积海床上持续作业，昂贵且难以重复的海上试验使仿真成为比较采集方案的重要手段。该文提出数字资产解耦：接触关键的机器人部件用 CAD 模型保证几何与运动学精度，大量环境物体由 AI 辅助三维生成并简化缩放；机器人中心流式加载只激活邻近物体、同时保留全局结核记录，避免全场加载的内存压力与局部加载丢失结核身份和采集状态的问题。在理想化移动采集规则下，流式加载复现了全场景捕获历史，峰值进程内存降低达 77.8%。（arXiv 预印本，2026-12-03，未经同行评审）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2612.05073', 'date': '2026-12-03'}, {'title': '挪威科考船 Gunnerus 开放全部图纸、3D 模型与运行数据，成为首艘公开设计与实测数据的在役船舶', 'badge': '[数据]', 'abstract': '挪威科技大学（NTNU）12 月 1 日宣布，科考船 Gunnerus 成为首艘公开详细设计文档与实测运行数据的在役船舶：生产图纸（DWG/DXF/A0 PDF）、3D CAD 模型、工程文件、结构化元数据及科考航次实测数据（558.7 MB 数据包，CC BY-NC 4.0）全部开放。NTNU 指出该开放参考数据集可用于构建与实船行为对比的数字孪生、训练与比较燃油消耗、船舶运动与机械载荷 AI 模型、验证自主船舶控制系统，并供教学重构真实船舶设计。数据集本身于 2026-10-31 已在 Zenodo 上线，本条以 12 月 1 日公开宣布为新闻时点。（NTNU / TechXplore，2026-12-01）', 'source': 'NTNU', 'url': 'https://techxplore.com/news/2026-12-norwegian-ship-blueprints.html', 'date': '2026-12-01'}]}, {'title': '三、海洋可视化', 'en': 'Ocean Data Visualization', 'items': [{'title': 'OC-UIE：无监督轨迹学习实现全向可控水下图像增强，把恢复建模为表示空间中的路径积分', 'badge': '[会议]', 'abstract': '现有水下图像增强多为单向映射，易过增强或欠增强且缺乏可控性。OC-UIE 提出无监督轨迹学习范式，把恢复视为全向动力系统：先以表示轨迹展平把复杂退化组织到统一适配轴，再以轨迹全向积分把增强建模为该流形上的路径积分；仅优化相对位移，从而把结构保持与流体退化动力学解耦。该方法给出强度可参数化的可控增强空间，报告了最优的增强性能，代码已公开。（NeurIPS 2026 主会，会议 2026-12-06 开幕；虚拟页首发 2026-09-25、2026-11-25 更新）', 'source': 'NeurIPS 2026', 'url': 'https://neurips.cc/virtual/2026/poster/151882', 'date': '2026-12-06'}, {'title': '基于物理特征的东中国海黑潮三维结构自动识别：海表高度订正多向识别的轴线并诊断次表层结构', 'badge': '[论文]', 'abstract': '黑潮是北太平洋强西边界流，输运高温高盐水并携带大量动能，在中国近海形成大尺度锋面结构，显著影响区域水交换、近海工程、水下导航与资源再分布。该文提出利用黑潮物理特征自动识别其轴线与次表层三维结构的方法：先以海表高度数据订正多向识别得到的轴线，再诊断其水下三维结构，为影响评估所需的路径与影响范围识别提供自动化手段。（Journal of Ocean University of China，2026-12-05）', 'source': 'Journal of Ocean University of China', 'url': 'https://doi.org/10.1007/s11802-026-6600-5', 'date': '2026-12-05'}, {'title': 'Panel 1.11.2 安全发布：修复九项安全问题并收紧凭据处理，对外海洋数据仪表盘应升级', 'badge': '[工具]', 'abstract': 'Panel 1.11.2 为安全发布，修复九项安全问题并收紧凭据处理：认证 cookie 增加 SameSite 限制、WSGI 应用不得挂载于启用认证的服务器；官方建议所有用户升级，无法立即升级者应禁用 Jupyter 的 Panel 预览扩展。此前 11 月 25 日的 1.11.0 功能版主打速度与任意 DataFrame 库兼容（经 Narwhals 直接接受 Polars、PyArrow 等且 pandas 不再是必需依赖）。若海洋数据仪表盘以 Panel 对外部署，本次安全升级为刚需。（Panel 官方发布，2026-12-01）', 'source': 'Panel (HoloViz)', 'url': 'https://github.com/holoviz/panel/releases/tag/v1.11.2', 'date': '2026-12-01'}, {'title': 'TiTiler 2.5.1：动态瓦片服务器修复地图弹窗反射型 XSS，2.5.0 改进镶嵌统计与几何校验', 'badge': '[工具]', 'abstract': 'TiTiler 2.5.1 将地图弹窗错误以文本形式渲染，防止反射型 XSS；此前 12 月 2 日的 2.5.0 对无资产要素返回空镶嵌统计而非 204、拒绝空几何要素、调试日志改 JSON 行格式。TiTiler 是基于 FastAPI 与 Rasterio/GDAL 的动态瓦片服务器，可直接用于海洋栅格与云优化 GeoTIFF（COG）的在线可视化服务。注：PyPI 元包 titiler 已弃用并拆分为子包，本条以 GitHub 正式发布为准。（TiTiler 官方发布，2026-12-04）', 'source': 'TiTiler', 'url': 'https://github.com/developmentseed/titiler/releases/tag/2.5.1', 'date': '2026-12-04'}]}, {'title': '四、海洋数据质量', 'en': 'Ocean Data Quality', 'items': [{'title': 'Copernicus Marine 现场产品 11 月发布：ORCA 机器学习质控进入全球温盐剖面业务流程，SOCAT/GLODAP 碳数据并入', 'badge': '[动态]', 'abstract': 'Copernicus Marine In Situ TAC 12 月 1 日发布 11 月现场产品更新：全球温盐现场产品全量重处理，温盐剖面新增 ORCA ML 筛查——一种基于专家延迟模式标记训练的随机森林质控方法，检出了额外错误剖面；SOCAT 与 GLODAP 碳观测并入多年生物地球化学产品，数据管理增加了重复检查、质量控制与全数据集协调，独立碳产品随之停用。更新还包括漂流浮标风滑移订正与掉伞信息、Argo 数据集更新至 2026 版 Andro、高频地波雷达新增 3 个网络径向观测，以及垂向陆地运动订正的海平面数据集。（Copernicus Marine In Situ TAC，2026-12-01）', 'source': 'Copernicus Marine In Situ TAC', 'url': 'https://marineinsitu.eu/copernicus-marine-november-2026-release-enhancement-of-the-in-situ-products/', 'date': '2026-12-01'}, {'title': 'FTC-Seg：特征—阈值双校准打破噪声与长尾互相放大的伪标签退化循环，尾类分割显著改善', 'badge': '[会议]', 'abstract': '语义分割的伪标签方法在强成像噪声与长尾类别分布并存时急剧失效：噪声使前景背景特征纠缠、全面压低置信度，长尾分布使尾类样本稀少且置信度更低，固定高阈值过滤又把尾类预测系统性排除，尾类得不到无标注数据监督、特征在后续迭代中持续退化。FTC-Seg 以特征—阈值双校准打破该循环：正交原型重构以可学习正交原型残差净化像素特征、拉开弱前景与噪声背景的间隔；自适应阈值校准按学习难度与预测分布偏差动态调整类别阈值，救回被系统性排除的尾类低置信伪标签。跨三种噪声模态的四个公开基准（含声呐与水下光学成像）上尾类增益尤为显著。（NeurIPS 2026 主会，会议 2026-12-06 开幕；虚拟页首发 2026-09-25、2026-11-24 更新）', 'source': 'NeurIPS 2026', 'url': 'https://neurips.cc/virtual/2026/poster/156014', 'date': '2026-12-06'}, {'title': '学习型 SWOT 海表高度校准：结构引导的尺度分解分离真实信号与仪器噪声，全尺度订正观测', 'badge': '[论文]', 'abstract': '海表高度图是研究中尺度海洋动力学的关键工具，SWOT 任务将以二维海表高度条带取代一维卫星轨迹，打开此前高度计无法分辨的时空尺度；核心困难是从 SWOT 测量中分离真实海表高度信号与仪器噪声及地球物理误差。该文提出学习型校准方案，引入由信号结构性质引导的尺度分解步骤，以监督方式训练，报告了最优的残差误差降低，并在全部空间尺度上订正观测，区别于依赖单一尺度假设的既有方法。（International Journal of Intelligent Systems and Data Science，2026-11-30；未登记期刊，已加入待确认清单）', 'source': 'International Journal of Intelligent Systems and Data Science', 'url': 'https://doi.org/10.67231/ck0bmk46', 'date': '2026-11-30'}, {'title': 'EMODnet Physics 引入「记录天数」（DOR）指标：与平台数并报，区分新接入、时序延长与历史数据恢复', 'badge': '[动态]', 'abstract': '仅用平台数衡量数据集成进展会失真：固定站无论提供数天还是长期序列都只计一次，滑翔机多次任务会被重复计数，历史数据接入的努力也无法体现。EMODnet Physics 引入记录天数（Days of Recordings, DOR）表征所提供观测的时间覆盖，与平台数并报可区分新平台接入、时序延长与历史数据恢复；DOR 与平台数之比还可结合观测系统语境评估集成成熟度，如与 Argo 浮标数年寿命相符的平均覆盖表明历史观测正被有效回收。（EMODnet Physics，2026-11-26）', 'source': 'EMODnet Physics', 'url': 'https://emodnet.ec.europa.eu/en/emodnet-physics-platforms-and-days-recordings-complementary-indicators-progress', 'date': '2026-11-26'}]}, {'title': '五、海洋数据处理', 'en': 'Ocean Data Processing', 'items': [{'title': '由卫星表层信号重构次表层结构：前馈神经网络重构海洋热含量 R² 达 0.914，面向次表层海洋热浪连续监测', 'badge': '[会议]', 'abstract': '次表层海洋温度是关键气候指标，但海洋内部实时观测稀疏且不均，近岸次表层极端热事件（海洋热浪）目前无法检测。该工作以卫星海表温度、海表高度异常与表层流为输入，用前馈神经网络重构海洋热含量与 0–180 m 次表层温度廓线，并与预训练表格基础模型 TabPFN 和随机森林基线比较。按时间留出的测试集上，前馈网络海洋热含量重构 R² 为 0.914、RMSE 为 0.260 GJ/m²，优于两个基线；温度廓线重构 R² 为 0.670、RMSE 为 0.597°C。作者指出进一步验证后该方法可为次表层海洋热浪提供可扩展的连续监测工具。（NeurIPS 2026 气候变化机器学习工作坊，2026-12-11 举行，本条为会前报道；录用决定 2026-09-29 公布）', 'source': 'NeurIPS 2026 Climate Workshop', 'url': 'https://www.climatechange.ai/papers/neurips2026/96', 'date': '2026-12-06'}, {'title': 'Nature Reviews Earth & Environment 综述：1–30 km 亚中尺度过程的生成、能量传递与气候影响', 'badge': '[论文]', 'abstract': '1–30 km、1–10 天尺度的亚中尺度过程（锋面、丝状结构、涡旋）自 2000 年代以来随观测与模式分辨率提升，被揭示出对海洋能量与热量收支及气候调节的强影响。该综述合成亚中尺度的生成机制、能量传递与示踪物输运，及其对环流、海气相互作用与气候变率的作用，为 SWOT 时代细尺度观测的解释与参数化提供机制背景。（Nature Reviews Earth & Environment，2026-12-03）', 'source': 'Nature Reviews Earth & Environment', 'url': 'https://www.nature.com/articles/s43017-026-00855-2', 'date': '2026-12-03'}, {'title': '可微神经渲染侧扫声呐海底地形估计：显式建模宽仰角孔径歧义，合成与真实数据上更稳健', 'badge': '[论文]', 'abstract': '多波束测深仪精度高但船载部署限制了深水空间分辨率；侧扫声呐可搭载于自主水下航行器贴近海底成像，却因测量固有歧义与观测覆盖有限，使现有地形估计方法性能受限。该文提出面向侧扫声呐的可微神经渲染框架，测量模型基于声呐几何、显式计入其宽仰角孔径及相关歧义；在合成与真实数据集上，该方法较替代方案表现出更好的稳健性与精度。（arXiv 预印本，2026-11-24，未经同行评审）', 'source': 'arXiv', 'url': 'https://arxiv.org/abs/2611.33118', 'date': '2026-11-24'}, {'title': 'Eos 研究亮点：高纬增暖增淡减缓密水形成并下移密度层，使热带次表层「阴影区」反常增氧', 'badge': '[要闻]', 'abstract': '热带次表层「阴影区」在模式预估中将出现氧增加而原因此前不清。研究通过仅在热带或仅在高纬施加增暖增淡的海洋模拟表明：高纬增暖增淡减缓密水形成并触发海盆尺度环流瞬变调整，使密度层下移、把近表层富氧水推向更深，从而增氧热带深层，而副热带与高纬水域仍在失氧。作者指出这种增氧可能是暂时的，将随海洋在数百年尺度再调整而消退；该机制解释直接关系到溶解氧观测与模式模拟结果的判读（源论文发表于 Global Biogeochemical Cycles）。（Eos，2026-12-02）', 'source': 'Eos (AGU)', 'url': 'https://eos.org/research-spotlights/the-global-ocean-is-deoxygenating-why-are-some-tropical-waters-doing-the-opposite', 'date': '2026-12-02'}]}, {'title': '六、数据管理与共享', 'en': 'Data Management & Sharing', 'items': [{'title': 'IMDIS 2026 国际海洋数据与信息系统会议在斯普利特举行：EDITO 数字孪生、机器可行动航次数据计划与地质样品数字化同场', 'badge': '[动态]', 'abstract': 'IMDIS 2026 于 12 月 1–3 日在克罗地亚斯普利特举行，设 SERVICES、TECH、INFRA、PRODUCTS 四个主题分会。议程亮点包括 SeaDataNet 泛欧海洋数据管理基础设施最新进展、iMagine 的 AI 影像数据服务、EDITO 欧洲数字孪生海洋「从数据湖到数字孪生：STAC 与云原生架构」、机器可行动航次数据管理计划（RAISE Suite）、世界海洋数据库（WOD）自 2023 版以来的演进主题报告、面向 Copernicus 的近实时 CTD 剖面机器学习质控，以及 Ifremer 海洋地质样品数字化管理（船上采集到可追溯与数据分发）海报。（IMDIS 2026，2026-12-01）', 'source': 'IMDIS 2026', 'url': 'https://jadran.izor.hr/imdis2026/program.html', 'date': '2026-12-01'}, {'title': 'FLUID-AI4EOSC 以「数据与模型流动性」扩展 FAIR：EMODnet Chemistry 用水下影像构建标注数据集训练海底垃圾检测', 'badge': '[动态]', 'abstract': '由 12 国 28 家机构参与的 FLUID-AI4EOSC 旨在建设 AI-ready 的欧洲开放科学云，提出「数据与模型流动性」（Data and Models Liquidity）概念以扩展 FAIR 原则，使模型与数据跨平台、跨领域无缝流动。EMODnet Chemistry 核心伙伴 OGS、MARIS、IFREMER 将用 ROV 视频、照片镶嵌等水下影像构建经整理的标注数据集，训练深度学习模型做海底垃圾自动检测与分类，并开发原型识别服务。（EMODnet，2026-11-26）', 'source': 'EMODnet', 'url': 'https://emodnet.ec.europa.eu/en/marine-litter-emodnet-chemistry-and-fluid-ai4eosc-win-win-interaction', 'date': '2026-11-26'}, {'title': 'GeoEcoKorea 成为 Neotoma 正式构成数据库：韩国晚第四纪古环境代用数据逐条获 DOI 并可直传国际库', 'badge': '[论文]', 'abstract': '区域古生态与古环境代用数据可广泛服务于后续国内外研究，但韩国研究者与国际数据社区的联系此前有限。GeoEcoKorea 是志愿者驱动的开放获取平台，用于韩国晚第四纪古环境代用数据的收集、标准化与共享；2026 年该平台被 Neotoma 古生态数据库接纳为正式构成数据库与数据管理者（Data Steward）。由此，与国际同行评审出版物关联的代用数据集可直接上传 Neotoma，每条数据集在注册时获得专属 DOI，并按 Neotoma 数据使用政策要求同时引用数据集与原始出版物。（Geoscience Data Journal，2026-12-01）', 'source': 'Geoscience Data Journal', 'url': 'https://doi.org/10.1002/gdj3.70120', 'date': '2026-12-01'}, {'title': 'Seabed 2030 发布海底测绘优先序工具包：全球仅 28.7% 海底完成现代标准测绘，模型回答「下一步该测哪里」', 'badge': '[工具]', 'abstract': '全球海底已有 28.7% 按现代标准完成测绘，但三分之二以上仍未测绘，调查船、资金与技术团队无法同时覆盖所有空白区，优先序成为关键。Seabed 2030 与 NLA International 合作的工具包设两个互补模型：模型 I 面向全球与区域战略评估（原型已在北大西洋与太平洋大面积测试），模型 II 面向国家、专属经济区与地方优先级，综合已测与未测区、用户调查需求、实施复杂度与经济社会环境效益，现正与基里巴斯水道测量部门及库克群岛海底矿产管理局做原型测试。（Seabed 2030，2026-11-26）', 'source': 'Seabed 2030', 'url': 'https://seabed2030.org/2026/11/26/where-should-we-map-next-a-new-approach-to-prioritising-seabed-mapping/', 'date': '2026-11-26'}]}, {'title': '七、开放航次与科考', 'en': 'Open Cruises & Oceanographic Expeditions', 'items': [{'title': '中库联合科考航次圆满完成：「蛟龙」号 5 个潜次与箱式沉积物取样为库克群岛构建海洋环境基线，「深海一号」举办开放日', 'badge': '[航次]', 'abstract': '由中国大洋事务管理局与库克群岛海底矿产管理局合作、自然资源部第二海洋研究所与国家深海基地管理中心共同承办的中库联合科考航次历时 15 天，11 月 14 日自斐济苏瓦起航、11 月 28 日抵达拉罗汤加，完成「蛟龙」号 5 个潜次和箱式沉积物取样等环境调查作业。航次首席科学家、海洋二所所长方银霞介绍，所获海底地质和环境数据为库方构建海洋环境基线和开展综合管理提供了第一手科学依据。开放日上库克群岛总理布朗与约 20 名库方嘉宾登船参观「蛟龙」号及地质、环境样品；库方科学家此前随潜航员下潜，成为该国首位亲眼观测本国专属经济区深海海底环境的本国科学家。（中新社，2026-12-01）', 'source': '中新社', 'url': 'https://finance.sina.cn/2026-12-01/detail-inkarhhe2983640.d.html', 'date': '2026-12-01'}, {'title': '克里特海六年滑翔机耐久观测线：2022 年冬季混合层深达约 625 米，过渡地中海水核心下移约 450 米并增盐 0.062', 'badge': '[论文]', 'abstract': '克里特海是东地中海中间水与偶发深水形成区，汇集并转化来自爱琴海、黎凡特海与爱奥尼亚海的水团，其变率此前主要由零星局地观测记录。该文首次分析克里特海一条耐久观测线上 2017–2023 年六年滑翔机观测，刻画其水文、冬季对流、年际变率与中深层趋势：中间水每年冬季形成并通风至约 260–360 米，而 2022 年冬季异常严寒使混合层加深至约 625 米，近乎其他冬季的两倍；记录期内过渡地中海水核心下移约 450 米、盐度增加 0.062。（Ocean Science，2026-12-02）', 'source': 'Ocean Science', 'url': 'https://doi.org/10.5194/os-22-3959-2026', 'date': '2026-12-02'}, {'title': 'DyPSI：扩散模型联合生成未来物理场与移动传感器轨迹，在紧传感器预算下显著降低重构误差', 'badge': '[会议]', 'abstract': '演化环境中的物理感知需要由稀疏观测重构稠密时空场，并自适应决定未来观测的采集位置；既有方法多依赖静态感知假设，或全程单一布局、或逐帧独立优化，难以产生时间连贯的感知轨迹。DyPSI 把问题表述为以历史观测为条件的未来场与传感器轨迹联合生成：将离散传感器坐标提升为连续传感器位置场，以共享的函数 Tucker 表示编码场与感知配置，训练联合扩散模型在潜空间中同时生成未来场与感知轨迹，并以高斯过程时间核相关化扩散训练的扰动以偏置时间连贯性。该框架在 GLORYS12 海表温度等基准上以紧传感器预算显著降低误差，轨迹时间连贯且与 A-最优性挂钩，可迁移至 AUV、滑翔机与漂流浮标的自适应采样与场重构。（NeurIPS 2026 主会，会议 2026-12-06 开幕；预印本 arXiv:2611.06280 首发 2026-11-04）', 'source': 'NeurIPS 2026', 'url': 'https://neurips.cc/virtual/2026/poster/156053', 'date': '2026-12-06'}, {'title': '水下视频无捕获底栖调查数据集：64 段拖曳视频与 22,712 条海参位置记录支撑资源评估', 'badge': '[数据]', 'abstract': '为应对圣皮埃尔和密克隆海参上岸量增加，该研究建立水下视频监测计划以评估种群丰度与生物量并提出可持续管理方案。数据集包含 2025 年 HOLOTVSPM 调查期间以渔船拖曳相机采集的 64 段水下视频，每段视频配有海参位置记录文件，合计 22,712 条观测。与传统底拖网调查不同，该数据集使这一易受过度捕捞影响物种的丰度测定无需个体捕获，潜在应用包括刻画圣皮埃尔浅滩表栖生物群落的空间结构与海底基质制图。（Scientific Data，2026-12-03）', 'source': 'Scientific Data', 'url': 'https://doi.org/10.1038/s41597-026-08650-w', 'date': '2026-12-03'}]}, {'title': '八、海洋数据中心', 'en': 'Ocean Data Centers', 'items': [{'title': 'GLODAPv3 发布：1181 个航次、1972—2023 年全球生物地球化学合成数据，新增 57 个航次并系统消除航次间偏差', 'badge': '[数据]', 'abstract': '全球海洋数据分析计划（GLODAP）是由离散瓶样化学分析得到的表层至海底生物地球化学观测合成产品，以海水无机碳化学及相关变量为重点。第三版汇集 1181 个航次、跨越 50 余年（1972–2023）的观测，包含上一版 GLODAPv2.2023 的全部数据并新增 57 个航次；全部航次的 13 个核心变量（温度、盐度、氧、硝酸盐、硅酸盐、磷酸盐、溶解无机碳、总碱度、CFC-11、CFC-12、CFC-113、CCl4 与 SF6）均经过广泛质量控制，重点识别并去除航次间的系统性差异。数据以提交原样与合成产品两种格式提供。（Earth System Science Data，2026-12-04）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-9335-2026', 'date': '2026-12-04'}, {'title': '南波罗的海 Lubiatowo 多参数水下数据集：五期测深与侧扫声呐调查给出厘米至米级海床高程变化', 'badge': '[数据]', 'abstract': '该数据集呈现南波罗的海近岸区（距 Lubiatowo 约 1–2 海里、水深 16–20 米）的测深与侧扫声呐调查，数据于 2017 年 11 月、2018 年 12 月与 2023 年三期（4 月、9 月、12 月）共五期野外作业中采集，处理生成详细海底地形图与声呐镶嵌图。潜水员同步开展海床观测、记录床形并采集海床土样做粒度分析，带标尺的水下无人机拍摄视频与照片提供精确测量参照；差分测深图显示数月至数年间隔内海床高程变化从数厘米到 1 米以上。（Earth System Science Data，2026-12-01）', 'source': 'Earth System Science Data', 'url': 'https://doi.org/10.5194/essd-18-9079-2026', 'date': '2026-12-01'}, {'title': 'earthaccess 1.0.0 发布：HTTPS 成为默认访问方式，检索结果可回放查询参数并转 GeoPandas', 'badge': '[工具]', 'abstract': 'earthaccess 1.0.0 带来破坏性变更：open、download 与 virtualize 的默认访问方式改为 HTTPS 且移除运行时 AWS us-west-2 区域探测，保留旧行为需显式传 access="s3"；DataCollections、DataGranules、DataServices 更名为相应的 Query 类，search_data 与 search_datasets 改返回 GranuleResults 与 CollectionResults。增强方面，检索结果可回放查询参数，可经 results.to_gdf() 转为 GeoPandas GeoDataFrame，并新增 to_geopandas 与 __geo_interface__ 支持；升级需查迁移指南。该库为 NASA Earthdata（含海洋卫星数据）的检索下载入口。（earthaccess 官方发布，2026-11-24）', 'source': 'earthaccess', 'url': 'https://github.com/earthaccess-dev/earthaccess/releases/tag/v1.0.0', 'date': '2026-11-24'}, {'title': 'OGC SensorThings API 2.0 标准发布：对齐 OData 4.01 并整合观测与测量标准概念，上下文元数据服务于 AI 智能体可信推理', 'badge': '[政策]', 'abstract': 'OGC SensorThings API 2.0 更新 API 定义以对齐 OData 4.01，数据模型同步更新以覆盖更多用例并整合依赖标准 OGC OMS（观测与测量）的概念更新。OGC 公告指出，该标准已从物联网扩展为观测数据通用发布标准，其上下文元数据对使用观测数据的 AI 智能体尤为有价值，可供核查智能体推理的可信度；该标准与海洋浮标、台站观测数据的 API 化发布直接相关。标准文档（OGC 23-019）出版日为 2026-11-04，OGC 官方公告日为 2026-11-30，本条以公告日为新闻时点并明示双日期。（OGC，2026-11-30）', 'source': 'OGC', 'url': 'https://www.ogc.org/announcement/sensorthings-api-version-2-0-standard/', 'date': '2026-11-30'}]}, {'title': '九、工具与代码资源', 'en': 'Tools & Code Resources', 'items': [{'title': 'Parcels 4.0.4 发布：新增 Swash 与 MOM5 数据转换、BGrid 速度插值器与基于局地 CFL 的自适应时间步示例', 'badge': '[工具]', 'abstract': 'Parcels v4.0.4 是 v4 的第四次小版本更新，新增 Swash 模式与 MOM5 数据的转换函数及 BGrid_Velocity 插值器，扩充垂向坐标插值器，并给出基于局地 CFL 动态调整粒子时间步 dt 的示例；API 方面修复 Cgrid_Velocity 在非均匀交错网格上的插值 bug。Parcels 是海洋拉格朗日粒子追踪的核心工具链，GitHub、PyPI 与 conda-forge 于 12 月 4 日同步发布。（Parcels 官方发布，2026-12-04）', 'source': 'Parcels', 'url': 'https://github.com/Parcels-code/Parcels/releases/tag/v4.0.4', 'date': '2026-12-04'}, {'title': 'xarray 2026.12.0 发布：终止 Python 3.11 支持并上调依赖下限，新增 show_backends 后端清单函数', 'badge': '[工具]', 'abstract': 'xarray 2026.12.0 终止对 Python 3.11 的支持、上调多项依赖的最低版本、完成若干旧弃用周期，并包含多项 bug 修复与性能改进；新功能包括 show_backends 函数列出可用后端引擎，以及 apply_ufunc 可仅在指定维度上广播。数据中心升级需注意 Python 3.11 支持终止与依赖下限上调对现有环境的影响。（xarray 官方发布，2026-12-03）', 'source': 'xarray', 'url': 'https://github.com/pydata/xarray/releases/tag/v2026.12.0', 'date': '2026-12-03'}, {'title': 'CF 互操作两件套同步更新：cfdm 1.13.4.0 与 cf-python 3.22.0 新增 xarray 与 iris 双向转换', 'badge': '[工具]', 'abstract': 'CF 数据模型参考实现 cfdm 1.13.4.0（11 月 25 日）新增 cfdm.from_xarray 与 cfdm.to_xarray 及与 iris 立方体的双向转换，修复多部几何节点排序与 cfa 关键字字符串序列问题，并移除 Python 3.10 支持；cf-python 3.22.0（11 月 27 日）新增包级函数 cf.from_xarray、cf.to_xarray 与 cf.from_iris、cf.to_iris，cf.year、month、day 等时间函数可接受序列输入，依赖变更为 Python>=3.11 并新增可选依赖 ncdata。两件套打通 CF 元数据与 xarray、iris 之间的双向互操作，直接关系海洋数据产品的规范化处理链。（NCAS-CMS 官方发布，2026-11-27）', 'source': 'cfdm / cf-python', 'url': 'https://github.com/NCAS-CMS/cf-python/releases/tag/v3.22.0', 'date': '2026-11-27'}, {'title': 'Njord 概率图神经网络海洋预报代码更新：补齐波罗的海数据与全球配置路径，NeurIPS 2026 会前可复现性补强', 'badge': '[开源]', 'abstract': 'Njord 是结合深潜变量框架与图神经网络的概率性海洋预报模型，单次前向即可采样每一步预报，全球应用分辨率为 0.25°、区域应用为波罗的海 2 km。其代码仓库于 11 月 25 日新增波罗的海数据、11 月 26 日新增全球配置、11 月 27 日按数据源拆分全球数据路径，补齐会前可复现性；仓库无正式版本号，本条以 2026-11-27 提交为准。论文为 NeurIPS 2026 录用（arXiv:2605.15470）。（Njord 代码仓库，2026-11-27）', 'source': 'Njord (GitHub)', 'url': 'https://github.com/deinal/njord/commit/2f9cf282e33ce451a138963f621e4eb2c2903893', 'date': '2026-11-27'}]}]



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
