.PHONY: install test lint lint-fix typecheck run

install:
	pip install -e ".[dev]"

test:
	python3 -m pytest tests/ -v

lint:
	ruff check ledgerbahn/ tests/
	ruff format --check ledgerbahn/ tests/

lint-fix:
	ruff check --fix ledgerbahn/ tests/
	ruff format ledgerbahn/ tests/

typecheck:
	mypy ledgerbahn/

run:
	python3 -m ledgerbahn
