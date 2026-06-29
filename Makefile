.PHONY: dev test lint format

dev:
	docker compose up --build

test:
	uv run pytest

lint:
	uv run ruff check .
	cd apps/frontend && npm run lint

format:
	uv run ruff format .
	uv run ruff check --fix .
