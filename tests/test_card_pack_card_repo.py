"""The odds of one card pack giving a card, from its roll outcomes."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import pytest

from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome
from idleonwikibot.repos.cards.card_packs.card_pack_card_repo import CardPackCardRepo


class _Rows:
    def __init__(self, rows: list[Any]) -> None:
        self.as_list = rows


class _Version:
    version = "test"

    def __init__(self) -> None:
        self.problems: list[str] = []

    def problem(self, message: str) -> None:
        self.problems.append(message)


def _outcome(index: int, **fields: Any) -> Any:
    return SimpleNamespace(**RollOutcome(index=index, **fields).model_dump(), pack="CardPack9", passes=2)


def _built(packs: list[Any], boxes: list[Any]) -> CardPackCardRepo:
    repo = CardPackCardRepo(_Version())  # type: ignore[arg-type]
    repo.packs = _Rows(packs)  # type: ignore[assignment]
    repo.boxes = _Rows(boxes)  # type: ignore[assignment]
    repo.names = SimpleNamespace(  # type: ignore[assignment]
        resolved=lambda _source, key: None if key == "CardsF1" else key
    )
    repo.build()
    return repo


def test_a_card_on_every_pull_is_at_least_one_copy_per_pack() -> None:
    # Two pulls at 10% each: one pack gives at least one 19% of the time. A
    # plain product (20%) is an expected count, not a chance.
    repo = _built([_outcome(0, item="CardsA0", chance=0.1)], [])
    card = repo.get("CardPack9:CardsA0")
    assert card is not None
    assert card.per_pass == [0.1, 0.1]
    assert card.chance == pytest.approx(0.19)


def test_a_set_shares_its_chance_evenly_and_a_placeholder_has_no_row() -> None:
    repo = _built(
        [_outcome(0, family="CardsF", family_low=0, family_high=1, chance=0.2)], []
    )
    assert repo.get("CardPack9:CardsF1") is None
    card = repo.get("CardPack9:CardsF0")
    assert card is not None and card.per_pass == [0.1, 0.1]


def test_an_event_box_pack_pulls_one_more_than_the_pass_its_test_singles_out() -> None:
    # `3!=u` holds on every pull but the fourth, which is the boss card's; the
    # pack pulls four cards. Reading only the passes a card appears on would
    # miss that the boss card is pulled once per pack.
    boxes = [
        SimpleNamespace(**RollOutcome(index=0, item="CardsH1", chance=0.5, states=["3!=u"]).model_dump(), box="CardPack6"),
        SimpleNamespace(**RollOutcome(index=1, item="CardsA15", chance=1.0, states=["!(3!=u)"]).model_dump(), box="CardPack6"),
    ]
    repo = _built([], boxes)
    regular = repo.get("CardPack6:CardsH1")
    boss = repo.get("CardPack6:CardsA15")
    assert regular is not None and boss is not None
    assert (regular.passes, regular.per_pass) == (4, [0.5, 0.5, 0.5, 0.0])
    assert boss.per_pass == [0.0, 0.0, 0.0, 1.0]
