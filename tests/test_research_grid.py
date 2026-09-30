"""Research's Grid as Module:Research/data.json publishes it, checked on build 1.22."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.research import grid
from idleonwikibot.repos.version import Version


@pytest.fixture(scope="module")
def squares(extracted: Callable[..., Version]) -> dict[int, dict[str, Any]]:
    found = grid(Source.for_version(extracted("1.22")))
    assert (found["width"], found["rows"]) == (20, 12)
    return {one["square"]: one for one in found["squares"]}  # type: ignore[union-attr]


def test_every_named_square_is_published(squares: dict[int, dict[str, Any]]) -> None:
    # The live table had 53 of the 60 and no column F: Revival of the Undead
    # Battalion (105) and Better Button (125) sit there.
    assert len(squares) == 60
    assert squares[105]["name"] == "Revival of the Undead Battalion"
    assert squares[125]["name"] == "Better Button"


def test_marks_are_filled_per_level(squares: dict[int, dict[str, Any]]) -> None:
    smart = squares[31]["text"]
    assert "up to +{25 per level}." in smart
    assert "+{5 per level}% Research EXP Gain" in smart
    assert "gives {1 + 2 per level}x Gaming Bit Multi" in squares[87]["text"]
    assert squares[50]["text"].startswith("Get +{1 per level} extra Research PTS")


def test_a_total_from_a_save_is_cut(squares: dict[int, dict[str, Any]]) -> None:
    assert "Total" not in squares[112]["text"]
    assert "Total" not in squares[150]["text"]
    assert "$" not in "".join(one["text"] for one in squares.values())


def test_what_the_notes_said_is_drawn_from_the_code(squares: dict[int, dict[str, Any]]) -> None:
    assert squares[130]["explain"] == [
        "Talents raised: Double Aint Enough, Blue Ribbon Certification, Extended Database, "
        "Cog Lover, Kruk be Bubblin'."
    ]
    assert squares[173]["text"].startswith("You are now permanently linked to Arctis")
    assert squares[173]["explain"] == [
        "With King Doot owned: Arctis nods in approval... all Research Grid bonuses are 1.05x higher"
    ]
