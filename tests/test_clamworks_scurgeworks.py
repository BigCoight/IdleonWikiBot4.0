"""The Clamworks' Scurgeworks page on build 1.23: its upgrades, their costs, levels and fills."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rules import run
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_fill_repo import (
    ClamworksFillRepo,
)
from idleonwikibot.repos.world_7.the_clamworks.clamworks_scurge_upgrade_repo import (
    ClamworksScurgeUpgradeRepo,
)
from idleonwikibot.subjects.world_7.the_clamworks.clamworks import Clamworks


def test_the_scurgeworks_has_nine_upgrades_with_the_games_costs_and_levels(cut: Callable[..., Version]) -> None:
    upgrades = Source.for_version(cut(1)).repo(ClamworksScurgeUpgradeRepo).as_list
    assert [str(one.name) for one in upgrades][:3] == ["RECKONING", "PEARL INFECTION", "SELF AFFLICTION"]
    # One Scurge point a level for each, and the levels the screen lists (the tenth, 9999, is no upgrade's).
    assert [one.cost for one in upgrades] == [1] * 9
    assert [one.level_required for one in upgrades] == [0, 5, 10, 25, 50, 100, 250, 500, 1000]
    assert [one.bonus_per_level for one in upgrades] == [1, 50, 200, 25, 150, 10, 1, 10, 10]


def test_a_build_before_the_scurgeworks_has_none(cut: Callable[..., Version]) -> None:
    assert len(Source.for_version(cut(0)).repo(ClamworksScurgeUpgradeRepo).as_list) == 0


def test_the_scurgeworks_page_publishes_its_rows_and_rules(cut: Callable[..., Version]) -> None:
    page = json.loads(Clamworks(Source.for_version(build := cut(1)), build.version).page().text)["_tables"]["scurge"]
    assert len(page["rows"]) == 9
    values = page["values"]
    # Scurge EXP for the next level: (50 + 15 L) * 1.08^L.
    assert [round(at(values["exp_formula"], level)) for level in (0, 1, 10)] == [50, 70, round(200 * 1.08**10)]
    assert values["unlock_text"] == "New Musselini Upgrades at The Clamworks" and values["monster"] == "Noble Clam"


def test_the_fills_are_read_from_both_pages_of_the_screen(cut: Callable[..., Version]) -> None:
    fills = Source.for_version(cut(1)).repo(ClamworksFillRepo).by_key
    # Page 0 is the Pearl upgrades, page 1 the Scurgeworks, which the screen writes as the else of the first.
    assert {"0:0", "1:0", "2:0", "4:0", "5:0", "2:1", "3:1", "6:1"} <= set(fills)
    assert fills["2:1"].curve is not None and fills["2:1"].curve.kind == "power" and fills["2:1"].curve.per == 100
    assert fills["3:1"].curve is not None and fills["3:1"].curve.kind == "cheaper" and fills["3:1"].curve.per == 25
    assert fills["4:0"].curve is not None and fills["4:0"].curve.kind == "cheaper" and fills["4:0"].curve.per == 12
    assert fills["5:0"].curve is not None and (fills["5:0"].curve.base, fills["5:0"].curve.per) == (50, 50)
    # A count that stops at a most is no curve: its rule is written out. A fill that reads the map is left empty.
    assert fills["1:0"].curve is None and fills["1:0"].formula == "floor(min(25, 2 + L))"
    assert fills["7:1"].curve is None and fills["7:1"].formula is None


def test_gravestarts_fill_is_the_games_starting_exp(cut: Callable[..., Version]) -> None:
    version = cut(1)
    source = Source.for_version(version)
    rules = source.repo(MenagerieUnlockRepo).fact(MENAGERIE_RULES)
    assert rules is not None
    drawn = source.repo(ClamworksFillRepo).by_key["6:1"].curve
    assert drawn is not None and drawn.kind == "decay"
    for level in (1, 10, 100, 1000):
        game = run(rules, "ScurgeStartingEXP", 0, bindings={"Menagerie[5][6]": level})
        assert drawn.x1 * level / (drawn.x2 + level) == pytest.approx(100 * game)
