"""The Clamworks' Scurgeworks page on build 1.23: its upgrades, their costs, levels and fills."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world7.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world7.clamworks_scurge_upgrade_repo import (
    ClamworksScurgeUpgradeRepo,
)
from idleonwikibot.repos.world7.menagerie_rules import run
from idleonwikibot.repos.world7.menagerie_unlock_repo import MenagerieUnlockRepo
from idleonwikibot.subjects.clamworks import START_EXP, Clamworks


def test_the_scurgeworks_has_nine_upgrades_with_the_games_costs_and_levels(extracted: Callable[[str], Version]) -> None:
    upgrades = Source.for_version(extracted("1.23")).repo(ClamworksScurgeUpgradeRepo).as_list
    assert [str(one.name) for one in upgrades][:3] == ["RECKONING", "PEARL INFECTION", "SELF AFFLICTION"]
    # One Scurge point a level for each, and the levels the screen lists (the tenth, 9999, is no upgrade's).
    assert [one.cost for one in upgrades] == [1] * 9
    assert [one.level_required for one in upgrades] == [0, 5, 10, 25, 50, 100, 250, 500, 1000]
    assert [one.bonus_per_level for one in upgrades] == [1, 50, 200, 25, 150, 10, 1, 10, 10]


def test_a_build_before_the_scurgeworks_has_none(extracted: Callable[[str], Version]) -> None:
    assert len(Source.for_version(extracted("1.22")).repo(ClamworksScurgeUpgradeRepo).as_list) == 0


def test_the_scurgeworks_page_publishes_its_rows_and_rules(extracted: Callable[[str], Version]) -> None:
    page = json.loads(Clamworks(Source.for_version(extracted("1.23")), "1.23").page().text)["_tables"]["scurge"]
    assert len(page["rows"]) == 9
    values = page["values"]
    # Scurge EXP for the next level: (50 + 15 L) * 1.08^L.
    assert [round(at(values["exp_formula"], level)) for level in (0, 1, 10)] == [50, 70, round(200 * 1.08**10)]
    assert values["unlock_text"] == "New Musselini Upgrades at The Clamworks" and values["monster"] == "Noble Clam"


def test_gravestarts_fill_is_the_games_starting_exp(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.23")
    rules = Source.for_version(version).repo(MenagerieUnlockRepo).fact(MENAGERIE_RULES)
    x1, x2 = START_EXP
    for level in (1, 10, 100, 1000):
        game = run(rules, "ScurgeStartingEXP", 0, bindings={"Menagerie[5][6]": level})
        assert x1 * level / (x2 + level) == pytest.approx(100 * game)
