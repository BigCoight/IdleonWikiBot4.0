"""Equinox, Island Expeditions, The Gallery, Cooking's kitchens and Sailing's slots, frames and chests, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import cooking, equinox, gallery, islands, sailing
from idleonwikibot.repos.version import Version


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), "1.22").text)
    return result


def test_the_new_pages_are_listed_once() -> None:
    for builder in (islands.islands_data, gallery.gallery_data):
        assert data_pages.BUILDERS.count(builder) == 1


def test_the_equinox_bar(extracted: Callable[[str], Version]) -> None:
    bar = _page(equinox.equinox_data, extracted("1.22"))["bar"]
    assert [one["upgrades"] for one in bar] == list(range(1, 11))
    assert round(bar[0]["fill"], 6) == 163.2


def test_islands_and_shimmer(extracted: Callable[[str], Version]) -> None:
    page = _page(islands.islands_data, extracted("1.22"))
    assert page["islands"][0] == {"name": "Trash Island", "costs": [10, 25, 55, 110, 210, 510]}
    # The game's ceiling gives 760,501 for the most shimmers, where the wiki has 800,000.
    assert (page["shimmer"][0]["threshold"], page["shimmer"][0]["scoreForMost"]) == (50000, 760501)


def test_gallery(extracted: Callable[[str], Version]) -> None:
    page = _page(gallery.gallery_data, extracted("1.22"))
    assert [one["multiplier"] for one in page["grades"]] == [0.3, 1, 1.5, 2, 2.5]
    assert [one["multiplier"] for one in page["nametags"]] == [1, 1.6, 2, 2.3, 2.5]


def test_kitchens(extracted: Callable[[str], Version]) -> None:
    kitchens = _page(cooking.cooking_data, extracted("1.22"))["kitchens"]
    assert kitchens[0] == {"kitchen": 0, "coinCost": None, "speed": 0, "fire": 1, "luck": 2}
    assert kitchens[1]["coinCost"] == 8200000
    assert len(kitchens) == 10


def test_sailing_slots_frames_and_chests(extracted: Callable[[str], Version]) -> None:
    page = _page(sailing.sailing_ships_data, extracted("1.22"))
    assert page["slots"][0] == {"slot": 2, "captain": 69, "ship": 117}
    assert [one["from"] for one in page["frames"]] == [0, 25, 50, 100, 200, 300, 400]
    assert page["frames"][-1]["gridSquare"] is True
    assert [one["tier"] for one in page["chests"]] == list(range(6))
