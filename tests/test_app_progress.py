"""The page's progress bar reads the command's own output, and must keep doing it.

The app shows a real bar by parsing the line `core.cli.progress.Bar` already
prints. Nothing was added to the CLI to feed the browser: the terminal and the
page read the same number, which is decision 153's point that the app provably
runs -- and shows -- what you would have typed.

**The cost of that choice is a coupling, and this file is the whole of paying
it.** The page holds a regular expression against a format the CLI owns. If the
bar's rendering changes and nobody notices, the page silently stops showing
progress: no error, no failing request, just a form that sits there for four
minutes looking hung. `pytest`, `ruff` and `mypy` would all stay green.

So these tests take the pattern **out of the template** rather than restating it,
and feed it **real `Bar` output** rather than a fixture that looks like it. Both
halves matter: a copied pattern drifts, and a hand-written sample proves only
that the pattern matches itself.
"""

from __future__ import annotations

import io
import re
from contextlib import redirect_stdout

import pytest

from idleonwikibot.core.app.server import TEMPLATES_ROOT
from idleonwikibot.core.cli.progress import Bar

#: Where the page declares it. Read out of the template so the test cannot
#: quietly disagree with the thing it is testing.
DECLARED = re.compile(r"const BAR = /(?P<pattern>.+)/;")


def page_pattern() -> re.Pattern[str]:
    """The exact regex the command page uses, lifted from the template.

    JavaScript and Python spell this subset of regex identically -- character
    classes, groups, `\\s`, `\\d`, `\\S` -- so it can be compiled as-is. Anything
    the two disagree about would fail here rather than in a browser, which is
    the point of reading it rather than copying it.
    """
    source = (TEMPLATES_ROOT / "command.html").read_text(encoding="utf-8")
    found = DECLARED.search(source)
    assert found is not None, (
        "The command page no longer declares `const BAR = /.../;`. The page "
        "drives its progress bar from that pattern; if it has moved or been "
        "renamed, this test cannot check the coupling any more."
    )
    return re.compile(found.group("pattern"))


def emitted(unit: str, total: int, done: int, name: str) -> str:
    """One real line, straight out of `Bar`.

    `live=False` is the shape the app receives: the tty path rewrites one line
    with a carriage return, and a subprocess is not a tty.
    """
    bar = Bar(unit, total=total, live=False)
    bar.done = done - 1
    captured = io.StringIO()
    with redirect_stdout(captured):
        bar.step(name)
    lines = captured.getvalue().splitlines()
    assert lines, "Bar.step printed nothing, so there is no line to parse"
    return lines[-1]


class TestThePageCanReadTheBar:
    @pytest.mark.parametrize(
        ("unit", "total", "done", "name"),
        [
            # The three commands that actually have a denominator, at the counts
            # they really reach: 150 repositories, ~15,000 pictures, 219 sheets.
            ("repositories", 150, 61, "ItemDetailRepo"),
            ("pictures", 14914, 7000, ""),
            ("sheets", 219, 219, "mushG"),
            # First and last, which are the two the arithmetic can get wrong.
            ("repositories", 150, 1, "ArcadeBonusRepo"),
            ("repositories", 150, 150, "WeeklyBossRepo"),
        ],
    )
    def test_a_real_line_matches_and_carries_the_right_numbers(
        self, unit: str, total: int, done: int, name: str
    ) -> None:
        found = page_pattern().match(emitted(unit, total, done, name))
        assert found is not None, "the page would show no progress for this line"
        assert int(found.group(1)) == done
        assert int(found.group(2)) == total
        assert found.group(3) == unit

    def test_the_name_of_the_current_thing_survives(self) -> None:
        # The bar says which repository is being exported, and that is the part
        # a person watches when they want to know whether it is stuck.
        found = page_pattern().match(emitted("repositories", 150, 61, "ItemDetailRepo"))
        assert found is not None
        assert found.group(4).strip() == "ItemDetailRepo"


class TestThePageDoesNotEatOrdinaryOutput:
    """A matched line is swallowed, so a false match loses a line of the log."""

    @pytest.mark.parametrize(
        "line",
        [
            "no --version given; using the newest capture: 1.20b",
            "reading the archived bundle for 1.19  (59ac69500c88)",
            "error: no such file: N.js",
            "  bundle sha256     : 59ac69500c88",
            "  sections          : 314",
            "150 repositories -> generated/exported/1.20b  (712 files)",
            "[exit 0, 4.2s]",
            # The unmissable fallback block, which starts with the same
            # punctuation family and must not be mistaken for a bar.
            "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!",
            "! The archive holds no capture called '9.99'",
            # A rule that happens to mention a bracketed range.
            "  save.Spelunk[5] + 1/2 of something",
        ],
    )
    def test_an_ordinary_line_is_not_taken_for_a_bar(self, line: str) -> None:
        assert page_pattern().match(line) is None, (
            f"{line!r} would be swallowed as progress and never reach the log"
        )
