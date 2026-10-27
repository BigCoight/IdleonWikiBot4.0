"""Verdicts on bonus rows no call asks for: what a verdict covers, and the Crucible's place in the list."""

from __future__ import annotations

import re

import pytest

from idleonwikibot.core.bonuses.unread_rows import KINDS, Judgement, Unread, judgements
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.overrides import load


def test_a_verdict_covers_the_rows_of_its_repository_with_its_text() -> None:
    verdict = Judgement("OneRepo", "Not in the game", "placeholder", "why")
    assert verdict.covers(Unread("OneRepo", "a", "Not in the game"))
    assert verdict.covers(Unread("OneRepo", "b", "Not in the game"))
    assert not verdict.covers(Unread("OneRepo", "a", "Now it does something"))
    assert not verdict.covers(Unread("OtherRepo", "a", "Not in the game"))


def test_a_verdict_with_a_key_covers_that_row_only() -> None:
    verdict = Judgement("OneRepo", "Same words", "not applied", "why", "7")
    assert verdict.covers(Unread("OneRepo", "7", "Same words"))
    assert not verdict.covers(Unread("OneRepo", "8", "Same words"))


def test_every_verdict_has_a_known_kind_and_a_reason_and_none_repeats() -> None:
    seen = set()
    for one in judgements():
        assert one.kind in KINDS and one.why, one
        assert (one.repository, one.key, one.text) not in seen, one
        seen.add((one.repository, one.key, one.text))


def test_an_unknown_kind_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.core.bonuses import unread_rows

    monkeypatch.setattr(unread_rows, "load", lambda name: {"row": [
        {"repository": "R", "text": "t", "kind": "forgotten", "why": "x"}]})
    with pytest.raises(ValueError, match="kind"):
        judgements()


def _labels() -> list[str]:
    def key(name: str) -> list[object]:
        return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", name)]

    return sorted((one.name for one in SECTIONS_ROOT.glob("*") if (one / "LabMainBonusDESC.json").is_file()), key=key)


def test_the_crucible_source_starts_at_the_first_crucible_rank() -> None:
    """The source reads Crucible bonus i as rank i plus the Arena's count: that count is where the repository's
    Crucible rows begin, on every extracted build that has them."""
    from idleonwikibot.repos._core.version import Version
    from idleonwikibot.repos.world_4.breeding.pet_arena.breeding_arena_bonus_repo import (
        BreedingArenaBonusRepo,
    )

    source = next(one for one in load("bonus_terms")["source"] if one.get("dispatch") == "PetArenaCrucBonus")
    checked = 0
    for label in _labels():
        rows = BreedingArenaBonusRepo.load(Version(label)).as_list
        crucible = [row.rank for row in rows if row.crucible]
        if crucible:
            assert min(crucible) == -source["key_offset"], label
            checked += 1
    if not checked:
        pytest.skip("no extracted build has the Crucible's bonuses on this disk")
