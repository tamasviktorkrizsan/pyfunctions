.ONESHELL:

.DEFAULT_GOAL := install

PYTHON := ./VENV/Scripts/python
PIP := ./VENV/Scripts/pip

.PHONY: install
install: requirements.txt
	python -m venv .venv
	chmod +x .venv/Scripts/activate
	. .venv/Scripts/activate
	$(PIP) install --upgrade pip
	$(PIP) install --upgrade --requirement requirements.txt
	
.PHONY: test
test:
	pytest

.PHONY: lint
lint:
	pylint pyfunctions

.PHONY: fix
fix:
	black --verbose --line-length 80 --target-version py313 src

