PYTHON ?= python3
PIP ?= $(PYTHON) -m pip
UVICORN ?= $(PYTHON) -m uvicorn
PYTEST ?= $(PYTHON) -m pytest

.PHONY: install install-dev run test demo lint clean

install:
	$(PIP) install -r requirements.txt

install-dev:
	$(PIP) install -r requirements-dev.txt

run:
	$(UVICORN) app.main:app --host 0.0.0.0 --port 8000 --reload

test:
	$(PYTEST)

demo:
	$(PYTHON) -m app.pipeline.demo

lint:
	$(PYTHON) -m compileall app tests

clean:
	rm -rf .pytest_cache htmlcov .coverage reports/generated/*.md
