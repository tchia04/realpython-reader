"""Functions for displaying the Real Python feed"""

# Standard library imports
import os
import re
import sys

# ANSI escape codes
_RESET = "\033[0m"
_BOLD = "\033[1m"
_CYAN = "\033[36m"
_GREEN = "\033[32m"
_BLUE = "\033[34m"
_YELLOW = "\033[33m"
_MAGENTA = "\033[35m"
_RED = "\033[31m"
_ORANGE = "\033[38;5;208m"

# Prefixes with their own color, checked in order. Others use _MAGENTA
_PREFIX_COLORS = [
    ("quiz", _RED),
    ("learning path", _ORANGE),
    ("the real python podcast", _GREEN),
]

_CODE_INDENT = "    "


def use_color() -> bool:
    """Check if color should be used when writing to stdout"""
    # See https://no-color.org/
    if os.environ.get("NO_COLOR") or os.environ.get("TERM") == "dumb":
        return False
    return sys.stdout.isatty()


def _style(text: str, *codes: str) -> str:
    """Wrap text in ANSI escape codes"""
    return f"{''.join(codes)}{text}{_RESET}"


def _color_article(article: str) -> str:
    """Add color to headings and code blocks in an article"""
    lines = []
    in_heading = in_code = False

    for line in article.split("\n"):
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

    return "\n".join(lines)


def _color_title(title: str) -> str:
    """Add color to the text before a colon, and to episode numbers

    Quizzes, learning paths and the podcast each get their own color
    """
    prefix, colon, rest = title.partition(": ")
    if not colon:
        prefix, rest = "", title

    # The capturing group keeps the episode numbers, at odd indices
    def color_parts(text: str, *codes: str) -> str:
        parts = re.split(r"(Episode #?\d+)", text)
        return "".join(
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


def show(article: str, color: bool = False) -> None:
    """Show one article"""
    print(_color_article(article) if color else article)


def show_list(
    site: str,
    titles: list[str],
    color: bool = False,
    dates: list[str] | None = None,
) -> None:
    """Show list of articles, with the date of each article if given"""
    header = f"The latest tutorials from {site}"
    print(_style(header, _BOLD) if color else header)
    for article_id, title in enumerate(titles):
        number = f"{article_id:>3}"
        # Pad missing dates, so that the titles line up
        date = f"{dates[article_id]:<10}" if dates else ""
        if color:
            number, title = _style(number, _CYAN), _color_title(title)
            date = _style(date, _BLUE) if date.strip() else date
        print(" ".join([number, date, title] if date else [number, title]))
