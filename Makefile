# Makefile helper commands

SHELL := /bin/bash
VENV := .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
PYTEST := $(VENV)/bin/pytest
RUFF := $(VENV)/bin/ruff
BLACK := $(VENV)/bin/black
PRECOMMIT := $(VENV)/bin/pre-commit

.PHONY: help venv install lint format fix fmt test test-case ci run-main run-dc pre-commit-install pre-commit-run clean develop

help: ## 显示可用命令
	@grep -E '^[a-zA-Z0-9_-]+:.*?## ' $(MAKEFILE_LIST) | sed 's/:.*## /\t- /' | sort

venv: ## 创建本地虚拟环境 .venv
	@test -d $(VENV) || python3 -m venv $(VENV)
	@$(PY) -V

install: venv ## 安装项目依赖与工具
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt ruff black pre-commit

develop: venv ## 可编辑安装项目及开发依赖
	$(PIP) install --upgrade pip
	$(PIP) install -e .[dev]

lint: venv ## 运行 Ruff 与 Black 检查
	$(RUFF) check .
	$(BLACK) --check .

format: venv ## 使用 Black 与 Ruff 自动修复
	$(BLACK) .
	$(RUFF) check . --fix --unsafe-fixes

fix: format ## 自动修复格式与常见规范问题（别名）

fmt: fix ## 同 fix（缩写别名）

test: venv ## 运行 pytest 测试
	PYTHONPATH=. $(PYTEST) -q

test-case: venv ## 列出所有测试并交互选择单例执行
	PYTHONPATH=. $(PYTEST) $(file)::$(case)

ci: ## 本地模拟 CI（lint + test）
	$(MAKE) lint
	$(MAKE) test

run-main: venv ## 运行 main.py（如适用）
	$(PY) main.py

run-dc: venv ## 运行 dc.py 示例（需要本机 Docker）
	$(PY) dc.py

pre-commit-install: venv ## 安装 pre-commit 钩子
	$(PRECOMMIT) install --hook-type pre-commit --hook-type pre-push

pre-commit-run: venv ## 对全部文件运行 pre-commit
	$(PRECOMMIT) run --all-files

clean: ## 清理缓存与构建产物
	rm -rf .pytest_cache .ruff_cache **/__pycache__ .pytest_nodeids

generate-exe-sim-engine-code: venv ## 生成模拟引擎代码框架
	$(PY) ${CURDIR}/script/ge_sim_engine.py
