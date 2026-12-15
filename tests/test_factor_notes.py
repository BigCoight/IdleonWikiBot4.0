"""A bonus that multiplies one total of a stat says what it multiplies."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.wiki.effect_notes import total_note
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
from idleonwikibot.models.items.worn_stat import WornStat
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.views.plumbing.bonus_index.bonus_notes import (
    FACTORS,
    LastOnly,
    factor_read,
    factored,
)


def test_a_factor_notes_the_rows_of_its_total() -> None:
    factor, (_, rows) = next(iter(FACTORS.items()))
    grant = StatBonusGrant(repository="R", key="k", name="n", term="t", via=factor)
    other = StatBonusGrant(repository="R", key="other", name="o", term="other")
    assert factored([StatBonus(id="TotalStats.Mining_Power", grants=[grant, other])]) == {grant.bonus: rows}
    assert total_note(rows, None) == f"Multiplies only what {rows} add to a stat, not the whole stat."
    assert total_note(None, None) is None


def test_each_factor_is_read_by_a_worn_stat(newest: Callable[[], Version]) -> None:
    record = Source.for_version(newest()).repo(WornItemRepo).fact(STAT_FORMULAS)
    assert record is not None
    formulas = Formulas.read(record)
    for factor in FACTORS:
        assert any(factor_read(formulas.code(stat.rule), factor) for stat in WornStat), factor


def test_a_last_only_note_names_the_stats_and_the_total_they_start_from() -> None:
    note = total_note("obols", LastOnly(stats=["Weapon_Power", "STR"], starts_from="Hat Rack"))
    assert note is not None and "Weapon Power and STR" in note and "the Hat Rack's total" in note
