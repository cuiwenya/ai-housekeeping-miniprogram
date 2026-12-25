# 灵眸智洁 —— 多模态 AI 家政管家

> 一个融合 **AI 空间负荷预测、AR 视觉标记、情绪识别与邻里信用** 的智能家政服务平台：小程序端完整的家政预约闭环 + Flask / MySQL 后端 + 11 个可运行的 AI 算法接口。

## 一句话定位

支持小程序端完整家政预约流程，后端基于 Flask + MySQL，核心算法包括脏污预测、房间识别、人脸情绪分析、图像对比（SSIM）、时间槽调度等；所有 AI 算法均带**降级模拟模式**，无第三方密钥也能完整演示。

## 技术栈

| 层次 | 技术 |
|---|---|
| 前端 | 微信小程序原生（19 个页面，WXML / WXSS / JS） |
| 后端 | Python Flask + Flask-SQLAlchemy + PyMySQL，RESTful API |
| 数据库 | MySQL（用户、房屋、订单、保洁员、邻里评价、家居损耗、作息、积分等） |
| 算法 | OpenCV、NumPy、scikit-learn、scikit-image（SSIM）、多元回归、贪心时间槽搜索 |
| 第三方能力 | 百度人脸情绪识别、和风天气（不配置则自动降级为本地模拟） |

## 目录结构

```
backend/
├── app.py            # Flask 入口，14 个 RESTful 接口
├── ai_services.py    # 11 个 AI 算法函数（脏污预测 / 房间识别 / 情绪筛查 / 时间槽调度…）
├── models.py         # SQLAlchemy 数据模型
├── config.py         # 配置（全部从环境变量读取，无硬编码密钥）
├── weather_api.py    # 和风天气接入
├── utils/image_diff.py  # SSIM 图像对比
├── requirements.txt
└── .env.example
database/init.sql     # 建库建表脚本
miniprogram/          # 小程序前端（19 个页面）
├── pages/index          # 首页：轮播、分类、热门推荐
├── pages/category, service_detail, booking   # 浏览 → 详情 → 预约
├── pages/order, orders  # 订单中心（多状态 Tab、取消、详情）
├── pages/address_list, address_edit, favorites, user, about, help
├── pages/ar_marker, order_ar        # AR 虚拟污渍标记
├── pages/room_recognition           # 房间识别
├── pages/house_health, health, schedule, cleaner
└── app.js / app.json / app.wxss
docs/演示视频.mp4     # 功能演示录屏
```

## 核心功能

### 1. 基础家政服务（前端完整实现）

- **服务浏览与预约**：分类展示（日常保洁、深度保洁、家电清洗等），服务详情含套餐选择，预约填写日期、时段、联系人、地址
- **订单全周期管理**：按状态分组（全部 / 待付款 / 待服务 / 已完成 / 已取消），支持取消订单与查看详情
- **地址与收藏管理**：增删改查地址、设置默认地址、收藏服务

### 2. 多模态 AI 能力（后端已实现，带模拟降级）

| 能力 | 算法思路 | 代码位置 |
|---|---|---|
| AI 空间负荷测算 | 多元加权回归：家具密度、通风采光、油烟速度 → 脏污生成速率 → 推荐保洁频次 | `ai_services.calc_dirty_gen_rate` / `recommend_frequency` |
| AI 房间识别 | 颜色直方图 + 迁移学习（MobileNetV2），识别电竞房 / 母婴房 / 衣帽间并输出专项清洁指令 | `classify_room` / `get_special_cleaning_instructions` |
| 保洁员情绪筛查 | 人脸情绪识别（百度 API + 本地 Mini-Xception 降级），异常自动取消派单 | `analyze_emotion` |
| 邻里信用联动 | 同小区 90 天内评价时间衰减加权平均，低于 60 分限制接单 | `calculate_neighborhood_score` |
| 家居损耗预判 | SSIM 结构相似性对比历史照片，检测窗台胶条、墙面损耗风险 | `predict_risk` + `utils/image_diff.py` |
| 作息错峰保洁 | 48 个时间槽贪心搜索，避开午睡与外出，输出最优时段 | `find_best_time` |
| 动态浮动包月定价 | 基于未来 30 天降雨、雾霾、油烟高峰期线性调价 | `calculate_monthly_price` + `weather_api.py` |
| 家政力评估 | 房屋面积、楼层、楼梯、家具密度等多因子加权 | `evaluate_burden` |
| 轻家务 AI 积分 | 图像方差法验证打扫照片，自动奖励积分抵扣费用 | `verify_and_award` |

### 3. 主要接口

```bash
POST /api/login                    # 登录
POST /api/order/create             # 创建订单
POST /api/ai/space_load            # 脏污速率 + 推荐频次
POST /api/ai/room_recognition      # 房间识别
POST /api/ar/mark                  # AR 污渍标记
POST /api/cleaner/emotion_check    # 保洁员情绪筛查
GET  /api/cleaner/neighborhood_credit   # 邻里信用分
POST /api/order/burden_evaluate    # 家政力评估
POST /api/house/wear_predict       # 家居损耗预测
POST /api/schedule/best_time       # 最优保洁时段
GET  /api/pricing/monthly_dynamic  # 动态包月定价
POST /api/points/upload_light_task # 轻轻家务积分
GET  /api/user | /api/user/points  # 用户信息与积分
```

## 快速开始

**1. 数据库**

```bash
mysql -u root -p < database/init.sql
```

**2. 后端**

```bash
cd backend
cp .env.example .env          # 填写 MYSQL_* 等配置；第三方密钥留空则走模拟模式
pip install -r requirements.txt
python app.py
```

**3. 小程序**

用微信开发者工具打开 `miniprogram/` 目录，修改 `app.js` 中的 `apiBase` 为后端地址，勾选「不校验合法域名」后编译运行。

## 项目亮点

- **算法创新**：脏污预测用多元加权回归综合室内布局与室外环境（湿度、PM2.5），比固定周期保洁更科学；情绪识别采用「百度 API + 本地 CNN」双路降级；SSIM 提前预警渗水、发霉；半小时间隔的时间槽冲突最小化搜索
- **工程能力**：19 个页面的完整小程序前端 + Flask / MySQL 完整 CRUD，API 遵循 RESTful 规范
- **高可用设计**：所有 AI 算法都有模拟模式，演示不依赖任何外部 API
- **可落地性**：基础家政版本已具备提审上架能力，AI 功能可后续迭代（企业主体 + 算法备案后）

## 安全说明

仓库中不含任何真实密钥：数据库连接、微信 AppSecret、百度 / 和风 API 密钥全部从环境变量读取，参考 `backend/.env.example` 自行配置。
