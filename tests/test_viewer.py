"""Tests for the reader.viewer module"""

# Standard library imports
import sys

# Third party imports
import pytest

# Reader imports
from reader import __main__ as main_module
from reader import feed
from reader import viewer

ESC = "\033["


class FakeStdout:
    """Stand-in for stdout that is either a terminal or a pipe"""

    def __init__(self, is_terminal):
        self.is_terminal = is_terminal

    def isatty(self):
        """Check if stdout is a terminal"""
        return self.is_terminal


@pytest.fixture
def color_env(monkeypatch):
    """Use environment variables that allow color"""
    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "xterm")


@pytest.fixture
def fake_feed(monkeypatch):
    """Avoid downloading the feed from web"""
    monkeypatch.setattr(feed, "get_site", lambda url: "Real Python")
    monkeypatch.setattr(feed, "get_titles", lambda url: ["pathlib"])
    monkeypatch.setattr(feed, "get_dates", lambda url: ["2018-09-19"])


#
# Tests
#
def test_show(capsys):
    """Test that show adds information to stdout"""
    text = "Lorem ipsum dolor sit amet"
    viewer.show(text)
    stdout, stderr = capsys.readouterr()
    assert stderr == ""

    # It's ok if the viewer adds some information
    assert text in stdout


def test_show_list(capsys):
    """Test that show_list shows a list of items with an ID"""
    site = "Real Python"
    things = ["pathlib", "data classes", "python 3.7", "decorators"]
    viewer.show_list(site, things)
    stdout, stderr = capsys.readouterr()
    assert stderr == ""

    # Site name is shown in header
    lines = stdout.split("\n")
    assert site in lines[0]

    # Each thing is listed preceded by a number
    for thing, line in zip(things, lines[1:]):
        line_parts = line.split()
        assert line_parts[0].isnumeric()
        assert thing in line


def test_plain_by_default(capsys):
    """Test that no color codes are added unless asked for"""
    viewer.show("# Title\n\n    \n    code")
    viewer.show_list("Real Python", ["pathlib"])
    assert ESC not in capsys.readouterr()[0]


def test_show_list_dates(capsys):
    """Test that dates are shown, and that titles line up if one is missing"""
    viewer.show_list("Real Python", ["a", "b"], dates=["2018-09-19", ""])
    lines = capsys.readouterr()[0].split("\n")
    assert lines[1] == "  0 2018-09-19 a"
    assert lines[2] == "  1            b"


def test_show_list_dates_color(capsys):
    """Test that dates are colored, but missing dates are not"""
    dates = ["2018-09-19", ""]
    viewer.show_list("Real Python", ["a", "b"], dates=dates, color=True)
    lines = capsys.readouterr()[0].split("\n")
    assert lines[1] == "\033[36m  0\033[0m \033[34m2018-09-19\033[0m a"
    assert lines[2] == "\033[36m  1\033[0m            b"


def test_main_shows_dates(fake_feed, capsys, monkeypatch):
    """Test that the command line program lists dates"""
    monkeypatch.setattr(sys, "argv", ["realpython", "--no-color"])
    main_module.main()
    assert "  0 2018-09-19 pathlib" in capsys.readouterr()[0]


def test_show_list_color(capsys):
    """Test that header and numbers are colored, and simple titles are not"""
    viewer.show_list("Real Python", ["pathlib"], color=True)
    lines = capsys.readouterr()[0].split("\n")
    assert lines[0] == "\033[1mThe latest tutorials from Real Python\033[0m"
    assert lines[1] == "\033[36m  0\033[0m pathlib"


@pytest.mark.parametrize(
    "title, expected",
    [
        ("Logging in Python", "Logging in Python"),
        ("Code Quality: Tools", "\033[35mCode Quality\033[0m: Tools"),
        ("A: B: C", "\033[35mA\033[0m: B: C"),
        ("Meet at 12:30", "Meet at 12:30"),
        (
            "The Podcast \u2013 Episode #12: News",
            "\033[35mThe Podcast \u2013 \033[0m\033[33mEpisode #12\033[0m: News",
        ),
        ("Quiz: Pathlib", "\033[31mQuiz\033[0m: Pathlib"),
        (
            "Learning Path: Python Basics",
            "\033[38;5;208mLearning Path\033[0m: Python Basics",
        ),
        (
            "The Real Python Podcast \u2013 Episode #12: News",
            "\033[32mThe Real Python Podcast \u2013 \033[0m"
            "\033[33mEpisode #12\033[0m: News",
        ),
        ("Episode 12", "\033[33mEpisode 12\033[0m"),
    ],
)
def test_title_color(title, expected, capsys):
    """Test that text before a colon and episode numbers are colored"""
    viewer.show_list("Real Python", [title], color=True)
    line = capsys.readouterr()[0].split("\n")[1]
    assert line == "\033[36m  0\033[0m " + expected


def test_show_color(capsys):
    """Test that only headings and code blocks are colored"""
    article = [
        "## A long heading",
        "that wraps",
        "",
        "Text",
        "",
        "  * Item",
        "",
        "     * Nested item",
        "",
        "    ",
        "    # Comment",
        "    code",
        "    ",
        "",
        "More text",
    ]
    viewer.show("\n".join(article), color=True)
    lines = capsys.readouterr()[0].split("\n")

    expected = list(article)
    for idx in (0, 1):
        expected[idx] = "\033[1m\033[36m" + article[idx] + "\033[0m"
    for idx in (10, 11):
        expected[idx] = "\033[32m" + article[idx] + "\033[0m"
    assert lines[:-1] == expected


@pytest.mark.parametrize("is_terminal", [True, False])
def test_use_color(is_terminal, color_env, monkeypatch):
    """Test that color is used in terminals, but not when output is piped"""
    monkeypatch.setattr(sys, "stdout", FakeStdout(is_terminal))
    assert viewer.use_color() == is_terminal


@pytest.mark.parametrize("name, value", [("NO_COLOR", "1"), ("TERM", "dumb")])
def test_use_color_environment(name, value, color_env, monkeypatch):
    """Test that color can be turned off with environment variables"""
    monkeypatch.setattr(sys, "stdout", FakeStdout(True))
    monkeypatch.setenv(name, value)
    assert not viewer.use_color()


@pytest.mark.parametrize("args, colored", [([], True), (["--no-color"], False)])
def test_no_color_option(args, colored, fake_feed, capsys, monkeypatch):
    """Test that --no-color turns off color"""
    monkeypatch.setattr(viewer, "use_color", lambda: True)
    monkeypatch.setattr(sys, "argv", ["realpython"] + args)
    main_module.main()
    assert (ESC in capsys.readouterr()[0]) == colored


@pytest.fixture
def run_main(monkeypatch, capsys):
    """Run the program on a feed with three articles, and return its output"""
    titles = ["pathlib", "decorators", "sets"]
    dates = ["2018-09-19", "2018-09-17", "2018-09-12"]
    monkeypatch.setattr(feed, "get_site", lambda url: "Real Python")
    monkeypatch.setattr(feed, "get_titles", lambda url: titles)
    monkeypatch.setattr(feed, "get_dates", lambda url: dates)
    monkeypatch.setattr(
        feed,
        "get_article",
        lambda article_id, links, url: "{} {}".format(article_id, links),
    )

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["realpython"] + list(args))
        main_module.main()
        return capsys.readouterr()

    return run


@pytest.mark.parametrize(
    "args, count",
    [
        ([], 3),
        (["-n", "2"], 2),
        (["-n2"], 2),
        (["--number", "1"], 1),
        (["--number=3"], 3),
    ],
)
def test_number_option(args, count, run_main):
    """Test that --number limits the list, and that all are listed without"""
    stdout, stderr = run_main(*args)
    expected = [
        "  0 2018-09-19 pathlib",
        "  1 2018-09-17 decorators",
        "  2 2018-09-12 sets",
    ]
    assert stdout.splitlines()[1:] == expected[:count]
    assert stderr == ""


def test_number_larger_than_feed(run_main):
    """Test that everything is listed, with a note, if too many are asked for"""
    stdout, stderr = run_main("-n", "100")
    assert len(stdout.splitlines()) == 4
    assert "Only 3 tutorials" in stderr


@pytest.mark.parametrize(
    "args",
    [["-n", "0"], ["-n", "-5"], ["-n", "ten"], ["-n"], ["--colour"], ["-1"]],
)
def test_invalid_options(args, run_main, capsys):
    """Test that invalid numbers and unknown options give an error"""
    with pytest.raises(SystemExit) as error:
        run_main(*args)
    assert error.value.code == 2
    stdout, stderr = capsys.readouterr()
    assert stdout == ""
    assert "error:" in stderr


@pytest.mark.parametrize(
    "args, expected",
    [
        (["2"], "2 False\n"),
        (["-n", "1", "2"], "2 False\n"),
        (["2", "-n", "1"], "2 False\n"),
        (["-l", "0", "2"], "0 True\n2 True\n"),
    ],
)
def test_article_ids(args, expected, run_main):
    """Test that articles are shown by ID, also together with --number"""
    assert run_main(*args) == (expected, "")


def test_help(run_main):
    """Test that the module docstring is shown as help"""
    assert run_main("--help")[0] == main_module.__doc__ + "\n"
