# 基于机器学习的二手房分析Web应用

## 项目简介

基于 GBDT 梯度提升决策树模型的二手房价格预测系统，结合 DeepSeek AI 大模型生成投资建议。前端使用 Bootstrap 框架，后端使用 Flask，数据存储在 MySQL，项目原生部署方式为 Docker 容器部署，MySQL 和 Flask 均实现容器化并通过 Compose 编排自启，Flask 向外暴露 9999 端口供宿主访问，MySQL 使用容器网络与 Flask 通信不向外暴露 3306 端口。

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | HTML + CSS + JS，Bootstrap 3 |
| 后端 | Python 3.12，Flask |
| 模型 | scikit-learn GBDT（GradientBoostingRegressor） |
| AI | DeepSeek API（deepseek-v4-flash） |
| 数据库 | MySQL 8.0 |
| 爬虫 | Selenium + Chrome |
| 数据处理 | Pandas，NumPy，Matplotlib，Seaborn |
| 容器化 | Docker + Docker Compose |

## 项目结构

```
proj/
├── Makefile                           # 任务自动化
├── .gitignore
├── README.md
└── myflask2/
    ├── docker-compose.yml             # Docker 编排（MySQL + Flask）
    ├── init.sql                       # 数据库初始化（含 555 个小区坐标数据）
    ├── Practical Training/            # 数据挖掘 Notebook
    │   ├── craw.ipynb                 # ① 链家数据爬取
    │   ├── handle_data.ipynb          # ② 数据清洗与特征工程
    │   ├── buildModel.ipynb           # ③ 模型训练、调参与评估
    │   └── one.ipynb                  # ④ 数据库导入与辅助处理
    └── flaskProject/
        ├── Dockerfile                 # Flask 容器镜像
        ├── app.py                     # Flask 主入口（路由定义）
        ├── service.py                 # 预测服务 + DeepSeek AI 调用
        ├── mysql_query.py             # MySQL 数据库查询
        ├── requirements.txt           # Python 依赖
        ├── static/
        │   └── models/
        │       └── gbdt.model         # 预训练 GBDT 模型（GridSearchCV）
        └── templates/
            ├── index.html             # 主页面
            ├── predict.html           # 房价预测表单
            ├── aigc.html              # AI 投资建议展示
            └── welcome.html           # 欢迎页
```

## 数据流水线

### ① 数据爬取（[craw.ipynb](myflask2/Practical%20Training/craw.ipynb)）

使用 Selenium 自动化爬取链家网**泰安市**二手房成交数据：

- **数据来源**：[ta.lianjia.com](https://ta.lianjia.com/chengjiao/)（链家-泰安成交记录）
- **爬取方式**：Selenium + Chrome 远程调试端口接管浏览器，逐页遍历并进入每套房源详情页采集
- **爬取范围**：第 10～101 页，共约 3,000 条成交记录
- **采集字段**（33 个）：

| 类别 | 字段 |
|------|------|
| 位置信息 | 区域、子区域、楼盘名称、经度、纬度 |
| 交易信息 | 成交时间、成交价（万元）、成交单价（元/㎡）、挂牌价格、成交周期 |
| 热度指标 | 调价次数、带看次数、关注人数、浏览次数 |
| 房屋属性 | 房屋户型、所在楼层、建筑面积、户型结构、套内面积、建筑类型、房屋朝向、建成年代、装修情况、建筑结构 |
| 其他 | 供暖方式、梯户比例、配备电梯、链家编号、交易权属、挂牌时间、房屋用途、房屋年限、房权所属 |

- **输出**：`lianjia.csv`

### ② 数据清洗与特征工程（[handle_data.ipynb](myflask2/Practical%20Training/handle_data.ipynb)）

对 3,000 条原始数据进行系统化清洗：

| 步骤 | 操作 | 说明 |
|------|------|------|
| 1 | 删除全空列 | 供暖方式、链家编号、套内面积（全部为空） |
| 2 | 伪空值替换 | "暂无数据"、"未知" → NaN |
| 3 | 单位换算 | 成交单价 元/㎡ → 万元/㎡ |
| 4 | 类型转换 | 建筑面积去除"㎡"后缀、建成年代转数值、时间列转 datetime |
| 5 | 特征拆分 | "所在楼层（共X层）" → 所在楼层 + 楼层层数 |
| 6 | 特征筛选 | 热力图相关性分析，删除 15 个低相关/冗余特征（挂牌价格、成交周期、调价、带看、关注、浏览、区域、子区域、楼盘名称、交易权属、梯户比例、挂牌时间、成交时间、建筑结构、房屋年限） |
| 7 | 空值填充 | 基于相邻经纬度同小区数据的众数填充，无邻居时用全局众数 |
| 8 | 异常值处理 | IQR 法（whis=3），剔除成交价异常 58 条、建筑面积异常 13 条 |
| 9 | 特征编码 | 房屋户型拆分（室/厅/厨/卫）、房屋朝向 One-Hot（8 个方向）、所在楼层/户型结构/建筑类型/装修情况/配备电梯/房屋用途/房权所属哑变量化 |

- **最终数据**：2,987 行 × 41 列 → 保存为 `cleaned_data.csv`
- **41 个特征**：经度、纬度、建筑面积、建成年代、楼层层数、室、厅、厨、卫、8 个朝向、3 个楼层、3 个户型结构、4 个建筑类型、4 个装修情况、2 个电梯、5 个房屋用途、2 个房权所属

### ③ 模型训练与评估（[buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb)）

对比三种回归模型，选择最优模型进行超参数调优：

**模型初筛（5 折交叉验证）：**

| 模型 | R² | MAE（万元） | MSE |
|------|-----|------------|-----|
| 多元线性回归 | 0.599 | 19.95 | 960.05 |
| 随机森林 | 0.814 | 13.42 | 444.06 |
| **GBDT（梯度提升）** | **0.789** | **14.70** | **504.11** |

**GBDT 网格搜索调优：**

- 搜索空间：learning_rate × n_estimators × max_depth = 5 × 6 × 6 = 180 组合，3 折交叉验证共 540 次拟合
- 最佳参数：`learning_rate=0.1, max_depth=3, n_estimators=1000`
- 最佳交叉验证得分：**0.819**

**最终模型性能：**

| 指标 | 训练集 | 测试集 |
|------|--------|--------|
| R² | 0.971 | **0.829** |
| MAE | 6.16 万元 | **12.78 万元** |
| MSE | 64.48 | 421.09 |

**特征重要性 TOP 5：**

| 排名 | 特征 | 重要性 |
|------|------|--------|
| 1 | 建筑面积 | 38.4% |
| 2 | 纬度 | 34.5% |
| 3 | 经度 | 13.4% |
| 4 | 楼层层数 | 4.6% |
| 5 | 室（房间数） | 3.0% |

模型保存为 `static/models/gbdt.model`，供 Flask 应用加载使用。

### ④ 数据库写入（[one.ipynb](myflask2/Practical%20Training/one.ipynb)）

- 从清洗后的数据中提取 555 个唯一小区名称及其经纬度坐标
- 通过 SQLAlchemy 写入 MySQL `name2location` 表
- 用于 Web 应用中根据用户输入的小区名称查询经纬度

## 功能

1. **房价预测**：输入小区名称、面积、楼层、朝向、装修等信息，GBDT 模型预测二手房总价
2. **AI 投资建议**：数据集无法涵盖人口流动和政策属性，结合泰安市 2035 国土空间规划，调用DeepSeek api生成综合分析

## 快速开始

### 项目.env被.gitignore隐藏，请先根据本地环境创建.env，包含下面三个字段!!!

`MYSQL_ROOT_PASSWORD`
`MYSQL_PASSWORD`
`DEEPSEEK_API_KEY` 

### 方式一：Docker 部署（推荐）

```bash
git clone <仓库地址>
cd proj
make docker-up
```
浏览器访问 `http://localhost:9999`

### 方式二：本地部署（Windows）

```bash
# 1. 确保本地已安装 Python 3.12+ 和 MySQL 8.0+

# 2. 安装依赖
make install

# 3. 初始化数据库
make db-init

# 4. 启动
make run
```

## 项目网络架构

```
┌─────────────────┐
│   用户（宿主）   │
│  localhost:80   │
└────────┬────────┘
         │访问127.0.0.1:80
         ▼
┌─────────────────────────────────────────────┐
│               Docker 网络                   │
│                                             │
│  ┌────────────────────────┐                 │
│  │         Nginx :80      │ ← 反向代理服务器 │
│  │       (对外暴露80)        │               │
│  └──────────┬─────────────┘                 │
│             │ 访问Flask:9999    /static/    │
│             ▼                      │         │
│  ┌───────────────────┐             │         │
│  │   Flask :9999     │◄────────────┘         │
│  │    (容器内网)      │                       │
│  └──────────┬────────┘                       │
│             │访问mysql:3306                   │
│             ▼                                 │
│  ┌───────────────────┐                       │
│  │   MySQL :3306     │                       │
│  │    (容器内网)      │                       │
│  └───────────────────┘                       │
│                                             │
└─────────────────────────────────────────────┘
```