"""A bonus that multiplies one total of a stat says what it multiplies."""

from __future__ import annotations

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.core.wiki.factor_notes import (
    add_factor_notes,
    last_only_note,
    where_kinds,
)
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant


def test_where_kinds_reads_the_item_types_kept() -> None:
    assert where_kinds("specific.kind=Equip&specific.Type=Circle Obol|Square Obol") == ["Circle Obol", "Square Obol"]
    assert where_kinds("specific.kind=Equip&specific.Type!=Circle Obol") == []


def test_each_declared_factor_notes_the_kinds_its_total_sums() -> None:
    factored = [one for one in equipment_totals() if one.factor and where_kinds(one.where)]
    assert factored, "bonus_terms.toml declares a total with a factor"
    total = factored[0]
    grant = StatBonusGrant(repository="R", key="k", name="n", term=total.factor)
    other = StatBonusGrant(repository="R", key="other", name="o", term="other")
    entries: dict[str, dict[str, object]] = {"k": {}, "other": {}}
    kinds = dict.fromkeys(where_kinds(total.where), ("Things", ""))
    add_factor_notes([StatBonus(id=total.rule, grants=[grant, other])], entries, kinds, lambda one: one.key)
    assert entries["k"]["note"] == "Multiplies only what things add to a stat, not the whole stat."
    assert "note" not in entries["other"]


def test_a_last_only_note_names_the_stats_and_the_total_they_start_from() -> None:
    note = last_only_note(["Weapon_Power", "STR"], "Hat Rack")
    assert "Weapon Power and STR" in note and "the Hat Rack's total" in note
