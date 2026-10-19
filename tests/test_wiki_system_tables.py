"""Equinox, Island Expeditions, The Gallery, Cooking's kitchens and Sailing's slots, frames and chests, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import cooking
from idleonwikibot.subjects.equinox import Equinox
from idleonwikibot.subjects.gallery import Gallery
from idleonwikibot.subjects.islands import Islands
from idleonwikibot.subjects.sailing import SailingShips


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), "1.22").text)
    return result


def test_the_new_pages_are_listed_once() -> None:
    assert data_pages.declared().count(Gallery) == 1
    assert data_pages.declared().count(Islands) == 1


def _tables(subject: Any, version: Version) -> dict[str, Any]:
    tables: dict[str, Any] = json.loads(subject(Source.for_version(version), "1.22").page().text)["_tables"]
    return tables


def test_the_equinox_bar(extracted: Callable[[str], Version]) -> None:
    bar = _tables(Equinox, extracted("1.22"))["bar"]["rows"]
    assert [one["upgrade_levels"] for one in bar] == list(range(1, 11))
    assert round(bar[0]["fill_required"], 6) == 163.2


def test_islands_and_shimmer(extracted: Callable[[str], Version]) -> None:
    tables = _tables(Islands, extracted("1.22"))
    first = expanded(tables["costs"])[0]
    assert (first["island"], first["costs"]) == ("Trash Island", [10, 25, 55, 110, 210, 510])
    assert tables["costs"]["values"]["c_heads"] == ["Base", "1", "2", "3", "4", "5"]
    # The game's ceiling gives 760,501 for the most shimmers, where the wiki has 800,000.
    shimmer = expanded(tables["shimmer"])[0]
    assert (shimmer["threshold"], shimmer["score_for_most"]) == (50000, 760501)
    values = tables["shimmer"]["values"]
    assert (values["threshold_head"], values["most_head"]) == ("Required For 10 Shimmers", "For Max. 40 Shimmers")


def test_gallery(extracted: Callable[[str], Version]) -> None:
    tables = _tables(Gallery, extracted("1.22"))
    assert [one["multiplier"] for one in expanded(tables["grades"])] == [0.3, 1, 1.5, 2, 2.5]
    assert [one["multiplier"] for one in expanded(tables["nametags"])] == [1, 1.6, 2, 2.3, 2.5]


def test_kitchens(extracted: Callable[[str], Version]) -> None:
    kitchens = cooking.Cooking(Source.for_version(extracted("1.22")), "1.22").kitchen_rows()
    first = kitchens[0]
    assert (first["order"], first["coin_cost"], first["speed_fallback"], first["luck_fallback"]) == (
        1, None, "Spice 1", "Spice 3")
    assert kitchens[1]["coin_cost"] == 8200000
    assert len(kitchens) == 10


def test_sailing_slots_frames_and_chests(extracted: Callable[[str], Version]) -> None:
    tables = _tables(SailingShips, extracted("1.22"))
    captain, ship = expanded(tables["slots"])
    assert (captain["slots"][0], ship["slots"][0], tables["slots"]["values"]["s_heads"][0]) == (
        {"value": 69}, {"value": 117}, "2")
    assert tables["frames"]["values"]["f_heads"] == ["1", "25", "50", "100", "200", "300", "400"]
    assert tables["frames"]["values"]["f_notes"] == [""] * 6 + ["with its grid square"]
    assert [one["tier"] for one in expanded(tables["chests"])] == list(range(6))
