"""Functions for displaying the Real Python feed"""

# Support Python 2
from __future__ import print_function

# Standard library imports
import os
import re
import sys
from typing import List, Optional  # noqa

# ANSI escape codes
_RESET = u"\033[0m"
_BOLD = u"\033[1m"
_CYAN = u"\033[36m"
_GREEN = u"\033[32m"
_BLUE = u"\033[34m"
_YELLOW = u"\033[33m"
_MAGENTA = u"\033[35m"
_RED = u"\033[31m"
_BRIGHT_BLUE = u"\033[94m"
_BRIGHT_MAGENTA = u"\033[95m"

# Prefixes with their own color, checked in order. Others use _MAGENTA
_PREFIX_COLORS = [
    (u"quiz", _RED),
    (u"learning path", _BRIGHT_BLUE),
    (u"the real python podcast", _BRIGHT_MAGENTA),
]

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


def _color_title(title):  # type: (str) -> str
    """Add color to the text before a colon, and to episode numbers

    Quizzes, learning paths and the podcast each get their own color
    """
    prefix, colon, rest = title.partition(u": ")
    if not colon:
        prefix, rest = u"", title

    # The capturing group keeps the episode numbers, at odd indices
    def color_parts(text, *codes):  # type: (str, *str) -> str
        parts = re.split(r"(Episode #?\d+)", text)
        return u"".join(
            _style(part, _YELLOW) if idx % 2
            else _style(part, *codes) if part and codes
            else part
            for idx, part in enumerate(parts)
        )

    lowered = prefix.lower()
    prefix_color = next(
        (c for key, c in _PREFIX_COLORS if lowered.startswith(key)), _MAGENTA
    )
    return color_parts(prefix, prefix_color) + colon + color_parts(rest)


def show(article, color=False):  # type: (str, bool) -> None
    """Show one article"""
    print(_color_article(article) if color else article)


def show_list(site, titles, color=False, dates=None):
    # type: (str, List[str], bool, Optional[List[str]]) -> None
    """Show list of articles, with the date of each article if given"""
    header = u"The latest tutorials from {}".format(site)
    print(_style(header, _BOLD) if color else header)
    for article_id, title in enumerate(titles):
        number = u"{:>3}".format(article_id)
        # Pad missing dates, so that the titles line up
        date = u"{:<10}".format(dates[article_id]) if dates else u""
        if color:
            number, title = _style(number, _CYAN), _color_title(title)
            date = _style(date, _BLUE) if date.strip() else date
        print(u" ".join([number, date, title] if date else [number, title]))
