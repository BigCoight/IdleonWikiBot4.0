"""Throwy Darts' wind, rings and streaks, on build 1.22.

The wind's expected speeds are ``ceil(30 · f · 0.6)`` to ``ceil(30 · f)`` with
``f = hits / (hits + 40)``, and its direction runs to ``floor(450 − 80f)``: worked by
hand from the code's constants.
"""

from __future__ import annotations

import json
import math
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.minigames.darts_ring_facts import DartsRingFacts
from idleonwikibot.repos.account.minigames.darts_streak_facts import DartsStreakFacts
from idleonwikibot.repos.account.minigames.darts_wind_facts import DartsWindFacts
from idleonwikibot.subjects.account.minigames.minigames import Minigames


def test_the_wind_strengthens_with_scoring_hits(cut: Callable[..., Version]) -> None:
    wind = DartsWindFacts.load(cut())
    for hits in (6, 30, 60, 300):
        f = hits / (hits + 40)
        row = wind.require(str(hits))
        assert (row.speed_low, row.speed_high) == (math.ceil(18 * f), math.ceil(30 * f))
        assert (row.direction_low, row.direction_high) == (300, math.floor(450 - 80 * f))
    assert wind.require("6").new_wind_chance == 0.6
    # Only every sixth scoring hit changes the wind.
    assert "7" not in wind.by_key


def test_the_outer_rings_stop_scoring_after_10_and_26_hits(cut: Callable[..., Version]) -> None:
    rings = DartsRingFacts.load(cut()).as_list
    assert [one.points for one in rings] == [1, 2, 3, 5]
    # The 26th scoring hit raises the lowest scoring ring past Tan: the page's 25 is wrong.
    assert [one.misses_after_hits for one in rings] == [10, 26, None, None]


def test_bullseye_streaks_pay_lives_points_and_the_trophy(cut: Callable[..., Version]) -> None:
    streaks = DartsStreakFacts.load(cut()).as_list
    assert [(one.every, one.lives, one.points, one.items) for one in streaks] == [
        (3, 1, 5, []), (9, 2, 20, ["Trophy24"]),
    ]


def test_the_minigames_page_shows_the_wind_at_its_named_counts(cut: Callable[..., Version]) -> None:
    tables = json.loads(Minigames(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    assert [one["hits"] for one in tables["wind"]["rows"]] == [*range(6, 61, 6), 90, 120, 180, 240, 300]
    assert tables["wind"]["values"]["intro"].startswith("The wind changes after every 6th scoring hit.")
    assert "new wind 60% of the time" in tables["wind"]["values"]["intro"]
    assert tables["rings"]["rows"][1]["stops"] == "A miss after the 26th scoring hit"
    assert "the {{ItemDisplay|Nine Dart Finish}} trophy" in tables["rings"]["values"]["footer"]
