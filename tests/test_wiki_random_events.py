"""The random events' unique drops, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.general.random_events.random_events import RandomEvents


def test_the_random_events_page_is_listed_once() -> None:
    assert data_pages.declared().count(RandomEvents) == 1


def test_each_event_carries_its_unique_drops(cut: Callable[..., Version]) -> None:
    page = json.loads(RandomEvents(Source.for_version(build := cut()), build.version).page().text)
    events = expanded(page["_tables"]["events"])
    assert [one["event"] for one in events] == [1, 2, 3, 4, 5]
    # The Meteorite's two drops: 1 in 80 and 1 in 100.
    assert [(one["item"], one["chance"]) for one in events[0]["rewards"]] == [("Meteorhead", 1 / 80), ("Meteorite Ring", 1 / 100)]


def test_the_big_fish_sells_seven_pieces_of_advice(cut: Callable[..., Version]) -> None:
    from idleonwikibot.subjects.world_7.big_fish.big_fish import BigFish

    assert data_pages.declared().count(BigFish) == 1
    page = json.loads(BigFish(Source.for_version(build := cut()), build.version).page().text)
    advice = expanded(page["_tables"]["advice"])
    assert [one["name"] for one in advice][:2] == ["Advice on Life and Death", "Advice on Being Tired"]
    assert advice[4]["text"] == "Use 100% of your brain. @ }x Class EXP Gain"
    # Each one's bonus by level, the repository's curve: max × level ÷ (100 + level).
    assert all((one["fill"], one["curve"]["kind"], one["curve"]["x2"]) == ("curve", "decay", 100) for one in advice)
