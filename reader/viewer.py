"""Functions for displaying the Real Python feed"""

# Support Python 2
from __future__ import print_function

# Standard library imports
import os
import re
import sys
from typing import List  # noqa

# ANSI escape codes
_RESET = u"\033[0m"
_BOLD = u"\033[1m"
_CYAN = u"\033[36m"
_GREEN = u"\033[32m"

_CODE_INDENT = u"    "


def use_color():  # type: () -> bool
    """Check if color should be used when writing to stdout"""
    # See https://no-color.org/
    if os.environ.get("NO_COLOR") or os.environ.get("TERM") == "dumb":
        return False
    return sys.stdout.isatty()


def _style(text, *codes):  # type: (str, *str) -> str
    """Wrap text in ANSI escape codes"""
    return u"{}{}{}".format(u"".join(codes), text, _RESET)


def _color_article(article):  # type: (str) -> str
    """Add color to headings and code blocks in an article"""
    lines = []
    in_heading = in_code = False

    for line in article.split(u"\n"):
        is_blank = not line.strip()

        # html2text starts code blocks with an indented, but otherwise empty,
        # line. This separates them from nested lists, which are also indented
        in_code = line.startswith(_CODE_INDENT) and (in_code or is_blank)

        # Long headings are wrapped, and continue until the next empty line
        in_heading = not is_blank and (
            in_heading or re.match(r"#{1,6} ", line) is not None
        )

        if is_blank:
            lines.append(line)
        elif in_code:
            lines.append(_style(line, _GREEN))
        elif in_heading:
            lines.append(_style(line, _BOLD, _CYAN))
        else:
            lines.append(line)

    return u"\n".join(lines)


def show(article, color=False):  # type: (str, bool) -> None
    """Show one article"""
    print(_color_article(article) if color else article)


def show_list(site, titles, color=False):
    # type: (str, List[str], bool) -> None
    """Show list of articles"""
    header = u"The latest tutorials from {}".format(site)
    print(_style(header, _BOLD) if color else header)
    for article_id, title in enumerate(titles):
        number = u"{:>3}".format(article_id)
        print(u"{} {}".format(_style(number, _CYAN) if color else number, title))
