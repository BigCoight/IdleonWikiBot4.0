"""World 4's data pages (batch 6 of W6): each built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import breeding, cooking, laboratory
from idleonwikibot.repos.version import Version

BUILDERS = [
    cooking.cooking_data,
    laboratory.laboratory_data,
    breeding.breeding_data,
]


@pytest.mark.parametrize("builder", BUILDERS, ids=lambda b: b.__name__)
def test_each_page_is_listed_once(builder: Callable[..., Any]) -> None:
    assert data_pages.BUILDERS.count(builder) == 1


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(
        builder(Source.for_version(version), "1.22").text
    )
    return payload


def test_cooking_on_build_122(extracted: Callable[[str], Version]) -> None:
    meals = _page(cooking.cooking_data, extracted("1.22"))["meals"]
    assert len(meals) == 74
    assert (meals[0]["name"], meals[0]["perLevel"]) == ("Turkey of Thank", 2.0)


def test_laboratory_on_build_122(extracted: Callable[[str], Version]) -> None:
    nodes = _page(laboratory.laboratory_data, extracted("1.22"))["nodes"]
    assert len(nodes) == 18
    assert nodes[0]["name"] == "Animal Farm"


def test_breeding_on_build_122(extracted: Callable[[str], Version]) -> None:
    page = _page(breeding.breeding_data, extracted("1.22"))
    assert [len(page[k]) for k in ("genes", "territories", "arena")] == [34, 27, 16]
    # The round each Arena bonus unlocks at is the game's RANDOlist entry.
    assert [one["round"] for one in page["arena"]][:4] == [2, 5, 8, 12]
    # Column 2 of a gene is its ability's cooldown: the Fighter's is 5.
    assert (page["genes"][0]["name"], page["genes"][0]["cooldown"]) == ("Fighter", 5.0)
    # The Nebulon Mantle's fight group is named BRuh in the game.
    assert page["territories"][14]["group"] == "BRuh"


def test_breeding_draws_its_eggs_hearts_shiny_levels_and_arena_waves(extracted: Callable[[str], Version]) -> None:
    page = _page(breeding.breeding_data, extracted("1.22"))
    # 3rdMulti: 1 + .25 * rarity ** 1.4 + (rarity / 3) ** 6; the wiki rounded these (Normal 1x, Godshard 2438x).
    next_pet = [one["nextPet"] for one in page["eggs"]]
    assert next_pet[0] == pytest.approx(1.2513717, rel=1e-6)
    assert round(next_pet[9]) == 1379 and round(next_pet[10]) == 2438
    assert page["eggs"][0]["rankUp"] == pytest.approx(0.09)
    assert [one["heart"] for one in page["hearts"]] == list(range(1, 11))
    assert page["shinyLevels"][0] == {"level": 1, "days": 0}
    assert page["shinyLevels"][-1] == {"level": 20, "days": 2681786}
    assert len(page["arenaWaves"]) == 50
    assert page["arenaWaves"][0]["enemies"] == ["Dig Doug", "Dig Doug", "Dig Doug"]
    # The arena's own health rule: wave 1 is 273 in cycle 0, where the wiki wrote 225.
    assert round(page["arenaWaves"][0]["health"][0]) == 273
