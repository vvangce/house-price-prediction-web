<a id="readme-top"></a>

<div align="center">

<h1>基于机器学习的二手房分析 Web 应用</h1>

<p>
  <a href="README.md"><img src="docs/badges/language-zh-active.svg" alt="简体中文" /></a>
  <a href="README_EN.md"><img src="docs/badges/language-en-inactive.svg" alt="English" /></a>
</p>

<p>面向某市二手房市场，连接机器学习预测与 AI 综合分析。</p>

<p>
  <img src="docs/badges/jupyter.svg" alt="Jupyter Notebook (.ipynb)" />
  <img src="docs/badges/selenium.svg" alt="Selenium Web Scraping" />
  <img src="docs/badges/pandas.svg" alt="pandas Data Processing" />
  <img src="docs/badges/scikit-learn.svg" alt="scikit-learn GBDT" />
  <img src="docs/badges/matplotlib.svg" alt="Matplotlib Visualization" />
</p>

<p>
  <img src="docs/badges/flask.svg" alt="Flask 3.1" />
  <img src="docs/badges/mysql.svg" alt="MySQL Database" />
  <img src="docs/badges/deepseek.svg" alt="DeepSeek API" />
  <img src="docs/badges/docker-compose.svg" alt="Docker Compose" />
  <img src="docs/badges/nginx.svg" alt="Nginx Reverse Proxy" />
  <img src="docs/badges/makefile.svg" alt="Makefile Automation" />
</p>

<p>
  <a href="LICENSE"><img src="docs/badges/license-mit.svg" alt="MIT License" /></a>
  <a href="#copyright-and-license"><img src="docs/badges/copyright-zh.svg" alt="软件著作权已登记" /></a>
</p>

<p>
  <a href="#system-architecture">系统架构</a> ·
  <a href="#project-structure">项目结构</a> ·
  <a href="#data-and-results">数据与实验结果</a> ·
  <a href="#quick-deployment">快速部署</a> ·
  <a href="#project-preview">项目预览</a> ·
  <a href="#copyright-and-license">著作权与许可</a> ·
  <a href="https://github.com/vvangce/step-by-step/blob/main/cs%28%E5%90%AB%E6%AF%95%E8%AE%BE%29/cs-%E6%9C%AC%E7%A7%91%E6%AF%95%E4%B8%9A%E8%AE%BE%E8%AE%A1.pdf">项目论文（PDF）</a>
</p>

</div>

<a id="project-overview"></a>

## 项目概览

- **离线建模**：采集某链成交记录，完成清洗、特征工程、模型比较与 GBDT 训练。
- **在线预测**：提交楼盘名称和房产属性，查询 MySQL 获取经纬度，由 Flask 内的 GBDT 模型预测总价，再通过 DeepSeek 生成综合分析。

<a id="system-architecture"></a>

## 系统架构

项目通过 Docker Compose 编排 Nginx、Flask 和 MySQL 容器，统一管理运行环境与服务启动。Nginx 提供统一访问入口，通过反向代理将动态请求转发至 Flask，并直接提供静态资源，减少 Flask 的处理负担，同时避免直接暴露后端服务端口。Flask 容器内包含项目核心、GBDT 模型及 MySQL、DeepSeek 接入模块，负责特征构建、房价预测与分析请求；MySQL 存储小区坐标，DeepSeek API 在容器环境外提供综合分析

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/components-zh-dark.svg" />
  <img src="docs/diagrams/components-zh-light.svg" alt="组件关系与双向信息流" width="100%" />
</picture>

[图源](docs/diagrams/components-zh.mmd)

<details open>
<summary><strong>网络关系（Docker / WSL / Linux）</strong></summary>

```
┌─────────────────────────────────────────────────────────────────┐
│                                                     客户端网络   │
│                                                                 │
│                                         环境：任意操作系统浏览器  │
│                                                                 │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     │ 若 WSL，windows IP:80 → WSL IP:80
                     │ 若 Linux， Linux IP:80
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

Nginx 发布宿主机的 80 端口并提供静态资源；Flask 与 MySQL 通过容器网络通信。Windows 使用 Docker Desktop 时可访问 `localhost`。

</details>

<a id="project-structure"></a>

## 项目结构

<pre>
<a href="./">house-price-prediction-web/</a>
├── <a href="README.md">README.md</a>                              # 中文说明
├── <a href="README_EN.md">README_EN.md</a>                           # 英文说明
├── <a href="LICENSE">LICENSE</a>                               # MIT 许可证
├── <a href="DISCLAIMER.md">DISCLAIMER.md</a>                         # 使用与责任说明
├── <a href="Makefile">Makefile</a>                               # 部署与开发命令
├── <a href="docs/diagrams/">docs/diagrams/</a>                         # 架构图与图源
├── <a href="docs/images/">docs/images/</a>                           # 截图与热力图
├── <a href="docs/badges/">docs/badges/</a>                           # 本地标签图片
└── <a href="myflask2/">myflask2/</a>
    ├── <a href="myflask2/docker-compose.yml">docker-compose.yml</a>                 # 容器编排
    ├── <a href="myflask2/.env.example">.env.example</a>                       # 环境变量模板
    ├── <a href="myflask2/flask.Dockerfile">flask.Dockerfile</a>                   # Flask 镜像
    ├── <a href="myflask2/nginx.Dockerfile">nginx.Dockerfile</a>                   # Nginx 镜像
    ├── <a href="myflask2/nginx.conf">nginx.conf</a>                         # 反向代理
    ├── <a href="myflask2/init.sql">init.sql</a>                           # 小区坐标初始化
    ├── <a href="myflask2/Practical%20Training/">Practical Training/</a>                # 数据处理与建模
    │   ├── <a href="myflask2/Practical%20Training/craw.ipynb">craw.ipynb</a>                     # 采集
    │   ├── <a href="myflask2/Practical%20Training/handle_data.ipynb">handle_data.ipynb</a>              # 清洗与特征工程
    │   ├── <a href="myflask2/Practical%20Training/buildModel.ipynb">buildModel.ipynb</a>               # 训练与评估
    │   └── <a href="myflask2/Practical%20Training/one.ipynb">one.ipynb</a>                      # 坐标入库
    └── <a href="myflask2/flaskProject/">flaskProject/</a>                      # Web 应用
        ├── <a href="myflask2/flaskProject/app.py">app.py</a>                         # 路由与项目核心
        ├── <a href="myflask2/flaskProject/service.py">service.py</a>                     # GBDT 与 DeepSeek
        ├── <a href="myflask2/flaskProject/mysql_query.py">mysql_query.py</a>                 # MySQL 接入
        ├── <a href="myflask2/flaskProject/requirements.txt">requirements.txt</a>               # 运行依赖
        ├── <a href="myflask2/flaskProject/static/models/gbdt.model">static/models/gbdt.model</a>       # 预测模型
        └── <a href="myflask2/flaskProject/templates/">templates/</a>                     # 表单与结果页面
</pre>

<a id="数据与建模"></a>
<a id="模型表现"></a>

<a id="data-and-results"></a>

## 数据与实验结果

数据来自某链某市站点。模型指标为项目历史实验记录，评估过程见 [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb)。

### 数据规模

| 项目 | 内容 |
| --- | --- |
| 原始数据 | [moulian_data.csv](myflask2/Practical%20Training/moulian_data.csv)：3,000 行 × 33 列 |
| 清洗后数据 | [cleaned_data.csv](myflask2/Practical%20Training/cleaned_data.csv)：2,987 行 × 41 列，含目标列「成交价」 |
| 模型输入 | 40 维度特征向量，包含由楼盘名称转换得到的经纬度 |
| 坐标映射 | 555 个小区，存于 MySQL 的 `name2location` 表 |

### GBDT 评估结果

| 指标 | 训练集 | 测试集 |
| --- | ---: | ---: |
| R² | 0.971 | **0.829** |
| MAE（万元） | 6.16 | **12.78** |
| MSE（万元²） | 64.48 | **421.09** |

<details>
<summary><strong>实验设置、模型对比与特征重要性</strong></summary>

GBDT 网格搜索覆盖 **180 组参数**，采用 **3 折交叉验证**，共 **540 次拟合**；最佳交叉验证 R² 为 **0.819**。最优参数：`learning_rate=0.1`、`max_depth=3`、`n_estimators=1000`。

初始模型对比使用 `test_size=0.2`、`random_state=42` 的留出测试集。它与最终调参的数据划分不同，不能直接将差值视为调参收益；Notebook 另包含 5 折交叉验证。

| 初始模型 | R² | MAE（万元） | MSE（万元²） |
| --- | ---: | ---: | ---: |
| 多元线性回归 | 0.598 | 19.95 | 960.05 |
| 随机森林 | 0.814 | 13.42 | 444.06 |
| GBDT | 0.789 | 14.70 | 504.11 |

| 主要特征 | 重要性 |
| --- | ---: |
| 建筑面积 | 38.4% |
| 纬度 | 34.5% |
| 经度 | 13.4% |
| 楼层层数 | 4.6% |
| 室（房间数） | 3.0% |

</details>

<details>
<summary><strong>采集、清洗与训练流程</strong></summary>

| 阶段 | 入口 | 处理内容 |
| --- | --- | --- |
| 采集 | [craw.ipynb](myflask2/Practical%20Training/craw.ipynb) | Selenium 连接 Chrome，采集成交记录、房屋属性和坐标，输出 `moulian.csv`。 |
| 清洗 | [handle_data.ipynb](myflask2/Practical%20Training/handle_data.ipynb) | 读取 `moulian_data.csv`，统一空值、单位和类型，处理异常值，拆分户型并编码类别。 |
| 训练 | [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb) | 比较线性回归、随机森林与 GBDT，交叉验证、网格搜索并保存模型。 |
| 坐标入库 | [one.ipynb](myflask2/Practical%20Training/one.ipynb) | 提取唯一楼盘及经纬度，写入 MySQL。 |

清洗时优先使用相同经纬度房源的众数填补缺失值，无匹配时使用全局众数。相关性、残差和特征重要性图见训练 Notebook。

运行采集前，在 `myflask2/.env` 中设置 `HOUSING_SOURCE_BASE_URL` 为某链目标城市站点的根地址。采集输出与清洗输入使用不同文件名，复现时需衔接数据文件。

</details>

<a id="quick-deployment"></a>

## 快速部署

需要 Docker 与 Docker Compose v2。仓库已包含模型和数据库初始化数据。

<details open>
<summary><strong>Docker 部署（推荐）</strong></summary>

将 [myflask2/.env.example](myflask2/.env.example) 复制为同目录下的 `.env`，填写：

```dotenv
MYSQL_ROOT_PASSWORD=your_mysql_root_password
MYSQL_PASSWORD=your_mysql_password
DEEPSEEK_API_KEY=your_deepseek_api_key
```

在仓库根目录执行：

```bash
docker compose --env-file myflask2/.env -f myflask2/docker-compose.yml up -d --build
```

访问 **[http://localhost](http://localhost)**。MySQL 首次初始化空数据卷时创建数据库与用户，并导入小区坐标；`.env` 已被 Git 忽略。

已安装 Make 时，也可使用 `make docker-up`、`make docker-logs`、`make docker-down` 管理服务。

</details>

<details open>
<summary><strong>本地运行（Python + MySQL）</strong></summary>

先配置上述 `.env`。将 [mysql_query.py](myflask2/flaskProject/mysql_query.py) 中的 `host='mysql'` 改为 `host='127.0.0.1'`，并在 MySQL 中执行，用户密码与 `MYSQL_PASSWORD` 保持一致：

```sql
CREATE DATABASE IF NOT EXISTS house;
CREATE USER IF NOT EXISTS 'house'@'127.0.0.1'
  IDENTIFIED BY 'your_mysql_password';
GRANT ALL ON house.* TO 'house'@'127.0.0.1';
```

在仓库根目录打开 PowerShell，执行：

```powershell
make install
make db-init
cd myflask2/flaskProject
../../.venv/Scripts/python.exe app.py
```

访问 **[http://localhost:9999](http://localhost:9999)**。模型使用相对路径加载，本地启动目录需为 `myflask2/flaskProject/`。

</details>

<a id="project-preview"></a>

## 项目预览

### 原始房屋属性相关性热力图

<p align="center">
  <img src="docs/images/correlation-heatmap.png" alt="原始房屋属性相关性热力图" width="100%" />
</p>

### 异常值检测

<p align="center">
  <img src="docs/images/legacy-02.png" alt="项目界面与可视化截图 02" width="100%" />
</p>

### 模型评估指标对比

<p align="center">
  <img src="docs/images/legacy-03.png" alt="项目界面与可视化截图 03" width="100%" />
</p>

### 网格搜索评分热力图

<p align="center">
  <img src="docs/images/legacy-04.png" alt="项目界面与可视化截图 04" width="423" />
</p>

### GBDT 网格搜索结果

<p align="center">
  <img src="docs/images/legacy-05.png" alt="项目界面与可视化截图 05" width="554" />
</p>

### 模型调优前后对比

<p align="center">
  <img src="docs/images/legacy-06.png" alt="项目界面与可视化截图 06" width="100%" />
</p>

### 预测价格与真实价格对比

<p align="center">
  <img src="docs/images/legacy-07.png" alt="项目界面与可视化截图 07" width="554" />
</p>

### 系统分层架构

<p align="center">
  <img src="docs/images/legacy-08.png" alt="项目界面与可视化截图 08" width="100%" />
</p>

### 房价预测流程

<p align="center">
  <img src="docs/images/legacy-09.png" alt="项目界面与可视化截图 09" width="100%" />
</p>

### AI 综合分析流程

<p align="center">
  <img src="docs/images/legacy-10.png" alt="项目界面与可视化截图 10" width="100%" />
</p>

### 项目首页

<p align="center">
  <img src="docs/images/home-overview.png" alt="项目首页" width="100%" />
</p>

### 模型调优介绍

<p align="center">
  <img src="docs/images/home-model-tuning.png" alt="模型调优介绍" width="100%" />
</p>

### AI 分析介绍

<p align="center">
  <img src="docs/images/home-ai-analysis.png" alt="AI 分析介绍" width="100%" />
</p>

### 房价预测表单与结果

<p align="center">
  <img src="docs/images/price-prediction.png" alt="房价预测表单与结果" width="100%" />
</p>

### AI 综合分析结果

<p align="center">
  <img src="docs/images/ai-analysis-result.png" alt="AI 综合分析结果" width="100%" />
</p>

<a id="copyright-and-license"></a>

## 著作权、许可与责任说明

本项目已取得计算机软件著作权登记，著作权人：**王策**。原创源码与自编文档采用 [MIT 许可证](LICENSE)，允许使用、修改和商用，分发时须保留版权与许可声明。开源授权不转让著作权。

使用者独立实施的违法行为及相关违法所得，由其依法承担相应责任；本项目的开源发布不代表作者参与相关行为或分享其收益。具体责任以适用法律和事实为准，详见[使用与责任说明](DISCLAIMER.md#zh-cn)。

房产数据、模型权重、截图及链接论文不纳入上述 MIT 授权范围；第三方代码和依赖按各自许可使用。

<p align="right"><a href="#readme-top">返回顶部 ↑</a></p>
