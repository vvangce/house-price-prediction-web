# 默认执行 make help
.DEFAULT_GOAL := help

# 本地虚拟环境
VENV := .venv
PYTHON := $(VENV)/Scripts/python
PIP := $(VENV)/Scripts/pip

# 项目路径()
PROJ_DIR := myflask2/flaskProject
COMPOSE_DIR := myflask2

.PHONY: help install db-init run docker-up docker-down docker-logs

help:
	@chcp 65001 > nul
	@echo "可用命令："
	@echo "  make install      本地创建 venv 并安装 Python 依赖"
	@echo "  make db-init      本地初始化 MySQL 数据库（需先有 MySQL 服务）"
	@echo "  make run          本地用 venv 运行 Flask"
	@echo "  make docker-up    用 Docker Compose 启动容器版项目"
	@echo "  make docker-down  停止容器版项目"
	@echo "  make docker-logs  查看容器日志"

# 本地部署路线：项目 + venv包隔离
# 本地部署请确认服务器存在python和mysql（这不是该项目的原生方式）
install:
	python -m venv $(VENV)
	$(PIP) install -r $(PROJ_DIR)/requirements.txt

db-init:
	mysql -u root -p < $(COMPOSE_DIR)/init.sql

run:
	$(PYTHON) $(PROJ_DIR)/app.py

# 容器部署路线：项目 + Docker运行时隔离
# 容器部署请确认服务器存在docker（代码无需改动）
docker-up:
	docker compose -f $(COMPOSE_DIR)/docker-compose.yml up -d --build

docker-down:
	docker compose -f $(COMPOSE_DIR)/docker-compose.yml down

docker-logs:
	docker compose -f $(COMPOSE_DIR)/docker-compose.yml logs -f