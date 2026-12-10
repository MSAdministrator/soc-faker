.DEFAULT_GOAL := help

.PHONY: help install check lint format typecheck test coverage

help:  ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

install:  ## Install the virtual environment
	uv sync

check:  ## Run every quality gate: lockfile, pre-commit hooks and type checking
	uv lock --locked
	uv run pre-commit run -a
	uv run mypy

lint:  ## Lint with ruff
	uv run ruff check .

format:  ## Format with ruff
	uv run ruff format .

typecheck:  ## Type check with mypy
	uv run mypy

test:  ## Run the test suite
	uv run pytest -q

coverage:  ## Run the suite with coverage reporting
	uv run pytest --cov=socfaker --cov-report=term-missing --cov-report=xml
