"""Bonus rows whose text and effect disagree: what the detector reports, what a verdict covers, and the notes."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.bonuses.text_effect import (
    ALL_CHARACTERS,
    ALL_STATS,
    CAPPED,
    KINDS,
    MULTIPLIER,
    SCALED,
    Judgement,
    Mismatch,
    capped,
    judgements,
    mismatches,
    scaled,
)
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.models.world_5.divinity.divinity_god import DivinityGod
from idleonwikibot.models.world_5.sailing.artifacts.sailing_artifact import (
    SailingArtifact,
)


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


ALL_CHARS = "{x Speed for finding pages! Works on all chars."


@pytest.mark.parametrize(("term", "reported"), [("GetTalentNumber(1, 7)", True), ("getbonus2(1, 7, -1)", False)])
def test_a_talent_said_to_work_on_all_characters_is_reported_only_when_read_per_character(term: str, reported: bool) -> None:
    grant = StatBonusGrant(repository="TalentRepo", key="7", name="Pages", term=term, text=ALL_CHARS, stacks=["floor"])
    kinds = {one.kind for one in mismatches([_stat("Speed", grant)])}
    assert (ALL_CHARACTERS in kinds) is reported


def _artifact(cap: float | None, *forms: str) -> SailingArtifact:
    row = SailingArtifact(name="Catcher", base_bonus=10, base_find_chance=200, qty_bonus=2, bonus="+{ more chests",
                          ancient_bonus=forms[0] if forms else "", ancient_bonus_qty=1)
    row.main_cap = cap
    return row


def test_an_artifact_capped_below_what_its_forms_say_is_reported() -> None:
    doubled = "The artifact's main bonus is doubled!"
    assert [one.values for one in capped([_artifact(3, doubled)])] == [(3.0,)]
    assert capped([_artifact(4, doubled)]) == []
    assert capped([_artifact(None, doubled)]) == []
    assert len(capped([_artifact(1, "1.25x higher chance")])) == 1


def _god(low: float | None) -> DivinityGod:
    row = DivinityGod.from_row(["Bug", "a", "b", 10, 1, 1.1, "+{ All Skill Efficiency", "c", 0, 0, 0, 0, 0, 0, 50])
    row.blessing_scale_low, row.blessing_scale_high = low, None if low is None else 1.8
    return row


def test_a_scaled_blessing_is_reported_with_its_value_and_bounds() -> None:
    assert [one.values for one in scaled([_god(0.1)])] == [(50.0, 0.1, 1.8)]
    assert scaled([_god(None)]) == []


def test_each_new_kind_has_a_note() -> None:
    assert "all characters" in mismatch_note(Mismatch(ALL_CHARACTERS, "R", "k", "n", ALL_CHARS, ("Speed",)))
    assert "at most 4" in mismatch_note(Mismatch(CAPPED, "R", "k", "n", "+{", (), values=(4.0,)))
    note = mismatch_note(Mismatch(SCALED, "R", "k", "n", "+{", (), values=(50.0, 0.1, 1.8)))
    assert "50 a level" in note and "0.1 to 1.8" in note
