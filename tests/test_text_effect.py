"""Bonus rows whose text and effect disagree: what the detector reports, what a verdict covers, and the notes."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.bonuses.text_effect import (
    ALL_STATS,
    KINDS,
    MULTIPLIER,
    Judgement,
    Mismatch,
    judgements,
    mismatches,
)
from idleonwikibot.core.wiki.effect_notes import listed, mismatch_note
from idleonwikibot.models.misc.stat_bonus import StatBonus, StatBonusGrant


def _grant(key: str, text: str, stacks: list[str], slot: int | None = None) -> StatBonusGrant:
    return StatBonusGrant(repository="OneRepo", key=key, name=key, slot=slot, term=f"One({key})", text=text,
                          stacks=stacks)


def _stat(name: str, *grants: StatBonusGrant, includes: list[str] | None = None) -> StatBonus:
    return StatBonus(id=f"Stats.{name}", name=name, grants=list(grants), includes=includes or [])


def _found(*stats: StatBonus) -> dict[str, Any]:
    return {one.key: one for one in mismatches(stats)}


def test_a_value_shown_as_a_multiplier_and_read_only_as_a_percentage_is_reported() -> None:
    found = _found(_stat("Drops", _grant("a", "Boosts drops by {x", ["percent"])),
                   _stat("Dust", _grant("a", "Boosts drops by {x", ["percent group"])))
    assert found["a"].kind == MULTIPLIER and found["a"].stats == ("Drops", "Dust")


@pytest.mark.parametrize("text, stacks", [
    ("}x Coins", ["percent"]),           # the game's own display of 1 + v/100
    ("1.{x more power", ["percent group"]),
    ("Boosts drops by {x", ["percent", "multiplier"]),  # read as a multiplier somewhere
    ("Boosts drops by {x", ["floor"]),
    ("*1.05x Jade Gain", ["percent"]),    # a written multiplier: 1 + 5/100 agrees
])
def test_a_reading_that_can_agree_is_not_reported(text: str, stacks: list[str]) -> None:
    assert _found(_stat("Drops", _grant("a", text, stacks))) == {}


def _four(*holding: str, key: str = "a", text: str = "+{% All Stats", per_slot: bool = False) -> list[StatBonus]:
    stats = [_stat(name, *([_grant(key, text, ["percent"], slot=at if per_slot else None)]
                           if name in holding else []), includes=["All Stat"])
             for at, name in enumerate(("STR", "AGI", "WIS", "LUK"))]
    return [*stats, _stat("All Stat", *([_grant(key, text, ["percent"])] if "All Stat" in holding else []))]


def test_all_stats_read_through_a_stat_every_one_of_the_four_includes_agrees() -> None:
    assert _found(*_four("All Stat")) == {}


def test_all_stats_read_one_slot_per_stat_agrees_on_all_its_slots_together() -> None:
    assert _found(*_four("STR", "AGI", "WIS", "LUK", per_slot=True)) == {}


def test_all_stats_reaching_three_of_the_four_is_reported_with_what_it_reaches() -> None:
    found = _found(*_four("STR", "AGI", "WIS"))
    assert found["a"].kind == ALL_STATS and set(found["a"].reaches) == {"STR", "AGI", "WIS"}


def test_a_verdict_covers_its_row_while_the_text_holds() -> None:
    verdict = Judgement("OneRepo", "a", "Boosts drops by {x", "agrees", "why")
    row = Mismatch(MULTIPLIER, "OneRepo", "a", "a", "Boosts drops by {x", ("Drops",))
    assert verdict.covers(row)
    assert not verdict.covers(Mismatch(MULTIPLIER, "OneRepo", "a", "a", "Boosts drops by a lot {x", ("Drops",)))


def test_every_verdict_has_a_known_kind_and_a_reason_and_none_repeats() -> None:
    seen = set()
    for one in judgements():
        assert one.kind in KINDS and one.why
        assert (one.repository, one.key) not in seen
        seen.add((one.repository, one.key))


def test_each_note_says_what_the_text_says_and_what_the_code_does() -> None:
    assert "×(1 + value/100)" in mismatch_note(Mismatch(MULTIPLIER, "R", "k", "n", "{x", ("Drops",)))
    note = mismatch_note(Mismatch(ALL_STATS, "R", "k", "n", "All Stats", ("STR",), reaches=("STR", "WIS")))
    assert "STR and WIS" in note and "All Stats" in note


def test_names_are_listed_with_and_before_the_last() -> None:
    assert [listed([]), listed(["a"]), listed(["a", "b"]), listed(["a", "b", "c"])] == ["", "a", "a and b", "a, b and c"]
