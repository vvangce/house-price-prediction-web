# 基于机器学习的二手房分析Web应用
这是一个基于 GBDT 梯度提升决策树模型的二手房价格预测系统。
项目涵盖从数据爬取，数据处理，模型建立，可视化，模型调优，Web应用搭建和服务容器化的全过程。创新点为AIGC补全，映射补全等。

[快速部署跳转点我](#部署)

## 一、项目介绍

### 开发过程
数据源为 Selenium 爬取的泰安二手房成交记录，经 Pandas 清洗与特征工程后，基于 scikit-learn 建立多元线性回归、随机森林、GBDT 三种模型，通过 Matplotlib / Seaborn 可视化对比各模型 R²、MAE、MSE 指标，GridSearchCV 网格搜索调优后选择 GBDT 作为最终模型，R² 达 0.829。搭建并部署 Web 服务后，用户前端提交房产属性表单，后端将表单中的楼盘名经 MySQL 映射为楼盘经纬度，结合表单原生数据，一同交由 GBDT 模型，模型根据各属性给出预测价格，预测价格再进一步结合 DeepSeek 大模型，AIGC 会考虑人口流动、政策等数据集没有涵盖的属性，最终生成房产的综合分析。

### 技术细节
前端使用 Bootstrap，后端 Flask，mysql 存储小区坐标与名称映射。项目原生部署方式为docker容器：Nginx 反向代理，同时对外暴露 80 端口（用于日后部署到Azure云服务器），Flask 与 MySQL 的端口仅暴露在容器内网，三者通过 Docker Compose 编排一键启动。


| 技术范畴 | 技术栈 |
|------|------|
| 前端 | HTML + CSS + JS，Bootstrap 3 |
| 后端 | Python 3.12，Flask |
| 模型 | scikit-learn GBDT（GradientBoostingRegressor） |
| 大模型 | DeepSeek API（deepseek-v4-flash） |
| 数据库 | MySQL 8.0 |
| 爬虫 | Selenium + Chromedrive |
| 数据处理 | Pandas，NumPy |
| 可视化 | Matplotlib，Seaborn |
| 反向代理 | Nginx |
| 容器化 | Docker + Docker Compose |

### 文件设计

```
proj/
├── Makefile                           # 任务自动化
├── .gitignore
├── README.md
└── myflask2/
    ├── docker-compose.yml             # Docker 编排（Nginx + Flask + MySQL）
    ├── flask.Dockerfile               # Flask 容器镜像
    ├── nginx.Dockerfile               # Nginx 容器镜像
    ├── nginx.conf                     # Nginx 反向代理配置
    ├── init.sql                       # 数据入库脚本（含 555 个小区坐标数据）
    ├── Practical Training/            # 数据挖掘 Notebook（核心流程）
    │   ├── craw.ipynb                 # ① Selenium 爬取某网站成交数据（3,000 条，33 字段）
    │   ├── handle_data.ipynb          # ② 数据清洗 + 特征工程（空值填充、异常值剔除、One-Hot 编码，输出 2,987×41）
    │   ├── buildModel.ipynb           # ③ 三模型建立对比 + GBDT GridSearchCV 调优（540 次拟合）
    │   └── one.ipynb                  # ④ 小区经纬度入库 + 特征一致性校验
    └── flaskProject/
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

### 网络设计

```
┌─────────────────────────────────────────────────────────────────┐
│                                                     客户端网络   │
│                                                                 │
│                                         环境：任意操作系统浏览器  │
│                                                                 │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 若Windows + WSL，windows IP:80 → WSL IP:80
                     │ 若Linux， Linux IP:80
                     │       （依赖 Docker Desktop 或 Docker 端口发布）
                     │ 
┌────────────────────│─────────────────────────────────────────┐
│                    │                             服务器网络   │
│                    │                                         │
│                    │                      环境：WSL / Linux   │
│                    │                                         │
│                    │ WSL/Linux IP:80 → nginx:80              │
│                    │     （依赖 docker NAT）                  │
│                    │                                         │
│  ┌─────────────────│────────────────────────────────────┐    │
│  │                 │                      Docker 网络   │    │
│  │                 ▼                                    │    │
│  │  ┌──────────────────────────┐                        │    │
│  │  │       Nginx : 80         │ ← 反向代理服务器        │    │
│  │  │     (向外暴露端口 80)     │                        │    │
│  │  └────────────┬─────────────┘                        │    │
│  │               │ proxy_pass  flask:9999               │    │
│  │               ▼                                      │    │
│  │  ┌──────────────────────────┐                        │    │
│  │  │       Flask : 9999       │                        │    │
│  │  │       (容器内网)          │                        │    │
│  │  └────────────┬─────────────┘                        │    │
│  │               │ PyMySQL → mysql:3306                 │    │
│  │               ▼                                      │    │
│  │  ┌──────────────────────────┐                        │    │
│  │  │       MySQL : 3306       │                        │    │
│  │  │       (容器内网)          │                        │    │
│  │  └──────────────────────────┘                        │    │
│  │                                                      │    │
│  └──────────────────────────────────────────────────────┘    │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### 可视化设计

<img width="1269" height="713" alt="Image" src="https://github.com/user-attachments/assets/103d3e67-1b36-4e75-a154-20f5340968e7" />

<img width="1269" height="713" alt="Image" src="https://github.com/user-attachments/assets/ecf9ad7a-cfbb-4e75-98dc-ad4ed918752e" />

<img width="1286" height="357" alt="Image" src="https://github.com/user-attachments/assets/d6fe7dbc-e3f0-4475-b237-52d579de26e3" />

<img width="423" height="353" alt="Image" src="https://github.com/user-attachments/assets/80291319-0397-4f70-9a07-bf6af8cc18af" />

<img width="554" height="475" alt="Image" src="https://github.com/user-attachments/assets/ab067488-a214-436d-86bc-420aed909903" />

<img width="1269" height="373" alt="Image" src="https://github.com/user-attachments/assets/36cbba34-45b8-42c7-afbd-149f354c7db5" />

<img width="554" height="872" alt="Image" src="https://github.com/user-attachments/assets/08a7979e-e035-48a9-9638-f1e08829422e" />

<img width="1269" height="713" alt="Image" src="https://github.com/user-attachments/assets/2452d208-5486-4371-8d32-ca281933adc5" />

<img width="1269" height="770" alt="Image" src="https://github.com/user-attachments/assets/fbf86374-020a-4a61-bad6-ac9889ce021a" />

<img width="1269" height="656" alt="Image" src="https://github.com/user-attachments/assets/f700b9fa-9654-4270-aa94-2c588b894a1e" />



## 二、数据流说明

### ① 数据爬取（[craw.ipynb](myflask2/Practical%20Training/craw.ipynb)）

使用 Selenium 自动化爬取某网站网泰安市二手房成交数据：

- **数据来源**：[ta.lianjia.com](https://ta.lianjia.com/chengjiao/)（某网站-泰安成交记录，**该数据个人仅作学习、项目展示和代码分享使用，如您基于本项目代码进行二次开发，请遵守相关网站服务协议及适用法律法规，如商业使用需自行承担由此产生的相关责任**
- **爬取方式**：Selenium + Chrome 远程调试端口接管浏览器，逐页遍历并进入每套房源详情页采集
- **爬取范围**：第 10～101 页，共约 3,000 条成交记录
- **采集字段**（33 个）：

| 类别 | 字段 |
|------|------|
| 位置信息 | 区域、子区域、楼盘名称、经度、纬度 |
| 交易信息 | 成交时间、成交价（万元）、成交单价（元/㎡）、挂牌价格、成交周期 |
| 热度指标 | 调价次数、带看次数、关注人数、浏览次数 |
| 房屋属性 | 房屋户型、所在楼层、建筑面积、户型结构、套内面积、建筑类型、房屋朝向、建成年代、装修情况、建筑结构 |
| 其他 | 供暖方式、梯户比例、配备电梯、某网站编号、交易权属、挂牌时间、房屋用途、房屋年限、房权所属 |

- **输出**：`lianjia.csv`

### ② 数据清洗与特征工程（[handle_data.ipynb](myflask2/Practical%20Training/handle_data.ipynb)）

对 3,000 条原始数据进行系统化清洗：

| 步骤 | 操作 | 说明 |
|------|------|------|
| 1 | 删除全空列 | 供暖方式、某网站编号、套内面积（全部为空） |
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

### ③ 模型训练、评估与可视化（[buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb)）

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

**可视化分析：**

| 图表 | 内容 |
|------|------|
| 相关性热力图 | 全特征 Pearson 相关系数，辅助特征筛选 |
| 三模型性能对比柱状图 | R² / MAE / MSE 三指标横向对比 |
| 训练集 vs 测试集折线图 | 三模型各自训练/测试集指标对比，评估过拟合 |
| 超参数调优前后对比 | 随机森林 & GBDT 调优前后性能变化 |
| 预测值 vs 真实值折线图 | 测试集 598 个样本逐段对比，观察拟合偏差 |
| 残差分布折线图 | 预测值 - 真实值，检验残差是否围绕零线波动 |

模型保存为 `static/models/gbdt.model`，供 Flask 应用加载使用。

### ④ 数据库写入（[one.ipynb](myflask2/Practical%20Training/one.ipynb)）

- 从清洗后的数据中提取 555 个唯一小区名称及其经纬度坐标
- 通过 SQLAlchemy 写入 MySQL `name2location` 表
- 用于 Web 应用中根据用户输入的小区名称查询经纬度



## 部署

### ！！！.env含敏感k-v被git隐藏，请先根据本地环境在myflask2下创建.env文件，内容包含下面三个字段，然后再选择一个方式部署！！！

`MYSQL_ROOT_PASSWORD`
`MYSQL_PASSWORD`
`DEEPSEEK_API_KEY` 

### 方式一：Docker 部署（原生部署）
请先确保本地存在docker和make

执行下面命令
```bash
make docker-up
```
浏览器访问 `http://localhost`或`http://localhost:80`



### 方式二：本地部署（无nginx反向代理）
请先确保本地存在python、mysql和make

**非原生部署，需修改**：更改 `mysql_query.py` 的 host 为 `127.0.0.1`，并在本地 MySQL 中创建用户，执行下面命令
```sql
CREATE DATABASE IF NOT EXISTS house;
CREATE USER IF NOT EXISTS 'house'@'127.0.0.1' IDENTIFIED BY '你.env里填的MYSQL_PASSWORD';
GRANT ALL ON house.* TO 'house'@'127.0.0.1';
```

然后执行下面命令：

```bash
make install
make db-init
make run
```
浏览器访问 `http://localhost:9999`

> **注意**：选择docker部署，MySQL 容器的 `house` 用户由镜像首次启动时自动创建（基于 compose 中的 `MYSQL_USER` 环境变量）；选择本地部署，需要手动在本地数据库创建`house`用户。





