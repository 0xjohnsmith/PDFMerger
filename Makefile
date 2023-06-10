PYTHON ?= python3

.PHONY: test lint

test:
	$(PYTHON) -m pytest -q

lint:
	$(PYTHON) -m compileall src

