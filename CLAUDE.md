# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Releases: read before pushing

- **Every push to `master`, including a merged PR, triggers `.github/workflows/bump-and-publish.yml`**, which bumps the version, builds, and publishes `realpython-reader-tchia` to PyPI. Work on a branch, and do not push or merge to `master` unless asked.
- Commits whose message contains `Bump version` skip that workflow. Do not use the phrase in ordinary commit messages.
- Do not bump the version by hand as part of a change. The workflow keeps it in step across `.bumpversion.cfg`, `setup.py`, `reader/__init__.py` and `reader/__main__.py`. The bump size is the `part:` setting in the workflow (normally `patch`).
- Publishing a GitHub release also uploads to PyPI (`python-publish.yml`).
- No active workflow runs the tests: the Pylint and Conda/pytest workflows are disabled on GitHub. Run `make test` locally before you push.
- `make upload_pypi` and `make upload_test_pypi` upload for real. Do not run them unless asked.

## Commands

`make test` is all you need to run the tests: it creates `.venv` if needed, installs the package (editable) and pytest in it, and runs the whole suite. `requirements.txt` holds only release tools (bump2version, build, twine), which `make setup-uv` installs in the same `.venv`; it does not install the package, its runtime dependencies or pytest.

```bash
make test                                                   # set up .venv and run all tests
.venv/bin/python -m pytest tests/test_feed.py::test_dates   # one test (after make test)
.venv/bin/python -m reader                                  # list tutorials (uses the network)
.venv/bin/python -m reader 0                                # read the latest tutorial
make build                                                  # build into dist/ (needs .venv activated)
```

The dev container's `.devcontainer/Dockerfile` installs uv, pytest and ruff, and its `postCreateCommand` installs the release tools and the package (editable), all for the container's own Python. In it, plain `pytest` and `realpython` work without `.venv`; `make test` works there too. Outside it, uv must already be installed for `make test`.

`make install-with-uv` has the wheel's version hardcoded in the Makefile, so it goes stale after a version bump. `make all` depends on it.

## Architecture

The `realpython` command is `reader.__main__:main`. It parses `sys.argv` by hand and passes data from `feed` to `viewer`:

- `reader/__init__.py` reads the feed URL from `config.cfg` at import time and exposes it as `reader.URL`.
- `reader/feed.py` fetches and parses the feed, and converts article HTML to text. It never prints. Parsed feeds are cached per URL for the life of the process. Every public function takes a `url`, which `feedparser` also accepts as a local file path.
- `reader/viewer.py` does all the printing and coloring. Color is off by default in `show` and `show_list`; `main` turns it on only for a terminal, and `--no-color`, `NO_COLOR` or `TERM=dumb` turn it off.

A new option needs handling in `main()` and a line in the module docstring of `__main__.py`, because that docstring is the `--help` output. Update the README when usage changes.

## Conventions

- The package requires Python 3.11 or above (`python_requires` in `setup.py`). Use type annotations and f-strings; there is no Python 2 compatibility code.
- Tests must not use the network. Pass the XML fixtures in `tests/` as `url`, or patch the `feed` functions as the `fake_feed` fixture in `tests/test_viewer.py` does.
