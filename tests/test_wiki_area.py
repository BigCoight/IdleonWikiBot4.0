"""``Module:Area/data.json``: every named map, and its node on the world map."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import area
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(area.area_data) == 1


def test_area_on_build_122(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(
        area.area_data(Source.for_version(extracted("1.22")), "1.22").text
    )
    areas = {one["name"]: one for one in page["areas"]}
    assert len(page["areas"]) == len(areas) == 153
    # The world map draws 141 nodes with everything unlocked; fillername is not
    # a name, so 140 are published.
    assert sum("x" in one for one in page["areas"]) == 140
    assert "fillername" not in areas and "Unused" not in areas and "JungleZ" not in areas
    assert areas["Spore Meadows"] == {
        "map": 1, "name": "Spore Meadows", "world": 1, "node": "area", "x": 532, "y": 168,
    }
    assert areas["Blunder Hills"] == {
        "map": 0, "name": "Blunder Hills", "world": 1, "node": "town", "x": 488, "y": 145,
        "constellation": "A-1",
    }
    # Drawn only once unlocked.
    assert areas["Poopy Sewers"]["unlockOnly"] is True
    # Named, but never drawn: no position, still findable by name.
    assert "x" not in areas["Heaty Hole"] and areas["Heaty Hole"]["world"] == 2
    # World 7's second half is on its one page.
    assert sum(one["world"] == 7 and "x" in one for one in page["areas"]) == 24
    assert areas["Dreadnaught Chamber"]["world"] == 7
    assert [one["file"] for one in page["worlds"]][6] == "Shimmerfin Deep Area Map.png"
    # The map keeps the anchor the Worlds page's jump links have always used.
    assert page["worlds"][1]["anchor"] == "Yum Yum Desert World Map"
    assert page["nodes"]["town"] == {"file": "World Map Town Node.png", "width": 29, "height": 24}
