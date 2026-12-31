"""Real Python feed reader

Import the `feed` module to work with the Real Python feed:

    >>> from reader import feed
    >>> feed.get_titles()
    ['Logging in Python', 'The Best Python Books', ...]

See https://github.com/realpython/reader/ for more information
"""
from configparser import ConfigParser as _ConfigParser
from importlib import resources as _resources


# Version of realpython-reader package
__version__ = "1.3.1"

# Read URL of feed from config file
_cfg = _ConfigParser()
_cfg.read_string(_resources.files("reader").joinpath("config.cfg").read_text())
URL = _cfg.get("feed", "url")
