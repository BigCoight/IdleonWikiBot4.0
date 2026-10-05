"""The random events' unique drops, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import random_events
from idleonwikibot.repos.version import Version


def test_the_random_events_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(random_events.random_events_data) == 1


def test_each_event_carries_its_unique_drops(extracted: Callable[[str], Version]) -> None:
    page = json.loads(random_events.random_events_data(Source.for_version(extracted("1.22")), "1.22").text)
    events = page["events"]
    assert [one["event"] for one in events] == [1, 2, 3, 4, 5]
    # The Meteorite's two drops: 1 in 80 and 1 in 100.
    assert [(one["item"], one["chance"]) for one in events[0]["rewards"]] == [("Meteorhead", 1 / 80), ("Meteorite Ring", 1 / 100)]


def test_the_big_fish_sells_seven_pieces_of_advice(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki.subjects import big_fish

    assert data_pages.BUILDERS.count(big_fish.big_fish_data) == 1
    page = json.loads(big_fish.big_fish_data(Source.for_version(extracted("1.22")), "1.22").text)
    assert [one["name"] for one in page["advice"]][:2] == ["Advice on Life and Death", "Advice on Being Tired"]
    assert page["advice"][4]["text"] == "Use 100% of your brain. @ }x Class EXP Gain"
    # Each one's bonus by level, the repository's curve: max × level ÷ (100 + level).
    assert all(one["curve"] == {"kind": "decay", "x1": one["max"], "x2": 100} for one in page["advice"])
