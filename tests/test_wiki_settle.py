"""Tests for settling the differences the page comparison refuses to classify.

`wiki.compare` names four mechanical reasons a reference line differs and
leaves the rest alone, because the two files cannot say whether the game moved
or we render it differently. The archive can, and these pin what it is allowed
to conclude -- particularly the case where it must conclude nothing.
"""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.wiki import export, settle
from idleonwikibot.core.wiki.compare import Difference, Kind

REPO = "EnemyRepo"


@pytest.fixture
def writer(monkeypatch: pytest.MonkeyPatch) -> None:
    """Stand in for the page writer, so a build is a literal list of pages."""
    monkeypatch.setitem(export.WRITERS, REPO, lambda source: source)


def _difference(page: str, line: str, reference: str) -> Difference:
    return Difference(page=page, kind=Kind.VALUE, reference=reference, ours=line)


def _settle(builds: dict[str, Any], *differences: Difference) -> settle.Settled:
    def read(label: str) -> Any:
        return builds[label]

    found = settle.settle({REPO: list(differences)}, list(builds), read=read)
    return found[REPO]


def test_a_value_that_moved_between_two_of_our_builds_is_the_games(
    writer: None,
) -> None:
    # This is the only verdict that is proof. Everything else is the absence of
    # it, and the two must not be reported as the same answer.
    result = _settle(
        {
            "1.00": [("Green Mushroom", "|health=15\n")],
            "1.20d": [("Green Mushroom", "|health=32\n")],
        },
        _difference("Green Mushroom", "|health=32", "|health=15"),
    )
    assert [one.verdict for one in result.verdicts] == [settle.MOVED]
    assert result.verdicts[0].ours == ("15", "32")


def test_a_value_the_game_never_moved_is_not_called_ours(writer: None) -> None:
    # The reference predates our oldest capture, so a value the game changed
    # before we were watching looks exactly like one we render differently.
    # Calling that "ours" would be inventing evidence the archive does not hold.
    result = _settle(
        {
            "1.00": [("Amarok", "|defence=100\n")],
            "1.20d": [("Amarok", "|defence=100\n")],
        },
        _difference("Amarok", "|defence=100", "|defence=40"),
    )
    assert [one.verdict for one in result.verdicts] == [settle.UNMOVED]
    assert result.verdicts[0].ours == ("100",)


def test_a_parameter_no_build_of_ours_writes_is_counted_not_dropped(
    writer: None,
) -> None:
    # A difference nobody can reach is not a difference anybody has settled, and
    # silently dropping it would make the settled proportion look better.
    result = _settle(
        {"1.00": [("Amarok", "|health=20\n")]},
        _difference("Amarok", "", "|birthweight=8"),
    )
    assert [one.verdict for one in result.verdicts] == [settle.UNREACHED]


def test_the_four_classified_kinds_are_left_alone(writer: None) -> None:
    # They already know which side is right. Re-deciding them here would give
    # two answers for one line.
    result = _settle(
        {"1.00": [("Amarok", "|quest=Go\n")]},
        Difference("Amarok", Kind.PUNCTUATION, "|quest=Go,", "|quest=Go"),
        Difference("Amarok", Kind.PROSE, "|notes=a", "|notes=b"),
    )
    assert result.verdicts == []


def test_a_build_that_holds_nothing_for_the_repository_is_skipped(
    writer: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A build with no sections for a repository has nothing to say. Counting it
    # as a value that vanished would read as the game removing the page.
    def missing(source: Any) -> Any:
        if source is None:
            raise FileNotFoundError("no sections")
        return source

    monkeypatch.setitem(export.WRITERS, REPO, missing)
    result = _settle(
        {
            "1.00": None,
            "1.20d": [("Amarok", "|health=30\n")],
        },
        _difference("Amarok", "|health=30", "|health=20"),
    )
    assert result.builds == ["1.20d"]
    assert [one.verdict for one in result.verdicts] == [settle.UNMOVED]


def test_a_value_that_moved_and_moved_back_still_counts_as_moved(
    writer: None,
) -> None:
    # The run collapses repeats, so a value that went 15 -> 32 -> 15 is three
    # entries and not one. Collapsing it to the set would call this unmoved.
    result = _settle(
        {
            "1.00": [("Green Mushroom", "|health=15\n")],
            "1.10": [("Green Mushroom", "|health=32\n")],
            "1.20d": [("Green Mushroom", "|health=15\n")],
        },
        _difference("Green Mushroom", "|health=15", "|health=40"),
    )
    assert result.verdicts[0].verdict == settle.MOVED
    assert result.verdicts[0].ours == ("15", "32", "15")
