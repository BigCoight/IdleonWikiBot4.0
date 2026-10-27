"""The obol altar's slots and the obol tiers, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_2.obols import obols


def test_the_obols_page_is_listed_once() -> None:
    assert data_pages.declared().count(obols.Obols) == 1


def test_the_altar_and_the_tiers(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    slots, tiers = obols.obol_slots(source), obols.obol_tiers(source)
    # The screen's rows: five, four, three, four and five slots, each ordered left to right.
    assert [len(row) for row in slots["personal"]] == [5, 4, 3, 4, 5]
    assert slots["personal"][0][0] == {"shape": "Square", "level": 32}
    bronze = tiers[0]
    # Combining two costs both obols' costs: twice one obol's.
    assert (bronze["name"], bronze["success"], bronze["fragmentCost"], bronze["coinCost"]) == ("Bronze", 0.25, 2, 1414)
    assert tiers[2]["exceptions"] == ["Grumpy Obol of the Grandfrogger", "Vigilant Obol of Ice Guard"]
    assert tiers[-1]["name"] == "Hyper" and not tiers[-1]["combines"]
    # Each tab's rows are published with the tab, which an article keeps one of.
    declared = json.loads(obols.Obols(source, source.version.version).page().text)["_tables"]
    assert [one["tab"] for one in declared["slots"]["rows"]].count("personal") == 5
    assert declared["reroll"]["values"]["footer"].startswith("Tier: Bronze 0, Silver 1")
