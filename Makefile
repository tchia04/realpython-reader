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
