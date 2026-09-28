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
