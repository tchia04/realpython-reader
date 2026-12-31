# Real Python Feed Reader

The Real Python Feed Reader is a basic [web feed](https://en.wikipedia.org/wiki/Web_feed) reader that can download the latest Real Python tutorials from the [Real Python feed](https://realpython.com/contact/#rss-atom-feed).

For more information see the tutorial [How to Publish an Open-Source Python Package to PyPI](https://realpython.com/pypi-publish-python-package/) on Real Python.

## How to setup this project
* Install a docker engine using either docker desktop, rancher desktop, colima, orbstack or podman
* Install the devcontainer extension in visual studio code
* Open the git repo with devcontainer. use of the following
  * close the visual studio and then reopen it to get the prompt to open in devcontainer
  * press command-shift-p and type "Dev Containers: Rebuild"
* open a termainl inside the visual studio code

If you want to use the git command inside the visual studio code to commit and push make sure to setup ssh-add on your host before opening the visual studio

To test to see if you are using the correct ssh identify file or if you have correct permission run the following command
<pre>
  ssh -T git@github.com
</pre>

[![Bump version and Publish package workflow](https://github.com/tchia04/realpython-reader/actions/workflows/bump-and-publish.yml/badge.svg)](https://github.com/tchia04/realpython-reader/actions/workflows/bump-and-publish.yml)


Check the pypi package at 

https://pypi.org/project/realpython-reader-tchia/

## How to run the tests

The dev container comes with [uv](https://docs.astral.sh/uv/) and pytest installed, and with this package installed in editable mode, so you can run the tests in its terminal right away:

    $ pytest                                  # all the tests
    $ pytest tests/test_feed.py::test_dates   # a single test

If you opened the dev container before uv and pytest were added to it, press command-shift-p and run "Dev Containers: Rebuild Container" first.

You can also run the tests in a separate virtual environment. This works outside the dev container too, but there you need to install uv yourself:

    $ make test

This creates a virtual environment in `.venv` if there isn't one, installs the package and pytest in it, and runs the tests. After that, you can run a single test with:

    $ .venv/bin/python -m pytest tests/test_feed.py::test_dates

If you use the same checkout both inside and outside the dev container, delete `.venv` when you switch, because a virtual environment only works on the system that created it.

You can use uv for other things in the same environment, for example to add a package to it or to run a tool without installing it:

    $ uv pip install --python .venv ipython
    $ uvx ipython

The dev container also has [ruff](https://docs.astral.sh/ruff/) installed, to check the code:

    $ ruff check reader

## How to bump the version
### Patch 
To change to automatically increment the patch version portion of the version string, 

Edit this line and change it to patch

https://github.com/tchia04/realpython-reader/blob/master/.github/workflows/bump-and-publish.yml#L32


### Minor
To change to automatically increment the patch version portion of the version string, 

Edit this line and change it to minor

https://github.com/tchia04/realpython-reader/blob/master/.github/workflows/bump-and-publish.yml#L32

To resume auto increment the patch version, make sure to change it back to patch after the minor version and package is successful 
so the next version incremented in patch and not minor again. 

### Major
To change to automatically increment the patch version portion of the version string, 

Edit this line and change it to major

https://github.com/tchia04/realpython-reader/blob/master/.github/workflows/bump-and-publish.yml#L32

To resume auto increment the patch version, make sure to change it back to patch after the minor version and package is successful 
so the next version incremented in patch and not minor again. 

## Installation

You can install the Real Python Feed Reader from [PyPI](https://pypi.org/project/realpython-reader/):

    pip install realpython-reader

The reader requires Python 3.11 or above.

## How to use

The Real Python Feed Reader is a command line application, named `realpython`. To see a list of the [latest Real Python tutorials](https://realpython.com/) simply call the program:

    $ realpython
    The latest tutorials from Real Python (https://realpython.com/)
      0 2018-09-19 Absolute vs Relative Imports in Python
      1 2018-09-17 Top 10 Must-Watch PyCon Talks
      2 2018-09-12 Logging in Python
      3 2018-09-10 The Best Python Books
      4 2018-09-05 Conditional Statements in Python
      5 2018-09-03 Structuring Python Programs
      6 2018-09-01 We're Celebrating 1 Million Page Views per Month!
      7 2018-08-29 Python Pandas: Tricks & Features You May Not Know
      8 2018-08-27 Python Community Interview With Mariatta Wijaya
      9 2018-08-22 Primer on Python Decorators
     10 2018-08-20 Sets in Python
     11 2018-08-15 The Ultimate Guide to Django Redirects
     12 2018-08-13 Advanced Git Tips for Python Developers
     13 2018-08-08 Python Community Interview With Mike Driscoll
     14 2018-08-06 Dictionaries in Python
     15 2018-08-01 Socket Programming in Python (Guide)
     16 2018-07-30 Python Code Quality: Tools & Best Practices
     17 2018-07-25 Documenting Python Code: A Complete Guide
     18 2018-07-23 Fast, Flexible, Easy and Intuitive: How to Speed Up Your Pandas Projects
     19 2018-07-18 Lists and Tuples in Python

The date next to each tutorial is when Real Python last updated it (in UTC). It is also shown at the top of the tutorial when you read it.

All tutorials in the feed are listed. Use the `-n` (or `--number`) option to list only the latest ones:

    $ realpython -n 3
    The latest tutorials from Real Python (https://realpython.com/)
      0 2018-09-19 Absolute vs Relative Imports in Python
      1 2018-09-17 Top 10 Must-Watch PyCon Talks
      2 2018-09-12 Logging in Python

You can't list more tutorials than the feed contains.

To read one particular tutorial, call the program with the numerical ID of the tutorial as a parameter:

    $ realpython 0
    # Absolute vs Relative Imports in Python

    Last updated: 2018-09-19

    If you've worked on a Python project that has more than one file, chances are
    you've had to use an import statement before.

    Even for Pythonistas with a couple of projects under their belt, imports can
    be confusing! You're probably reading this because you'd like to gain a deeper
    understanding of imports in Python, particularly absolute and relative
    imports.

    [... The full text of the article ...]

The output is colored when it is shown in a terminal. Use the `--no-color` option, or set the `NO_COLOR` environment variable, to turn this off:

    $ realpython --no-color

Output that is piped or redirected to a file is never colored.

You can also call the Real Python Feed Reader in your own Python code, by importing from the `reader` package:

    >>> from reader import feed
    >>> feed.get_titles()
    ['Absolute vs Relative Imports in Python', ...]
    >>> feed.get_dates()
    ['2018-09-19', ...]





