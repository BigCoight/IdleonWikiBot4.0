"""The obol altar's slots and the obol tiers, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import obols
from idleonwikibot.repos.version import Version


def test_the_obols_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(obols.obols_data) == 1


def test_the_altar_and_the_tiers(extracted: Callable[[str], Version]) -> None:
    page = json.loads(obols.obols_data(Source.for_version(extracted("1.22")), "1.22").text)
    # The screen's rows: five, four, three, four and five slots, each ordered left to right.
    assert [len(row) for row in page["slots"]["personal"]] == [5, 4, 3, 4, 5]
    assert page["slots"]["personal"][0][0] == {"shape": "Square", "level": 32}
    bronze = page["tiers"][0]
    # Combining two costs both obols' costs: twice one obol's.
    assert (bronze["name"], bronze["success"], bronze["fragmentCost"], bronze["coinCost"]) == ("Bronze", 0.25, 2, 1414)
    assert page["tiers"][2]["exceptions"] == ["Grumpy Obol of the Grandfrogger", "Vigilant Obol of Ice Guard"]
    assert page["tiers"][-1]["name"] == "Hyper" and not page["tiers"][-1]["combines"]
