"""Read the latest Real Python tutorials

Usage:
------

    $ realpython [options] [id] [id ...]

List the latest tutorials:

    $ realpython

    The date next to each tutorial is when it was last updated (UTC).

List only the 10 latest tutorials:

    $ realpython -n 10

Read one tutorial:

    $ realpython <id>

    where <id> is the number shown when listing tutorials.

Read the latest tutorial:

    $ realpython 0


Available options are:

    -h, --help         Show this help
    -l, --show-links   Show links in text
    -n, --number N     List only the N latest tutorials (default: all in feed)
    --no-color         Do not use color in the output


Contact:
--------

- https://realpython.com/contact/

More information is available at:

- https://pypi.org/project/realpython-reader/
- https://github.com/realpython/reader


Version:
--------

- realpython-reader v1.3.1
"""
# Support Python 2
from __future__ import print_function

# Standard library imports
import argparse
import sys

# Reader imports
import reader
from reader import feed
from reader import viewer


def _positive_int(text):  # type: (str) -> int
    """Convert command line text to an integer that is at least 1"""
    try:
        number = int(text)
    except ValueError:
        number = 0
    if number < 1:
        msg = "{!r} is not a whole number of 1 or more".format(text)
        raise argparse.ArgumentTypeError(msg)
    return number


def _parse_args():  # type: () -> argparse.Namespace
    """Parse the command line"""
    # The module docstring is used as help, instead of the one from argparse
    parser = argparse.ArgumentParser(
        prog="realpython",
        usage="realpython [options] [id] [id ...]",
        add_help=False,
    )
    parser.add_argument("ids", nargs="*")
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("-l", "--show-links", action="store_true")
    parser.add_argument("-n", "--number", type=_positive_int)
    parser.add_argument("--no-color", action="store_true")

    # Allow options between IDs, where Python supports it (3.7 and above)
    parse = getattr(parser, "parse_intermixed_args", parser.parse_args)
    args = parse()

    # argparse sees negative numbers as IDs, but they are mistyped options
    for article_id in args.ids:
        if article_id.startswith("-"):
            parser.error("unrecognized arguments: {}".format(article_id))
    return args


def main():  # type: () -> None
    """Read the Real Python article feed"""
    args = _parse_args()

    # Show help message
    if args.help:
        viewer.show(__doc__)
        return

    # Use color in terminals, unless the user has turned it off
    color = not args.no_color and viewer.use_color()

    # Get URL from config file
    url = reader.URL

    # An article ID is given, show article
    if args.ids:
        for article_id in args.ids:
            article = feed.get_article(
                article_id, links=args.show_links, url=url
            )
            viewer.show(article, color=color)

    # No ID is given, show list of articles
    else:
        site = feed.get_site(url=url)
        titles = feed.get_titles(url=url)
        dates = feed.get_dates(url=url)
        viewer.show_list(
            site, titles[:args.number], dates=dates[:args.number], color=color
        )

        # Use stderr, so that the note is not part of piped output
        if args.number is not None and args.number > len(titles):
            msg = "Note: Only {} tutorials are available in the feed"
            print(msg.format(len(titles)), file=sys.stderr)


if __name__ == "__main__":
    main()
