<a id="readme-top"></a>

<div align="center">

<h1>Resale Housing Analysis with Machine Learning</h1>

<p>
  <a href="README.md"><img src="docs/badges/language-zh-inactive.svg" alt="简体中文" /></a>
  <a href="README_EN.md"><img src="docs/badges/language-en-active.svg" alt="English" /></a>
</p>

<p>A web app combining price prediction and AI analysis for an anonymized city's resale housing market.</p>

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
  <a href="#copyright-and-license"><img src="docs/badges/copyright-en.svg" alt="Software copyright registered" /></a>
</p>

<p>
  <a href="#system-architecture">系统架构 (System Architecture)</a> ·
  <a href="#project-structure">项目结构 (Project Structure)</a> ·
  <a href="#data-and-results">数据与实验结果 (Data and Results)</a> ·
  <a href="#quick-deployment">快速部署 (Quick Deployment)</a> ·
  <a href="#project-preview">项目预览 (Project Preview)</a> ·
  <a href="#copyright-and-license">著作权与许可 (Copyright and License)</a> ·
  <a href="https://github.com/vvangce/step-by-step/blob/main/cs%28%E5%90%AB%E6%AF%95%E8%AE%BE%29/cs-%E6%9C%AC%E7%A7%91%E6%AF%95%E4%B8%9A%E8%AE%BE%E8%AE%A1.pdf">项目论文 (Project Thesis, PDF)</a>
</p>

</div>

<a id="project-overview"></a>

## 项目概览 (Project Overview)

- **Offline modeling:** collect transactions from 某链 (an anonymized property platform), clean and encode the data, compare models, and train GBDT.
- **Online prediction:** submit a development name and property details, look up coordinates in MySQL, predict the total price with GBDT inside Flask, and request supplementary analysis from DeepSeek.

<a id="system-architecture"></a>

## 系统架构 (System Architecture)

The project uses Docker Compose to orchestrate the Nginx, Flask, and MySQL containers, providing consistent runtime environments and centralized service startup. Nginx serves as the unified entry point, forwarding dynamic requests to Flask through a reverse proxy and serving static assets directly. This reduces Flask’s workload while keeping backend service ports from being exposed publicly. The Flask container includes the project core, the GBDT model, and the MySQL and DeepSeek integration modules, handling feature construction, price prediction, and analysis requests. MySQL stores development coordinates, while the external DeepSeek API provides comprehensive analysis.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/components-en-dark.svg" />
  <img src="docs/diagrams/components-en-light.svg" alt="Components and bidirectional information flow" width="100%" />
</picture>

[Diagram source](docs/diagrams/components-en.mmd)

<details open>
<summary><strong>网络关系 (Network Layout: Docker / WSL / Linux)</strong></summary>

```text
┌────────────────────────────────────────────────────────────────────────────────┐
│ Client network                                                                 │
│ Browser on any operating system                                                │
└───────────────────────┬────────────────────────────────────────────────────────┘
                        │
                        │ Windows + WSL: Windows IP:80 -> WSL IP:80
                        │ Linux: Linux IP:80
                        │ (Docker Desktop or Docker port publishing)
                        │
┌───────────────────────│────────────────────────────────────────────────────────┐
│                       │          Server network (WSL / Linux)                  │
│                       │                                                        │
│                       │ Host port 80 -> nginx:80 (Docker NAT)                  │
│                       │                                                        │
│  ┌────────────────────│─────────────────────────────────────────────────────┐  │
│  │                    │        Docker network                               │  │
│  │                    ▼                                                     │  │
│  │  ┌───────────────────────────────────┐                                   │  │
│  │  │Nginx :80                          │  Reverse proxy                    │  │
│  │  │Port 80 published to the host      │                                   │  │
│  │  └─────────────────┬─────────────────┘                                   │  │
│  │                    │ proxy_pass -> flask:9999                            │  │
│  │                    ▼                                                     │  │
│  │  ┌───────────────────────────────────┐                                   │  │
│  │  │Flask :9999                        │                                   │  │
│  │  │Internal Docker network            │                                   │  │
│  │  └─────────────────┬─────────────────┘                                   │  │
│  │                    │ PyMySQL -> mysql:3306                               │  │
│  │                    ▼                                                     │  │
│  │  ┌───────────────────────────────────┐                                   │  │
│  │  │MySQL :3306                        │                                   │  │
│  │  │Internal Docker network            │                                   │  │
│  │  └───────────────────────────────────┘                                   │  │
│  │                                                                          │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                │
└────────────────────────────────────────────────────────────────────────────────┘
```

Nginx publishes host port 80 and serves static assets. Flask and MySQL communicate over the container network. On Windows with Docker Desktop, access the app through `localhost`.

</details>

<a id="project-structure"></a>

## 项目结构 (Project Structure)

<pre>
<a href="./">house-price-prediction-web/</a>
├── <a href="README.md">README.md</a>                              # 中文说明 (Chinese README)
├── <a href="README_EN.md">README_EN.md</a>                           # 英文说明 (English README)
├── <a href="LICENSE">LICENSE</a>                               # MIT 许可证 (MIT License)
├── <a href="DISCLAIMER.md">DISCLAIMER.md</a>                         # 使用与责任说明 (Usage and liability notice)
├── <a href="Makefile">Makefile</a>                               # 部署与开发命令 (Deployment and development commands)
├── <a href="docs/diagrams/">docs/diagrams/</a>                         # 架构图与图源 (Diagrams and sources)
├── <a href="docs/images/">docs/images/</a>                           # 截图与热力图 (Screenshots and heatmap)
├── <a href="docs/badges/">docs/badges/</a>                           # 本地标签图片 (Local badge images)
└── <a href="myflask2/">myflask2/</a>
    ├── <a href="myflask2/docker-compose.yml">docker-compose.yml</a>                 # 容器编排 (Container orchestration)
    ├── <a href="myflask2/.env.example">.env.example</a>                       # 环境变量模板 (Environment template)
    ├── <a href="myflask2/flask.Dockerfile">flask.Dockerfile</a>                   # Flask 镜像 (Flask image)
    ├── <a href="myflask2/nginx.Dockerfile">nginx.Dockerfile</a>                   # Nginx 镜像 (Nginx image)
    ├── <a href="myflask2/nginx.conf">nginx.conf</a>                         # 反向代理 (Reverse proxy)
    ├── <a href="myflask2/init.sql">init.sql</a>                           # 小区坐标初始化 (Coordinate initialization)
    ├── <a href="myflask2/Practical%20Training/">Practical Training/</a>                # 数据处理与建模 (Data processing and modeling)
    │   ├── <a href="myflask2/Practical%20Training/craw.ipynb">craw.ipynb</a>                     # 采集 (Collection)
    │   ├── <a href="myflask2/Practical%20Training/handle_data.ipynb">handle_data.ipynb</a>              # 清洗与特征工程 (Cleaning and feature engineering)
    │   ├── <a href="myflask2/Practical%20Training/buildModel.ipynb">buildModel.ipynb</a>               # 训练与评估 (Training and evaluation)
    │   └── <a href="myflask2/Practical%20Training/one.ipynb">one.ipynb</a>                      # 坐标入库 (Coordinate import)
    └── <a href="myflask2/flaskProject/">flaskProject/</a>                      # Web 应用 (Web application)
        ├── <a href="myflask2/flaskProject/app.py">app.py</a>                         # 路由与项目核心 (Routes and project core)
        ├── <a href="myflask2/flaskProject/service.py">service.py</a>                     # GBDT 与 DeepSeek (GBDT and DeepSeek)
        ├── <a href="myflask2/flaskProject/mysql_query.py">mysql_query.py</a>                 # MySQL 接入 (MySQL integration)
        ├── <a href="myflask2/flaskProject/requirements.txt">requirements.txt</a>               # 运行依赖 (Runtime dependencies)
        ├── <a href="myflask2/flaskProject/static/models/gbdt.model">static/models/gbdt.model</a>       # 预测模型 (Prediction model)
        └── <a href="myflask2/flaskProject/templates/">templates/</a>                     # 表单与结果页面 (Forms and result pages)
</pre>

<a id="data-and-modeling"></a>
<a id="model-performance"></a>

<a id="data-and-results"></a>

## 数据与实验结果 (Data and Results)

The dataset comes from the anonymized platform's target city site. Model metrics are historical experiment records; see [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb) for evaluation details.

### 数据规模 (Dataset)

| Item | Details |
| --- | --- |
| Raw data | [moulian_data.csv](myflask2/Practical%20Training/moulian_data.csv): 3,000 rows × 33 columns |
| Cleaned data | [cleaned_data.csv](myflask2/Practical%20Training/cleaned_data.csv): 2,987 rows × 41 columns, including 成交价 (Transaction price), the target |
| Model input | A 40-dimensional feature vector, including longitude and latitude mapped from the development name |
| Coordinate mappings | 555 developments in MySQL's `name2location` table |

### GBDT 评估结果 (GBDT Evaluation)

| Metric | Training set | Test set |
| --- | ---: | ---: |
| R² | 0.971 | **0.829** |
| MAE (10,000 CNY) | 6.16 | **12.78** |
| MSE ((10,000 CNY)²) | 64.48 | **421.09** |

<details>
<summary><strong>实验设置、模型对比与特征重要性 (Experiment Setup, Baselines, and Feature Importance)</strong></summary>

GBDT grid search covers **180 parameter combinations** with **3-fold cross-validation**, totaling **540 fits**. The best cross-validation R² is **0.819**. Best parameters: `learning_rate=0.1`, `max_depth=3`, and `n_estimators=1000`.

The initial comparison uses a holdout test set with `test_size=0.2` and `random_state=42`. Final tuning uses a different split, so metric differences cannot be treated directly as tuning gains. The notebook also includes 5-fold cross-validation.

| Initial model | R² | MAE (10,000 CNY) | MSE ((10,000 CNY)²) |
| --- | ---: | ---: | ---: |
| Multiple linear regression | 0.598 | 19.95 | 960.05 |
| Random forest | 0.814 | 13.42 | 444.06 |
| GBDT | 0.789 | 14.70 | 504.11 |

| Leading feature | Importance |
| --- | ---: |
| 建筑面积 (Gross floor area) | 38.4% |
| 纬度 (Latitude) | 34.5% |
| 经度 (Longitude) | 13.4% |
| 楼层层数 (Total number of floors) | 4.6% |
| 室 (Number of bedrooms) | 3.0% |

</details>

<details>
<summary><strong>采集、清洗与训练流程 (Collection, Cleaning, and Training)</strong></summary>

| Stage | Entry point | Processing |
| --- | --- | --- |
| Collection | [craw.ipynb](myflask2/Practical%20Training/craw.ipynb) | Connect Selenium to Chrome, collect transactions, attributes, and coordinates, and write `moulian.csv`. |
| Cleaning | [handle_data.ipynb](myflask2/Practical%20Training/handle_data.ipynb) | Read `moulian_data.csv`, standardize missing values, units, and types, handle outliers, extract room counts, and encode categories. |
| Training | [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb) | Compare linear regression, random forest, and GBDT; run cross-validation and grid search, then save the model. |
| Coordinate import | [one.ipynb](myflask2/Practical%20Training/one.ipynb) | Extract unique development names and coordinates and import them into MySQL. |

Cleaning fills missing values with the mode of properties at the same coordinates, falling back to the global mode. The training notebook contains correlation, residual, and feature-importance plots.

Before collecting data, set `HOUSING_SOURCE_BASE_URL` in `myflask2/.env` to the target city's platform URL. The crawler output and cleaning input have different filenames; connect these files when reproducing the workflow.

</details>

<a id="quick-deployment"></a>

## 快速部署 (Quick Deployment)

Requires Docker and Docker Compose v2. The repository includes the model and database initialization data.

<details open>
<summary><strong>Docker 部署 (Docker Deployment, Recommended)</strong></summary>

Copy [myflask2/.env.example](myflask2/.env.example) to `.env` in the same directory and fill in:

```dotenv
MYSQL_ROOT_PASSWORD=your_mysql_root_password
MYSQL_PASSWORD=your_mysql_password
DEEPSEEK_API_KEY=your_deepseek_api_key
```

Run from the repository root:

```bash
docker compose --env-file myflask2/.env -f myflask2/docker-compose.yml up -d --build
```

Open **[http://localhost](http://localhost)**. MySQL creates the database and user and imports coordinates when initializing an empty data volume. Git ignores `.env`.

With Make installed, use `make docker-up`, `make docker-logs`, and `make docker-down` to manage the services.

</details>

</details open>

<details>
<summary><strong>本地运行 (Local Setup: Python + MySQL)</strong></summary>

Configure `.env` as above. In [mysql_query.py](myflask2/flaskProject/mysql_query.py), change `host='mysql'` to `host='127.0.0.1'`. Run the following in MySQL, using the same password as `MYSQL_PASSWORD`:

```sql
CREATE DATABASE IF NOT EXISTS house;
CREATE USER IF NOT EXISTS 'house'@'127.0.0.1'
  IDENTIFIED BY 'your_mysql_password';
GRANT ALL ON house.* TO 'house'@'127.0.0.1';
```

Open PowerShell at the repository root and run:

```powershell
make install
make db-init
cd myflask2/flaskProject
../../.venv/Scripts/python.exe app.py
```

Open **[http://localhost:9999](http://localhost:9999)**. Start the app from `myflask2/flaskProject/` because it loads the model using a relative path.

</details>

<a id="project-preview"></a>

## 项目预览 (Project Preview)

### 原始房屋属性相关性热力图 (Correlation Heatmap of Raw Housing Attributes)

<p align="center">
  <img src="docs/images/correlation-heatmap.png" alt="Correlation heatmap of raw housing attributes" width="100%" />
</p>

### 异常值检测 (Outlier Detection)

<p align="center">
  <img src="docs/images/legacy-02.png" alt="Interface screenshot or visualization 02" width="100%" />
</p>

### 模型评估指标对比 (Model Evaluation Metrics)

<p align="center">
  <img src="docs/images/legacy-03.png" alt="Interface screenshot or visualization 03" width="100%" />
</p>

### 网格搜索评分热力图 (Grid Search Score Heatmap)

<p align="center">
  <img src="docs/images/legacy-04.png" alt="Interface screenshot or visualization 04" width="423" />
</p>

### GBDT 网格搜索结果 (GBDT Grid Search Results)

<p align="center">
  <img src="docs/images/legacy-05.png" alt="Interface screenshot or visualization 05" width="554" />
</p>

### 模型调优前后对比 (Model Performance Before and After Tuning)

<p align="center">
  <img src="docs/images/legacy-06.png" alt="Interface screenshot or visualization 06" width="100%" />
</p>

### 预测价格与真实价格对比 (Predicted vs. Actual Prices)

<p align="center">
  <img src="docs/images/legacy-07.png" alt="Interface screenshot or visualization 07" width="554" />
</p>

### 系统分层架构 (Layered System Architecture)

<p align="center">
  <img src="docs/images/legacy-08.png" alt="Interface screenshot or visualization 08" width="100%" />
</p>

### 房价预测流程 (Price Prediction Workflow)

<p align="center">
  <img src="docs/images/legacy-09.png" alt="Interface screenshot or visualization 09" width="100%" />
</p>

### AI 综合分析流程 (AI Analysis Workflow)

<p align="center">
  <img src="docs/images/legacy-10.png" alt="Interface screenshot or visualization 10" width="100%" />
</p>

### 项目首页 (Project Home)

<p align="center">
  <img src="docs/images/home-overview.png" alt="Project Home" width="100%" />
</p>

### 模型调优介绍 (Model Tuning Overview)

<p align="center">
  <img src="docs/images/home-model-tuning.png" alt="Model Tuning Overview" width="100%" />
</p>

### AI 分析介绍 (AI Analysis Overview)

<p align="center">
  <img src="docs/images/home-ai-analysis.png" alt="AI Analysis Overview" width="100%" />
</p>

### 房价预测表单与结果 (Price Prediction Form and Result)

<p align="center">
  <img src="docs/images/price-prediction.png" alt="Price Prediction Form and Result" width="100%" />
</p>

### AI 综合分析结果 (AI Analysis Result)

<p align="center">
  <img src="docs/images/ai-analysis-result.png" alt="AI Analysis Result" width="100%" />
</p>

<a id="copyright-and-license"></a>

## 著作权、许可与责任说明 (Copyright, License, and Disclaimer)

This project has obtained software copyright registration. The copyright holder is **王策 (Wang Ce)**. Original source code and documentation are released under the [MIT License](LICENSE), permitting use, modification, and commercial use while requiring retention of the copyright and permission notices when distributing the Software. The license does not transfer copyright ownership.

Users are responsible under applicable law for their independently undertaken unlawful conduct and any associated unlawful proceeds. Publishing this project as open source does not imply the author's participation in such conduct or any sharing of its proceeds. Liability depends on applicable law and the facts; see the [Usage and Liability Notice](DISCLAIMER.md#en).

Property datasets, model weights, screenshots, and linked papers are outside the scope of this MIT grant. Third-party code and dependencies remain subject to their respective licenses.

<p align="right"><a href="#readme-top">Back to top ↑</a></p>
