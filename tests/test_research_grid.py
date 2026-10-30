"""Research's Grid as Module:Research/data.json publishes it, checked on build 1.22."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.research import grid


@pytest.fixture(scope="module")
def squares(cut: Callable[..., Version]) -> dict[int, dict[str, Any]]:
    found = grid(Source.for_version(cut()))
    assert (found["width"], found["rows"]) == (20, 12)
    return {one["square"]: one for one in found["squares"]}


def test_every_named_square_is_published(squares: dict[int, dict[str, Any]]) -> None:
    # The live table had 53 of the 60 and no column F: Revival of the Undead
    # Battalion (105) and Better Button (125) sit there.
    assert len(squares) == 60
    assert squares[105]["name"] == "Revival of the Undead Battalion"
    assert squares[125]["name"] == "Better Button"


def test_marks_keep_the_curves_they_are_filled_with(squares: dict[int, dict[str, Any]]) -> None:
    # Module:Research fills `{` with the curve, `}` one plus it in hundredths,
    # `|` the level and `$` the square's own number per level.
    smart = squares[31]
    assert "up to +$." in smart["text"] and "+{% Research EXP Gain" in smart["text"]
    assert (smart["curve"], smart["dollar"]) == (curve("add", per=5), curve("add", per=25))
    assert "gives }x Gaming Bit Multi" in squares[87]["text"]
    assert squares[87]["curve"] == curve("add", per=200)
    assert squares[50]["text"].startswith("Get +| extra Research PTS")
    assert all("curve" in one for one in squares.values())
    assert [number for number, one in squares.items() if "$" in one["text"]] ==         [number for number, one in squares.items() if "dollar" in one]


def test_a_total_from_a_save_is_cut(squares: dict[int, dict[str, Any]]) -> None:
    assert "Total" not in squares[112]["text"]
    assert "Total" not in squares[150]["text"]


def test_what_the_notes_said_is_drawn_from_the_code(squares: dict[int, dict[str, Any]]) -> None:
    assert squares[130]["explain"] == [
        "Talents raised: Double Aint Enough, Blue Ribbon Certification, Extended Database, "
        "Cog Lover, Kruk be Bubblin'."
    ]
    assert squares[173]["text"].startswith("You are now permanently linked to Arctis")
    assert squares[173]["explain"] == [
        "With King Doot owned: Arctis nods in approval... all Research Grid bonuses are 1.05x higher"
    ]
