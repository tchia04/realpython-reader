# 
setup:
	pip install -r requirements.txt

# 
build:
	python3 -m build

#
check:
	twine check dist/*

upload_test_pypi:
	twine upload -r testpypi dist/*

upload_pypi:
	twine upload -r pypi dist/*

# create a uv virtual environment in .venv and install requirements.txt
.PHONY: setup-uv
setup-uv:
	uv venv --allow-existing .venv
	uv pip install --python .venv -r requirements.txt

# install the package and pytest in .venv, then run the tests
.PHONY: test
test:
	uv venv --allow-existing .venv
	uv pip install --python .venv -e . pytest
	.venv/bin/python -m pytest

install-with-uv:
	uv pip install ././dist/realpython_reader_tchia-1.3.1-py3-none-any.whl

run:
	realpython

all: setup-uv build install-with-uv run

