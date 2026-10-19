<a id="readme-top"></a>

<div align="center">

<h1>Resale Housing Analysis with Machine Learning</h1>

<p>
  <a href="README.md"><img src="https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-555555?style=for-the-badge" alt="简体中文" /></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/English-0078D4?style=for-the-badge" alt="English" /></a>
</p>

<p>A web app combining price prediction and AI analysis for an anonymized city's resale housing market.</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&amp;logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Jupyter-.ipynb-F37626?logo=jupyter&amp;logoColor=white" alt="Jupyter Notebook (.ipynb)" />
  <img src="https://img.shields.io/badge/Flask-3.1-000000?logo=flask&amp;logoColor=white" alt="Flask 3.1" />
  <img src="https://img.shields.io/badge/scikit--learn-GBDT-F7931E?logo=scikitlearn&amp;logoColor=white" alt="scikit-learn GBDT" />
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&amp;logoColor=white" alt="Docker Compose" />
  <img src="https://img.shields.io/badge/Azure-Planned%20Deployment-0078D4" alt="Azure (planned deployment)" />
</p>

<p>
  <a href="#project-overview">项目概览 (Project Overview)</a> ·
  <a href="#project-preview">项目预览 (Project Preview)</a> ·
  <a href="#quick-deployment">快速部署 (Quick Deployment)</a> ·
  <a href="#system-architecture">系统架构 (System Architecture)</a> ·
  <a href="#data-and-modeling">数据与建模 (Data and Modeling)</a> ·
  <a href="#model-performance">模型表现 (Model Performance)</a> ·
  <a href="#project-structure">项目结构 (Project Structure)</a> ·
  <a href="https://github.com/vvangce/step-by-step/blob/main/cs%28%E5%90%AB%E6%AF%95%E8%AE%BE%29/cs-%E6%9C%AC%E7%A7%91%E6%AF%95%E4%B8%9A%E8%AE%BE%E8%AE%A1.pdf">项目论文 (Project Thesis, PDF)</a>
</p>

</div>

---

<a id="project-overview"></a>

## 项目概览 (Project Overview)

This project uses resale housing transaction data from 某市 (an anonymized city) and covers the full workflow: **data collection → data cleaning → comparison of three models → GBDT training → model evaluation → web application development → container deployment**.

After a user submits a housing development name and property details, the backend queries MySQL for the community's longitude and latitude. It combines these coordinates with form inputs such as floor area, floor level, orientation, renovation condition, and room layout to build the same vector of 40 features used during training. A trained GBDT model then predicts the property's total price. DeepSeek can supplement this prediction with an analysis of policy, population, and other factors outside the price model.

| Cleaned dataset | Community coordinate mappings | Model inputs | Test R² |
| :---: | :---: | :---: | :---: |
| **2,987 rows** | **555 communities** | **40 features** | **0.829** |

> R² comes from the project's recorded experiments; see [Model Performance](#model-performance) for details. The data file contains 41 columns, including the prediction target 成交价 (Transaction price).

| Core capability | Description |
| --- | --- |
| **Data collection** | Use Selenium to collect resale housing transactions from 某链 (an anonymized property platform) for the target city, capturing 33 raw fields including property attributes, transaction prices, and coordinates. |
| **Data cleaning and feature engineering** | Fill missing values, convert units and data types, handle outliers, and encode categorical variables before training, producing 40 input features and a transaction price target column. |
| **Data analysis and modeling** | Compare linear regression, random forest, and GBDT, and evaluate the models through visualizations and grid search. |
| **Community coordinate mapping** | Map development names to longitude and latitude to reduce manual input. During data cleaning, use records at the same coordinates to fill missing property information with the mode for that location. |
| **Price prediction** | Receive the development name and property details, query MySQL for the community's coordinates, combine them with the submitted attributes into 40 features consistent with training, and run the trained GBDT model to return a predicted total price in units of 10,000 CNY. |
| **AI analysis** | Pass the development name and predicted price to the DeepSeek API and prompt it to discuss the city's 2035 spatial plan, population movement, and other factors outside the price model. |
| **Container deployment** | Use Docker Compose to orchestrate MySQL, Flask, and Nginx. Nginx provides a shared entry point and reverse proxy, supporting subsequent cloud deployment. |

<a id="project-preview"></a>

## 项目预览 (Project Preview)

<p align="center">
  <img src="https://github.com/user-attachments/assets/103d3e67-1b36-4e75-a154-20f5340968e7" alt="Resale housing analysis project preview" width="100%" />
</p>

<details>
<summary><strong>More interface screenshots and visualizations (9 images)</strong></summary>

<p align="center">
  <img src="https://github.com/user-attachments/assets/ecf9ad7a-cfbb-4e75-98dc-ad4ed918752e" alt="Interface screenshot or visualization 02" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/d6fe7dbc-e3f0-4475-b237-52d579de26e3" alt="Interface screenshot or visualization 03" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/80291319-0397-4f70-9a07-bf6af8cc18af" alt="Interface screenshot or visualization 04" width="423" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/ab067488-a214-436d-86bc-420aed909903" alt="Interface screenshot or visualization 05" width="554" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/36cbba34-45b8-42c7-afbd-149f354c7db5" alt="Interface screenshot or visualization 06" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/08a7979e-e035-48a9-9638-f1e08829422e" alt="Interface screenshot or visualization 07" width="554" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/2452d208-5486-4371-8d32-ca281933adc5" alt="Interface screenshot or visualization 08" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/fbf86374-020a-4a61-bad6-ac9889ce021a" alt="Interface screenshot or visualization 09" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/f700b9fa-9654-4270-aa94-2c588b894a1e" alt="Interface screenshot or visualization 10" width="100%" />
</p>

</details>


<a id="quick-deployment"></a>

## 快速部署 (Quick Deployment)

**Docker + Docker Compose v2** is the recommended deployment method. The repository includes the trained model and database initialization script needed to start the web application.

### 1. 准备.env (Configure .env)

Use [.env.example](myflask2/.env.example) as a reference, create a `.env` file in `myflask2/`, and replace the placeholder values below:

```dotenv
MYSQL_ROOT_PASSWORD=your_mysql_root_password
MYSQL_PASSWORD=your_mysql_password
DEEPSEEK_API_KEY=your_deepseek_api_key
```

| Variable | Purpose |
| --- | --- |
| `MYSQL_ROOT_PASSWORD` | Root password for the MySQL container |
| `MYSQL_PASSWORD` | Password for the application's `house` database user |
| `DEEPSEEK_API_KEY` | DeepSeek API key used to generate AI analysis |

Git ignores `.env`. The DeepSeek model is currently configured as `deepseek-v4-flash` in [service.py](myflask2/flaskProject/service.py).

### 2. 拉起服务和程序 (Start the Services)

<details open>
<summary><strong>Docker deployment (recommended)</strong></summary>

Run the following command from the **repository root**, which contains the `myflask2/` directory:

```bash
docker compose --env-file myflask2/.env -f myflask2/docker-compose.yml up -d --build
```

Once the services have started, open **[http://localhost](http://localhost)**.

If Make is installed, you can also use these shortcuts:

| Action | Command |
| --- | --- |
| Build and start | `make docker-up` |
| Follow container logs | `make docker-logs` |
| Stop services | `make docker-down` |

When the MySQL container initializes an empty data volume for the first time, it creates the `house` database and user, then imports the community coordinates from `init.sql`.

</details>

<details>
<summary><strong>Local deployment with Python + MySQL (expand for instructions)</strong></summary>

**① Change the database host**

In [mysql_query.py](myflask2/flaskProject/mysql_query.py), change `host='mysql'` to `host='127.0.0.1'`.

**② Create the database and application user**

Run the following SQL in your local MySQL instance. The password must match `MYSQL_PASSWORD` in `.env`:

```sql
CREATE DATABASE IF NOT EXISTS house;
CREATE USER IF NOT EXISTS 'house'@'127.0.0.1'
  IDENTIFIED BY 'your_mysql_password';
GRANT ALL ON house.* TO 'house'@'127.0.0.1';
```

**③ Install dependencies, import the data, and start the app**

Open PowerShell at the repository root and run:

```powershell
make install
make db-init
cd myflask2/flaskProject
../../.venv/Scripts/python.exe app.py
```

The model is loaded through the relative path `./static/models/gbdt.model`, so start the application from `myflask2/flaskProject/`.

Open **[http://localhost:9999](http://localhost:9999)** in your browser.

</details>

<a id="system-architecture"></a>

## 系统架构 (System Architecture)

### 组件关系 (Component Relationships)

```mermaid
%%{init: {"flowchart": {"curve": "linear", "nodeSpacing": 48, "rankSpacing": 52, "subGraphTitleMargin": {"top": 8, "bottom": 16}}}}%%
flowchart TB
    Browser["Browser"]

    subgraph Docker["Docker Compose"]
        Nginx["Nginx :80"]

        subgraph Flask["Flask :9999 (Web application)"]
            Core["Project Core"]
            MySQLAccess["MySQL<br/>integration module"]
            GBDT["GBDT model"]
            DeepSeekAccess["DeepSeek<br/>integration module"]
        end

        MySQL["MySQL :3306"]
    end

    DeepSeek["DeepSeek API"]

    Browser -->|"HTTP request"| Nginx
    Nginx -->|"HTTP request<br/>(reverse proxy)"| Core
    Core -->|"Development name"| MySQLAccess
    Core -->|"40-dimensional<br/>feature vector<br/>(including mapped<br/>longitude and latitude)"| GBDT
    Core -->|"Development name<br/>and predicted price"| DeepSeekAccess
    MySQLAccess -->|"Development name"| MySQL
    DeepSeekAccess -->|"Development name<br/>and predicted price"| DeepSeek

    Nginx -->|"HTTP response"| Browser
    Core -->|"HTTP response"| Nginx
    MySQLAccess -->|"Development<br/>coordinates"| Core
    GBDT -->|"Predicted price<br/>(10,000 CNY units)"| Core
    DeepSeekAccess -->|"Comprehensive<br/>analysis"| Core
    MySQL -->|"Development<br/>coordinates"| MySQLAccess
    DeepSeek -->|"Comprehensive<br/>analysis"| DeepSeekAccess

    style Flask fill:none,stroke:currentColor,stroke-width:2px
    linkStyle default stroke:currentColor
```

### 网络关系 (Network Layout)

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

Nginx publishes **port 80** to the host and serves static assets directly. Flask and MySQL communicate over the Docker network. On Windows with Docker Desktop, the published port is accessible through `localhost`.

### 技术栈与职责 (Technology Stack and Responsibilities)

| Layer | Technologies | Responsibilities |
| --- | --- | --- |
| User interface | HTML, CSS, JavaScript, Bootstrap, Layui, jQuery | Form input, page navigation, and prediction and analysis results |
| Web service | Python 3.12, Flask | Request handling, feature construction, and session management |
| Prediction model | scikit-learn, GBDT, Joblib | Model training, serialization, and inference |
| AI analysis | DeepSeek API | Analysis prompted with the development name, predicted price, and planning context |
| Data storage | MySQL 8.0, PyMySQL | Storage and lookup of development names and coordinates |
| Data analysis | Selenium, Pandas, NumPy, Matplotlib, Seaborn | Collection, cleaning, feature engineering, and visualization |
| Deployment | Docker (WSL), Docker Compose, Nginx | Container orchestration, reverse proxy, and static asset serving |

<a id="data-and-modeling"></a>

## 数据与建模 (Data and Modeling)

| Stage | Entry point | Main tasks |
| --- | --- | --- |
| **01 · Data collection** | [craw.ipynb](myflask2/Practical%20Training/craw.ipynb) | Collect resale housing transactions using Selenium and Chrome, covering 33 raw fields. |
| **02 · Cleaning and feature engineering** | [handle_data.ipynb](myflask2/Practical%20Training/handle_data.ipynb) | Handle missing values, units, categories, and outliers, producing a data file with 2,987 rows and 41 columns. |
| **03 · Model training and evaluation** | [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb) | Compare three regression models, run cross-validation and grid search, create visualizations, and save the GBDT model. |
| **04 · Coordinate import** | [one.ipynb](myflask2/Practical%20Training/one.ipynb) | Extract 555 unique developments and their coordinates from `moulian_data.csv` and write them to the `name2location` table through SQLAlchemy. |

The crawler connects to Chrome through remote debugging, visits pages 10–101, and writes records to `moulian.csv`. The cleaning notebook reads the repository's `moulian_data.csv`, which contains **3,000 rows and 33 columns**.

To run the crawler, set `HOUSING_SOURCE_BASE_URL` in your local `myflask2/.env` to the root URL of the anonymized platform's target city site. This setting is only required for the collection notebook; the web application does not need it.

<details>
<summary><strong>View collected fields and the cleaning workflow</strong></summary>

**Raw data fields**

Chinese column names are retained below, followed by their English translations, so they can be matched directly to the CSV files and notebooks.

| Category | Fields |
| --- | --- |
| Location | 区域 (District), 子区域 (Subdistrict), 楼盘名称 (Development name), 经度 (Longitude), 纬度 (Latitude) |
| Transaction | 成交时间 (Transaction date), 成交价 (Transaction price), 成交单价 (Transaction price per square meter), 挂牌价格 (Listing price), 成交周期 (Time to sale) |
| Interest and activity | 调价 (Price adjustments), 带看 (Property viewings), 关注 (Followers), 浏览 (Page views) |
| Property attributes | 房屋户型 (Room layout), 所在楼层 (Floor level), 建筑面积 (Gross floor area), 户型结构 (Layout type), 套内面积 (Interior floor area), 建筑类型 (Building type), 房屋朝向 (Orientation), 建成年代 (Year built), 装修情况 (Renovation condition), 建筑结构 (Structural system) |
| Other | 供暖方式 (Heating type), 梯户比例 (Elevator-to-household ratio), 配备电梯 (Elevator availability), 某链编号 (Anonymized platform listing ID), 交易权属 (Transaction ownership category), 挂牌时间 (Listing date), 房屋用途 (Property use), 房屋年限 (Property holding period), 房权所属 (Ownership status) |

**Cleaning and feature engineering**

| Step | Processing |
| :---: | --- |
| 1 | Drop entirely empty columns, including 供暖方式 (Heating type), 某链编号 (Platform listing ID), and 套内面积 (Interior floor area). |
| 2 | Convert placeholder values such as 暂无数据 (No data) and 未知 (Unknown) into missing values. |
| 3 | Standardize price and area units, such as converting transaction prices per square meter from CNY/m² to 10,000 CNY/m². |
| 4 | Convert floor area and year built to numeric types, and time fields to dates. |
| 5 | Split 所在楼层 (Floor level) into the floor category and the building's total number of floors. |
| 6 | Use correlation analysis to guide feature selection and remove redundant fields, including transaction price per square meter. |
| 7 | Fill missing values with the mode of properties at the same coordinates; use the global mode when no suitable match exists. |
| 8 | Check and handle outliers using IQR with `whis=3`. |
| 9 | Extract 室 (Bedrooms), 厅 (Living rooms), 厨 (Kitchens), and 卫 (Bathrooms), and apply one-hot encoding to categorical features such as orientation. |

The output file, `cleaned_data.csv`, contains **40 input features + 1 transaction price target column**.

The 40 input features consist of 9 numeric features and encoded categories for orientation (8), floor level (3), layout type (3), building type (4), renovation condition (4), elevator availability (2), property use (5), and ownership status (2).

</details>

<a id="model-performance"></a>

## 模型表现 (Model Performance)

The final model is **GBDT (Gradient Boosting Decision Trees)**. The values below are historical experiment results recorded by the project. See [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb) for the training and evaluation workflow.

| Metric | Training set | Test set |
| --- | ---: | ---: |
| R² | 0.971 | **0.829** |
| MAE (10,000 CNY) | 6.16 | **12.78** |
| MSE ((10,000 CNY)²) | 64.48 | **421.09** |

The GBDT grid search evaluates **180 parameter combinations** with 3-fold cross-validation, totaling **540 cross-validation fits**. The recorded best cross-validation R² is **0.819**, with the following parameters:

```python
learning_rate = 0.1
max_depth = 3
n_estimators = 1000
```

<details>
<summary><strong>View baseline comparisons, feature importance, and visualizations</strong></summary>

**Baseline model comparison**

The table below reports results on a fixed holdout test set (`test_size=0.2`, `random_state=42`). The notebook also includes 5-fold cross-validation. The initial comparison and final tuning use different data splits, so interpret the results in the context of each experiment.

| Model | R² | MAE (10,000 CNY) | MSE ((10,000 CNY)²) |
| --- | ---: | ---: | ---: |
| Multiple linear regression | 0.598 | 19.95 | 960.05 |
| Random forest | 0.814 | 13.42 | 444.06 |
| GBDT | 0.789 | 14.70 | 504.11 |

**Top five features by importance**

| Rank | Feature | Importance |
| :---: | --- | ---: |
| 1 | 建筑面积 (Gross floor area) | 38.4% |
| 2 | 纬度 (Latitude) | 34.5% |
| 3 | 经度 (Longitude) | 13.4% |
| 4 | 楼层层数 (Total number of floors) | 4.6% |
| 5 | 室 (Number of bedrooms) | 3.0% |

**Visualizations**

| Chart | What it shows |
| --- | --- |
| Correlation heatmap | Relationships between features to support feature selection |
| Comparison of three models | Differences in R², MAE, and MSE |
| Training versus test comparison | Fit and generalization differences |
| Before-and-after tuning comparison | Metric changes for random forest and GBDT |
| Predicted versus actual prices | Prediction deviations on test samples |
| Residual distribution | Distribution of prediction errors |

</details>

<a id="project-structure"></a>

## 项目结构 (Project Structure)

Click a file or directory to open it. Original paths are preserved; Chinese descriptions are followed by English translations in parentheses.

<pre>
<a href="./">house-price-prediction-web/</a>
├── <a href="README.md">README.md</a>                         # 中文说明 (Chinese README)
├── <a href="README_EN.md">README_EN.md</a>                      # 英文说明 (English README)
├── <a href="Makefile">Makefile</a>                            # 安装、启动与容器管理命令 (Installation, startup, and container commands)
├── <a href="requirements.txt">requirements.txt</a>                    # 根目录 Python 依赖清单 (Python dependency list at the repository root)
└── <a href="myflask2/">myflask2/</a>
    ├── .env                            # 本地创建，不纳入版本控制 (Create locally; excluded from version control)
    ├── <a href="myflask2/.env.example">.env.example</a>                    # 环境变量配置示例 (Example environment configuration)
    ├── <a href="myflask2/docker-compose.yml">docker-compose.yml</a>              # MySQL + Flask + Nginx
    ├── <a href="myflask2/flask.Dockerfile">flask.Dockerfile</a>                # Flask 镜像 (Flask image)
    ├── <a href="myflask2/nginx.Dockerfile">nginx.Dockerfile</a>                # Nginx 镜像 (Nginx image)
    ├── <a href="myflask2/nginx.conf">nginx.conf</a>                      # 反向代理与静态资源配置 (Reverse proxy and static asset configuration)
    ├── <a href="myflask2/init.sql">init.sql</a>                        # 数据库初始化与小区坐标数据 (Database initialization and community coordinates)
    ├── <a href="myflask2/Practical%20Training/">Practical Training/</a>
    │   ├── <a href="myflask2/Practical%20Training/craw.ipynb">craw.ipynb</a>                  # 数据采集 (Data collection)
    │   ├── <a href="myflask2/Practical%20Training/handle_data.ipynb">handle_data.ipynb</a>           # 数据清洗与特征工程 (Data cleaning and feature engineering)
    │   ├── <a href="myflask2/Practical%20Training/buildModel.ipynb">buildModel.ipynb</a>            # 模型训练、调参与评估 (Model training, tuning, and evaluation)
    │   ├── <a href="myflask2/Practical%20Training/one.ipynb">one.ipynb</a>                   # 小区坐标入库与特征核对 (Coordinate import and feature checks)
    │   ├── <a href="myflask2/Practical%20Training/moulian.csv">moulian.csv</a>                 # 采集脚本输出 (Crawler output)
    │   ├── <a href="myflask2/Practical%20Training/moulian_data.csv">moulian_data.csv</a>            # 清洗流程使用的原始数据 (Raw data used by the cleaning workflow)
    │   └── <a href="myflask2/Practical%20Training/cleaned_data.csv">cleaned_data.csv</a>            # 清洗后的数据 (Cleaned data)
    └── <a href="myflask2/flaskProject/">flaskProject/</a>
        ├── <a href="myflask2/flaskProject/app.py">app.py</a>                      # 路由、表单处理与会话 (Routes, form handling, and sessions)
        ├── <a href="myflask2/flaskProject/service.py">service.py</a>                  # 模型推理与 DeepSeek 调用 (Model inference and DeepSeek calls)
        ├── <a href="myflask2/flaskProject/mysql_query.py">mysql_query.py</a>              # 数据库查询 (Database queries)
        ├── <a href="myflask2/flaskProject/requirements.txt">requirements.txt</a>            # 应用与容器安装依赖 (Application and container dependencies)
        ├── <a href="myflask2/flaskProject/static/">static/</a>
        │   └── <a href="myflask2/flaskProject/static/models/gbdt.model">models/gbdt.model</a>       # Web 应用加载的模型 (Model loaded by the web app)
        └── <a href="myflask2/flaskProject/templates/">templates/</a>
            ├── <a href="myflask2/flaskProject/templates/index.html">index.html</a>              # 主页面与导航 (Main page and navigation)
            ├── <a href="myflask2/flaskProject/templates/welcome.html">welcome.html</a>            # 欢迎页 (Welcome page)
            ├── <a href="myflask2/flaskProject/templates/predict.html">predict.html</a>            # 房价预测表单 (Price prediction form)
            └── <a href="myflask2/flaskProject/templates/aigc.html">aigc.html</a>               # AI 分析结果 (AI analysis results)
</pre>

---

The data comes from **某链 (an anonymized property platform), 某市 (an anonymized city)** and is used for learning, project demonstrations, and code sharing. When collecting or reusing data, follow the source website's terms of service and applicable laws and regulations.

<p align="right"><a href="#readme-top">Back to top ↑</a></p>
