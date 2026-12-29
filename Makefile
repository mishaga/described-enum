.PHONY: deps lock lint typecheck test test-ci test-report pre-commit

deps:
	uv sync --frozen --all-extras --dev

lock:
	uv lock --upgrade

lint:
	uv run ruff check --fix
	uv run ruff format

typecheck:
	uv run mypy

test:
	uv run pytest

test-ci:
	uv run pytest -p no:warnings --cov=described_enum

test-report:
	uv run pytest -p no:warnings --cov=described_enum --cov-report=html

pre-commit:
	uv run pre-commit install
