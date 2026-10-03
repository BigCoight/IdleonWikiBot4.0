"""World 1 and 2's skilling tables drawn from the game, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import skilling
from idleonwikibot.models.enums.use_kind import UseKind
from idleonwikibot.repos.item.item_usage_repo import ItemUsageRepo
from idleonwikibot.repos.version import Version


def _page(version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(skilling.skilling_data(Source.for_version(version), "1.22").text)
    return result


def test_the_skilling_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(skilling.skilling_data) == 1


def test_a_node_needs_ten_times_its_defence_for_every_hit(extracted: Callable[[str], Version]) -> None:
    nodes = _page(extracted("1.22"))["nodes"]
    copper = nodes["Mining"][0]
    # Copper's defence is 25: a first chance at a quarter of it, every hit at ten times,
    # then 2, 3 and 4 items a hit at 10 * 25 * n ** 4.
    assert (copper["id"], copper["product"]) == ("Copper", "Copper Ore")
    assert (copper["firstChance"], copper["everyHit"]) == (7, 250)
    assert (copper["twoItems"], copper["threeItems"], copper["fourItems"]) == (4000, 20250, 64000)
    assert copper["areas"] == ["Tunnels Entrance"]
    # The same rule on Choppin: the Oak's defence is 10.
    oak = nodes["Choppin"][0]
    assert (oak["product"], oak["everyHit"], oak["twoItems"]) == ("Oak Logs", 100, 1600)
    assert len(nodes["Catching"]) == 15


def test_fish_need_their_pools_efficiency(extracted: Callable[[str], Version]) -> None:
    fish = _page(extracted("1.22"))["fish"]
    assert fish[0] == {"pool": "Small Fish", "fish": "Goldfish", "depth": 0, "efficiency": 0, "exp": 4, "attack": 25}
    # The wiki has 5,000 for the Kraken's attack; the game's pool says 4,000.
    kraken = next(one for one in fish if one["fish"] == "Kraken")
    assert (kraken["efficiency"], kraken["attack"]) == (200000, 4000)


def test_anvil_points_cost_their_steps_drops_to_700(extracted: Callable[[str], Version]) -> None:
    steps = _page(extracted("1.22"))["anvilPoints"]
    assert len(steps) == 26
    # Points 1-5: round((b + 1) ** 1.5 + b) for b = 0..4 is 1, 4, 7, 11, 15.
    assert steps[0] == {"from": 1, "to": 5, "item": "Spore Cap", "total": 38}
    assert (steps[-1]["from"], steps[-1]["to"], steps[-1]["item"]) == (601, 700, "Condensed Zap")


def test_anvil_point_drops_are_used_in(extracted: Callable[[str], Version]) -> None:
    uses = ItemUsageRepo.load(extracted("1.22")).require("Grasslands1").uses
    anvil = [one for one in uses if one.kind == UseKind.AnvilPoint]
    assert [(one.key, one.quantity) for one in anvil] == [("1-5", 38)]


def test_the_forge_smelts_each_ore_into_its_bar(extracted: Callable[[str], Version]) -> None:
    forge = _page(extracted("1.22"))["forge"]
    assert forge["ores"][0] == {"ore": "Copper Ore", "bar": "Copper Bar", "ores": 2, "seconds": 15}
    # Starlight Ore has no bar and is not smelted.
    assert "Starlight Ore" not in [one["ore"] for one in forge["ores"]]
    crude = forge["oils"][0]
    assert (crude["oil"], crude["effect"], crude["boost"], crude["consumed"]) == ("Crude Oil", "SpeedForge", 15, 75)
