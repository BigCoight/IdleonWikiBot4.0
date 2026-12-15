from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.items.worn_slots import WORN_SLOTS
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
from idleonwikibot.models.items.worn_stat import WornStat, WornTotal
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import worn_mismatch
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import GATE_WORDS


def test_the_worn_stats_are_the_rules_that_read_the_worn_total(newest: Callable[[], Version]) -> None:
    record = Source.for_version(newest()).repo(WornItemRepo).fact(STAT_FORMULAS)
    assert record is not None
    assert worn_mismatch(record) == []


def test_each_worn_item_counts_once_for_a_power_and_each_switch_has_words(newest: Callable[[], Version]) -> None:
    rows = Source.for_version(newest()).repo(WornItemRepo)
    worn = rows.fact(WORN_SLOTS)
    assert worn is not None
    assert rows.as_list
    powers = [stat for stat in WornStat if stat.power is not None]
    assert all(sum(stat in one.amounts for stat in powers) <= 1 for one in rows.as_list)
    assert {one.switch for one in worn.gated} <= set(GATE_WORDS)
    assert not any(WornStat.WEAPON_POWER in one.amounts for one in rows.as_list if one.in_dungeon)
    assert not any("Replica" in key for key, _ in rows.items())
    assert all(key == one.row for key, one in rows.items())
    assert {WornTotal.WORN, WornTotal.OBOLS} <= {one.total for one in rows.as_list}
