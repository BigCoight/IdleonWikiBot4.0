"""The update-day check on the hidden caps: a fixed one, a moved one and a new one are each told apart."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.cap_changes import (
    ListedCap,
    between,
    cap_changes,
)
from idleonwikibot.core.wiki.update_day import Findings, render
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo


def _cap(name: str, note: str, words: str = "+1% Speed") -> ListedCap:
    return ListedCap(name=name, words=words, note=note)


def test_each_cap_the_game_fixed_moved_reworded_or_added_is_named() -> None:
    before = {"R|a": _cap("A", "Stops at 5."), "R|b": _cap("B", "Stops at 6."), "R|c": _cap("C", "Stops at 7."),
              "R|d": _cap("D", "Stops at 8."), "R|e": _cap("E", "Stops at 9.")}
    after = {"R|c": _cap("C", "Stops at 70."), "R|d": _cap("D", "Stops at 8.", "+1% Speed, up to 8%"),
             "R|e": before["R|e"], "R|f": _cap("F", "Stops at 1.")}
    assert cap_changes(before, after, {"R|b": ["min(60, x)"]}) == [
        "A (R|a): FIXED? no cap on it is left in the code. It was: Stops at 5.",
        "B (R|b): no longer listed, but the code still reads it in min(60, x). It was: Stops at 6.",
        "C (R|c): the note changes: Stops at 7. -> Stops at 70.",
        "D (R|d): the game's text changes, see whether it now names the limit: +1% Speed -> +1% Speed, up to 8%",
        "F (R|f): new: Stops at 1.",
    ]


def test_the_checklist_says_how_many_were_compared_when_none_changed() -> None:
    report = render(Findings("2", "1", caps_checked=91))
    assert "(0)\n91 compared with the build before: each stops where it did" in report


def test_a_build_against_itself_changes_nothing(newest: Callable[[], Version]) -> None:
    version = newest()
    if not Loader.for_version(version).get(BonusCapRepo).as_list:
        pytest.skip("the newest build's facts were read before `bonus_caps` was one: extract --facts-only")
    lines, checked = between(version, version)
    assert lines == []
    assert checked
