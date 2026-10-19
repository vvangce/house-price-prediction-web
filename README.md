<a id="readme-top"></a>

<div align="center">

<h1>基于机器学习的二手房分析Web端应用</h1>

<p>
  <a href="README.md"><img src="https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-0078D4?style=for-the-badge" alt="简体中文" /></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/English-555555?style=for-the-badge" alt="English" /></a>
</p>

<p>面向某市二手房市场，连接机器学习预测与 AI 综合分析。</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&amp;logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Jupyter-.ipynb-F37626?logo=jupyter&amp;logoColor=white" alt="Jupyter Notebook (.ipynb)" />
  <img src="https://img.shields.io/badge/Flask-3.1-000000?logo=flask&amp;logoColor=white" alt="Flask 3.1" />
  <img src="https://img.shields.io/badge/scikit--learn-GBDT-F7931E?logo=scikitlearn&amp;logoColor=white" alt="scikit-learn GBDT" />
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&amp;logoColor=white" alt="Docker Compose" />
  <img src="https://img.shields.io/badge/Azure-%E8%AE%A1%E5%88%92%E9%83%A8%E7%BD%B2-0078D4" alt="Azure（计划部署）" />
</p>

<p>
  <a href="#项目概览">项目概览</a> ·
  <a href="#项目预览">项目预览</a> ·
  <a href="#快速部署">快速部署</a> ·
  <a href="#系统架构">系统架构</a> ·
  <a href="#数据与建模">数据与建模</a> ·
  <a href="#模型表现">模型表现</a> ·
  <a href="#项目结构">项目结构</a> ·
  <a href="https://github.com/vvangce/step-by-step/blob/main/cs%28%E5%90%AB%E6%AF%95%E8%AE%BE%29/cs-%E6%9C%AC%E7%A7%91%E6%AF%95%E4%B8%9A%E8%AE%BE%E8%AE%A1.pdf">项目论文（PDF）</a>
</p>

</div>

---

## 项目概览

本项目以某市二手房成交数据为基础，覆盖**数据采集 → 数据清洗 → 三大模型比较 → GBDT模型训练 → 模型测试 → Web 应用构建 → 容器化部署**的完整流程。

用户提交楼盘名称及房产属性后，后端查询 MySQL 获取该小区的经纬度，结合前端用户填写的面积、楼层、朝向、装修、户型等表单信息，构建与训练阶段一致的 40 维特征向量，调用已训练的 GBDT 模型预测房屋总价；随后可结合 DeepSeek，结合政策和人口等模型没有涵盖的特征，生成关于该二手房产的综合分析。

| 清洗后数据 | 小区坐标映射 | 模型输入 | 测试集 R² |
| :---: | :---: | :---: | :---: |
| **2,987 条** | **555 个小区** | **40 个特征** | **0.829** |

> R² 为项目已记录的实验结果，评估细节见[模型表现](#模型表现)。数据文件共 41 列，其中 1 列为预测目标「成交价」。

| 项目核心能力 | 说明 |
| --- | --- |
| **数据采集** | 使用 Selenium 采集某链某市二手房成交记录，提取房屋属性、成交价格、经纬度等 33 个原始字段。 |
| **数据清洗与特征工程** | 在建模前完成缺失值填充、单位与类型转换、异常值处理及类别编码，生成包含 40 个输入特征和成交价目标列的训练数据。 |
| **数据分析与建模** | 对比线性回归、随机森林与 GBDT，并通过可视化和网格搜索评估模型。 |
| **小区坐标映射** | 将楼盘名称映射为经纬度，减少用户需要填写的繁杂数据，并根据经纬度自动填充相同小区的房产信息，以该地的众数来填充空值。 |
| **房价预测** | 用户提交楼盘名称及房产属性后，后端先查询 MySQL 获取该小区的经纬度，再结合前端用户填写的面积、楼层、朝向、装修、户型等表单信息，构建与训练阶段一致的 40 维特征向量，调用已训练的 GBDT 模型，返回以万元为单位的预测总价。 |
| **AI 综合分析** | 将楼盘名称与预测价格交DeepSeek API，分析某市 2035 国土空间规划和人口流动等模型没有涵盖的特征，最终给出综合分析。 |
| **容器化部署** | 使用 Docker Compose 编排 MySQL、Flask 与 Nginx，由 Nginx 提供统一访问入口并实现反向代理，方便后期项目上云，一键部署 |

## 项目预览

<p align="center">
  <img src="https://github.com/user-attachments/assets/103d3e67-1b36-4e75-a154-20f5340968e7" alt="二手房分析项目预览" width="100%" />
</p>

<details>
<summary><strong>展开更多界面与可视化截图（9 张）</strong></summary>

<p align="center">
  <img src="https://github.com/user-attachments/assets/ecf9ad7a-cfbb-4e75-98dc-ad4ed918752e" alt="项目界面与可视化截图 02" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/d6fe7dbc-e3f0-4475-b237-52d579de26e3" alt="项目界面与可视化截图 03" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/80291319-0397-4f70-9a07-bf6af8cc18af" alt="项目界面与可视化截图 04" width="423" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/ab067488-a214-436d-86bc-420aed909903" alt="项目界面与可视化截图 05" width="554" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/36cbba34-45b8-42c7-afbd-149f354c7db5" alt="项目界面与可视化截图 06" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/08a7979e-e035-48a9-9638-f1e08829422e" alt="项目界面与可视化截图 07" width="554" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/2452d208-5486-4371-8d32-ca281933adc5" alt="项目界面与可视化截图 08" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/fbf86374-020a-4a61-bad6-ac9889ce021a" alt="项目界面与可视化截图 09" width="100%" />
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/f700b9fa-9654-4270-aa94-2c588b894a1e" alt="项目界面与可视化截图 10" width="100%" />
</p>

</details>

## 快速部署

推荐使用 **Docker + Docker Compose v2** 部署。仓库已包含模型文件与数据库初始化脚本，可直接用于启动 Web 应用。下面是部署流程。

### 1. 准备.env

参考 [.env.example](myflask2/.env.example)，在 `myflask2/` 目录下创建 `.env` 文件，并替换以下占位值：

```dotenv
MYSQL_ROOT_PASSWORD=your_mysql_root_password
MYSQL_PASSWORD=your_mysql_password
DEEPSEEK_API_KEY=your_deepseek_api_key
```

| 变量 | 用途 |
| --- | --- |
| `MYSQL_ROOT_PASSWORD` | MySQL 容器的 root 密码 |
| `MYSQL_PASSWORD` | 应用数据库用户 `house` 的密码 |
| `DEEPSEEK_API_KEY` | DeepSeek API 密钥，用于生成 AI 分析 |

`.env` 已被 Git 忽略。DeepSeek 调用的模型名称当前配置为 `deepseek-v4-flash`，详见 [service.py](myflask2/flaskProject/service.py)。

### 2. 拉起服务和程序

<details open>
<summary><strong>Docker 部署（推荐）</strong></summary>
<br>
在**仓库根目录**（包含 `myflask2/` 的目录）执行：

```bash
docker compose --env-file myflask2/.env -f myflask2/docker-compose.yml up -d --build
```

启动完成后，浏览器访问 **[http://localhost](http://localhost)**。

如果已安装 Make，也可以使用以下快捷命令：

| 操作 | 命令 |
| --- | --- |
| 构建并启动 | `make docker-up` |
| 查看容器日志 | `make docker-logs` |
| 停止服务 | `make docker-down` |

MySQL 容器首次初始化空数据卷时，会创建 `house` 数据库与用户，并导入 `init.sql` 中的小区坐标数据。

</details>

<details>
<summary><strong>您也可以尝试本地部署，但请确保本地存在Python + MySQL（点击展开）</strong></summary>

<br>

**① 修改数据库连接地址**

将 [mysql_query.py](myflask2/flaskProject/mysql_query.py) 中的 `host='mysql'` 改为 `host='127.0.0.1'`。

**② 创建数据库与应用用户**

在本地 MySQL 中执行，密码需与 `.env` 中的 `MYSQL_PASSWORD` 一致：

```sql
CREATE DATABASE IF NOT EXISTS house;
CREATE USER IF NOT EXISTS 'house'@'127.0.0.1'
  IDENTIFIED BY 'your_mysql_password';
GRANT ALL ON house.* TO 'house'@'127.0.0.1';
```

**③ 安装依赖、导入数据并启动**

在仓库根目录打开 PowerShell，执行：

```powershell
make install
make db-init
cd myflask2/flaskProject
../../.venv/Scripts/python.exe app.py
```

模型使用相对路径 `./static/models/gbdt.model` 加载，因此本地启动需位于 `myflask2/flaskProject/` 目录。

浏览器访问 **[http://localhost:9999](http://localhost:9999)**。

</details>

## 系统架构

### 组件关系

```mermaid
%%{init: {"flowchart": {"curve": "linear", "nodeSpacing": 48, "rankSpacing": 52, "subGraphTitleMargin": {"top": 8, "bottom": 16}}}}%%
flowchart TB
    Browser["浏览器"]

    subgraph Docker["Docker Compose"]
        Nginx["Nginx :80"]

        subgraph Flask["Flask :9999（Web 应用）"]
            Core["项目核心"]
            MySQLAccess["MySQL 接入模块"]
            GBDT["GBDT 模型"]
            DeepSeekAccess["DeepSeek 接入模块"]
        end

        MySQL["MySQL :3306"]
    end

    DeepSeek["DeepSeek API"]

    Browser -->|"HTTP 请求"| Nginx
    Nginx -->|"HTTP 请求<br/>（反向代理）"| Core
    Core -->|"楼盘名称"| MySQLAccess
    Core -->|"40 维度特征向量<br/>（包含转换的经纬度）"| GBDT
    Core -->|"楼盘名称与<br/>预测价格"| DeepSeekAccess
    MySQLAccess -->|"楼盘名称"| MySQL
    DeepSeekAccess -->|"楼盘名称与<br/>预测价格"| DeepSeek

    Nginx -->|"HTTP 响应"| Browser
    Core -->|"HTTP 响应"| Nginx
    MySQLAccess -->|"楼盘经纬度"| Core
    GBDT -->|"预测价格<br/>（万元）"| Core
    DeepSeekAccess -->|"综合分析"| Core
    MySQL -->|"楼盘经纬度"| MySQLAccess
    DeepSeek -->|"综合分析"| DeepSeekAccess

    style Flask fill:none,stroke:currentColor,stroke-width:2px
    linkStyle default stroke:currentColor
```

### 网络关系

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

Nginx 对宿主机发布 **80 端口**，并直接提供静态资源；Flask 与 MySQL 通过容器网络通信。Windows 使用 Docker Desktop 时，可通过 `localhost` 访问已发布的端口。

### 技术栈与职责

| 层次 | 技术 | 职责 |
| --- | --- | --- |
| 页面交互 | HTML、CSS、JavaScript、Bootstrap、Layui、jQuery | 表单输入、页面导航、预测与分析结果展示 |
| Web 服务 | Python 3.12、Flask | 请求处理、特征构建与会话管理 |
| 预测模型 | scikit-learn、GBDT、Joblib | 模型训练、保存与推理 |
| AI 分析 | DeepSeek API | 根据楼盘名称、预测价格与规划相关提示词生成分析 |
| 数据存储 | MySQL 8.0、PyMySQL | 存储并查询楼盘名称与经纬度的映射 |
| 数据分析 | Selenium、Pandas、NumPy、Matplotlib、Seaborn | 采集、清洗、特征工程与可视化 |
| 部署 | Docker（WSL）、Docker Compose、Nginx | 容器编排、反向代理与静态资源服务 |

## 数据与建模

| 阶段 | 入口 | 主要工作 |
| --- | --- | --- |
| **01 · 数据采集** | [craw.ipynb](myflask2/Practical%20Training/craw.ipynb) | 使用 Selenium 与 Chrome 采集某市二手房成交记录，覆盖 33 个原始字段。 |
| **02 · 清洗与特征工程** | [handle_data.ipynb](myflask2/Practical%20Training/handle_data.ipynb) | 处理空值、单位、类别与异常值，生成 2,987 行、41 列的数据文件。 |
| **03 · 模型训练与评估** | [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb) | 对比三种回归模型，执行交叉验证、网格搜索与可视化，保存 GBDT 模型。 |
| **04 · 小区坐标入库** | [one.ipynb](myflask2/Practical%20Training/one.ipynb) | 从 `moulian_data.csv` 提取 555 个唯一楼盘及坐标，通过 SQLAlchemy 写入 `name2location` 表。 |

采集脚本通过 Chrome 远程调试连接浏览器，遍历第 10～101 页，并将记录写入 `moulian.csv`。清洗 Notebook 实际读取的是仓库中的 `moulian_data.csv`，该文件包含 **3,000 行、33 列**。

复现采集时，在本地 `myflask2/.env` 中配置 `HOUSING_SOURCE_BASE_URL` 为某链目标城市站点的根地址。此项仅用于采集 Notebook，启动 Web 应用无需配置。

<details>
<summary><strong>查看采集字段与清洗流程</strong></summary>

**原始数据字段**

| 类别 | 字段 |
| --- | --- |
| 位置 | 区域、子区域、楼盘名称、经度、纬度 |
| 交易 | 成交时间、成交价、成交单价、挂牌价格、成交周期 |
| 热度 | 调价、带看、关注、浏览 |
| 房屋属性 | 房屋户型、所在楼层、建筑面积、户型结构、套内面积、建筑类型、房屋朝向、建成年代、装修情况、建筑结构 |
| 其他 | 供暖方式、梯户比例、配备电梯、某链编号、交易权属、挂牌时间、房屋用途、房屋年限、房权所属 |

**清洗与特征工程**

| 步骤 | 处理方式 |
| :---: | --- |
| 1 | 删除供暖方式、某链编号、套内面积等全空列。 |
| 2 | 将「暂无数据」「未知」等伪空值转换为缺失值。 |
| 3 | 统一价格与面积单位，例如将成交单价由元/㎡换算为万元/㎡。 |
| 4 | 将面积、建成年代等转换为数值，将时间字段转换为日期类型。 |
| 5 | 从「所在楼层」中拆分楼层类别与总层数。 |
| 6 | 结合相关性分析筛选特征，移除冗余字段与成交单价等字段。 |
| 7 | 优先使用相同经纬度房源的众数填充空值，无匹配时使用全局众数。 |
| 8 | 使用 IQR（`whis=3`）检查异常值并进行处理。 |
| 9 | 拆分室、厅、厨、卫数量，对朝向等类别特征进行独热编码。 |

输出文件为 `cleaned_data.csv`：**40 个输入特征 + 1 个成交价目标列**。

40 个输入特征由 9 个数值特征，以及朝向（8）、楼层类别（3）、户型结构（3）、建筑类型（4）、装修情况（4）、电梯（2）、房屋用途（5）、房权所属（2）等编码特征组成。

</details>

## 模型表现

项目最终使用 **GBDT（梯度提升决策树）**。以下数值为项目已记录的历史实验结果，训练与评估流程见 [buildModel.ipynb](myflask2/Practical%20Training/buildModel.ipynb)。

| 指标 | 训练集 | 测试集 |
| --- | ---: | ---: |
| R² | 0.971 | **0.829** |
| MAE（万元） | 6.16 | **12.78** |
| MSE（万元²） | 64.48 | **421.09** |

GBDT 网格搜索覆盖 **180 组参数**，采用 3 折交叉验证，共进行 **540 次交叉验证拟合**。记录的最佳交叉验证 R² 为 **0.819**，对应参数如下：

```python
learning_rate = 0.1
max_depth = 3
n_estimators = 1000
```

<details>
<summary><strong>查看初始模型对比、特征重要性与可视化内容</strong></summary>

**初始模型对比**

下表为固定留出测试集的评估结果（`test_size=0.2`、`random_state=42`）。Notebook 另包含 5 折交叉验证流程。初始对比与最终调参使用的数据划分不同，应结合各自的实验条件理解指标。

| 模型 | R² | MAE（万元） | MSE（万元²） |
| --- | ---: | ---: | ---: |
| 多元线性回归 | 0.598 | 19.95 | 960.05 |
| 随机森林 | 0.814 | 13.42 | 444.06 |
| GBDT | 0.789 | 14.70 | 504.11 |

**特征重要性前五名**

| 排名 | 特征 | 重要性 |
| :---: | --- | ---: |
| 1 | 建筑面积 | 38.4% |
| 2 | 纬度 | 34.5% |
| 3 | 经度 | 13.4% |
| 4 | 楼层层数 | 4.6% |
| 5 | 室（房间数） | 3.0% |

**可视化内容**

| 图表 | 观察内容 |
| --- | --- |
| 相关性热力图 | 特征之间的相关关系，辅助特征筛选 |
| 三模型性能对比图 | R²、MAE、MSE 的差异 |
| 训练集与测试集对比图 | 拟合情况与泛化差异 |
| 超参数调优前后对比图 | 随机森林与 GBDT 的指标变化 |
| 预测值与真实值对比图 | 测试样本的拟合偏差 |
| 残差分布图 | 预测误差的分布情况 |

</details>

## 项目结构

<pre>
<a href="./">house-price-prediction-web/</a>
├── <a href="README.md">README.md</a>
├── <a href="README_EN.md">README_EN.md</a>                      # 英文说明
├── <a href="Makefile">Makefile</a>                            # 安装、启动与容器管理命令
├── <a href="requirements.txt">requirements.txt</a>                    # 根目录 Python 依赖清单
└── <a href="myflask2/">myflask2/</a>
    ├── .env                            # 本地创建，不纳入版本控制
    ├── <a href="myflask2/.env.example">.env.example</a>                    # 环境变量配置示例
    ├── <a href="myflask2/docker-compose.yml">docker-compose.yml</a>              # MySQL + Flask + Nginx
    ├── <a href="myflask2/flask.Dockerfile">flask.Dockerfile</a>                # Flask 镜像
    ├── <a href="myflask2/nginx.Dockerfile">nginx.Dockerfile</a>                # Nginx 镜像
    ├── <a href="myflask2/nginx.conf">nginx.conf</a>                      # 反向代理与静态资源配置
    ├── <a href="myflask2/init.sql">init.sql</a>                        # 数据库初始化与小区坐标数据
    ├── <a href="myflask2/Practical%20Training/">Practical Training/</a>
    │   ├── <a href="myflask2/Practical%20Training/craw.ipynb">craw.ipynb</a>                  # 数据采集
    │   ├── <a href="myflask2/Practical%20Training/handle_data.ipynb">handle_data.ipynb</a>           # 数据清洗与特征工程
    │   ├── <a href="myflask2/Practical%20Training/buildModel.ipynb">buildModel.ipynb</a>            # 模型训练、调参与评估
    │   ├── <a href="myflask2/Practical%20Training/one.ipynb">one.ipynb</a>                   # 小区坐标入库与特征核对
    │   ├── <a href="myflask2/Practical%20Training/moulian.csv">moulian.csv</a>                 # 采集脚本输出
    │   ├── <a href="myflask2/Practical%20Training/moulian_data.csv">moulian_data.csv</a>            # 清洗流程使用的原始数据
    │   └── <a href="myflask2/Practical%20Training/cleaned_data.csv">cleaned_data.csv</a>            # 清洗后的数据
    └── <a href="myflask2/flaskProject/">flaskProject/</a>
        ├── <a href="myflask2/flaskProject/app.py">app.py</a>                      # 路由、表单处理与会话
        ├── <a href="myflask2/flaskProject/service.py">service.py</a>                  # 模型推理与 DeepSeek 调用
        ├── <a href="myflask2/flaskProject/mysql_query.py">mysql_query.py</a>              # 数据库查询
        ├── <a href="myflask2/flaskProject/requirements.txt">requirements.txt</a>            # 应用与容器安装依赖
        ├── <a href="myflask2/flaskProject/static/">static/</a>
        │   └── <a href="myflask2/flaskProject/static/models/gbdt.model">models/gbdt.model</a>       # Web 应用加载的模型
        └── <a href="myflask2/flaskProject/templates/">templates/</a>
            ├── <a href="myflask2/flaskProject/templates/index.html">index.html</a>              # 主页面与导航
            ├── <a href="myflask2/flaskProject/templates/welcome.html">welcome.html</a>            # 欢迎页
            ├── <a href="myflask2/flaskProject/templates/predict.html">predict.html</a>            # 房价预测表单
            └── <a href="myflask2/flaskProject/templates/aigc.html">aigc.html</a>               # AI 分析结果
</pre>

---

数据来源为**某链（某市站点）的二手房成交记录**，用于学习、项目展示与代码分享。采集或二次使用数据时，请遵守来源网站的服务协议及适用法律法规。

<p align="right"><a href="#readme-top">返回顶部 ↑</a></p>
