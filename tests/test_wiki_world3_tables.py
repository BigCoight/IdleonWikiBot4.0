"""World 3's hand-written tables drawn from the game, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import salt_lick, trapping
from idleonwikibot.repos.version import Version


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), "1.22").text)
    return result


def test_the_trapping_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(trapping.trapping_data) == 1


def test_each_trap_chooses_the_boxes_up_to_its_own(extracted: Callable[[str], Version]) -> None:
    page = _page(trapping.trapping_data, extracted("1.22"))
    assert [box["name"] for box in page["boxes"]] == [
        "Cardboard Traps", "Silkskin Traps", "Wooden Traps", "Natural Traps", "Steel Traps", "Meaty Traps", "Royal Traps"]
    # Royal and the four after it share the seventh box; Royal owns it.
    assert [page["traps"][f"TrapBoxSet{n}"] for n in range(1, 12)] == [1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 7]
    assert page["boxes"][6]["owner"] == "TrapBoxSet7"
    # Steel's shiny multipliers are the game's 80 and 160; the wiki wrote 50 and 100.
    assert [tier["shiny"] for tier in page["boxes"][4]["tiers"]][1:3] == [80, 160]


def test_the_salt_lick_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(salt_lick.salt_lick_data) == 1


def test_the_salt_lick_costs_every_level_by_the_game_rule(extracted: Callable[[str], Version]) -> None:
    upgrades = _page(salt_lick.salt_lick_data, extracted("1.22"))["upgrades"]
    assert len(upgrades) == 11
    # A level costs floor(base * growth ** level); the first upgrade's twenty levels sum to the wiki's 33234.
    assert upgrades[0]["material"] == "Redox Salts"
    assert upgrades[0]["totalCost"] == 33234
    # The material is the game's: two upgrades to each refinery salt, not the wiki's Froge.
    assert [one["material"] for one in upgrades[:2]] == ["Redox Salts", "Redox Salts"]
    assert upgrades[10]["material"] == "Nullo Salt"
