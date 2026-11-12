"""One leaf of a random roll -- an outcome and its conditions -- as
:mod:`core.extract.rolls` reads it.

Shared by every fact that reads a box, a pack or an item's use through that
module. A field one kind of roll never writes is absent from its records and
``None`` here: ``times`` and ``slot`` belong to an item's use, ``spawn_count``
to a roll that spawns monsters.
"""

from __future__ import annotations

from typing import TypedDict

from pydantic import Field

from idleonwikibot.core.extract.account_tests import card_tests
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import whole_or_none
from idleonwikibot.models._core.stepped_draw import SteppedDraw
from idleonwikibot.models.account.guild_bonuses.roll_outcome import (
    AccountSetting as SetSlot,
)
from idleonwikibot.models.account.guild_bonuses.roll_outcome import (
    AccountTest as TestedSlot,
)
from idleonwikibot.models.account.guild_bonuses.roll_outcome import (
    CardTest as TestedCard,
)
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollRange
from idleonwikibot.models.account.guild_bonuses.slot_comparison import SlotComparison


class ItemFamily(Model):
    """An item drawn from a numbered family (``"CardsA" + randomInt(0, 15)``),
    or one the code computes, kept as its text under ``computed``."""

    family: str | None = None
    low: int | float | None = None
    high: int | float | None = None
    #: Members the code excludes from the family.
    excepted: list[str] | None = Field(default=None, alias="except")
    computed: str | None = None


class RolledNumber(Model):
    """A number drawn between two literals, or one the code computes: kept as its text, and where it is an
    amount stepped by a power of a uniform draw, as that draw's four numbers (`SteppedDraw`)."""

    random: str | None = None
    low: int | float | None = None
    high: int | float | None = None
    computed: str | None = None
    stepped: SteppedDraw | None = None


class Draw(Model):
    """The draw a range is taken on: the call, its bounds, and where it is made."""

    random: str
    low: int | float
    high: int | float
    at: int


class DrawRange(Model):
    """``start <= draw < below`` on one draw; ``below`` is None where unbounded."""

    draw: Draw
    start: int | float | None = Field(alias="from")
    below: int | float | None


class AccountSetting(Model):
    """An account slot the outcome sets."""

    slot: int
    value: int | float


class AccountTest(Model):
    """A state test on an account slot, as a comparison with a literal."""

    slot: int
    comparison: str
    value: int | float


class RollLeaf(Model):
    """One outcome: what it hands out, and the conditions on the path to it."""

    item: str | ItemFamily | None
    monster: str | None
    spawns: bool
    quantity: int | float | RolledNumber | None
    ranges: list[DrawRange]
    #: Second rolls on the path, as the code's text.
    picks: list[str]
    #: State tests on the path, as the code's text.
    states: list[str]
    #: None where a state test leaves the chance unconditional on nothing.
    chance: float | None
    effects: list[str]
    account_settings: list[AccountSetting] | None = None
    account_tests: list[AccountTest] | None = None
    #: An item's use: how many times its drops run.
    times: int | RolledNumber | None = None
    #: An item's use: the account slot it raises.
    slot: int | None = None
    spawn_count: int | RolledNumber | None = None


class OutcomeFields(TypedDict, total=False):
    """A leaf as :class:`models.account.guild_bonuses.roll_outcome.RollOutcome`'s fields, less the index:
    a key is absent where the leaf has no such value, so the model's default stands."""

    monster: str | None
    spawns: bool
    chance: float | None
    picks: list[str]
    states: list[str]
    grants: list[str]
    account_tests: list[TestedSlot]
    card_tests: list[TestedCard]
    account_settings: list[SetSlot]
    ranges: list[RollRange]
    item: str | None
    family: str | None
    family_low: int | None
    family_high: int | None
    family_except: list[str]
    item_computed: str | None
    spawn_count: int | None
    quantity: float | None
    quantity_low: float | None
    quantity_high: float | None
    quantity_computed: str | None


def outcome_fields(leaf: RollLeaf) -> OutcomeFields:
    """A leaf as :class:`OutcomeFields`."""
    fields: OutcomeFields = {
        "monster": leaf.monster,
        "spawns": bool(leaf.spawns),
        "chance": leaf.chance,
        "picks": list(leaf.picks),
        "states": list(leaf.states),
        "grants": list(leaf.effects),
        "account_tests": TestedSlot.from_records(leaf.account_tests or []),
        "card_tests": [TestedCard(card=card, comparison=SlotComparison(comparison), level=level)
                       for card, comparison, level in card_tests(leaf.states)],
        "account_settings": SetSlot.from_records(leaf.account_settings or []),
        "ranges": [
            RollRange(
                draw_low=span.draw.low,
                draw_high=span.draw.high,
                whole=span.draw.random == "randomInt",
                start=span.start,
                stop=span.below,
            )
            for span in leaf.ranges
        ],
    }
    item = leaf.item
    if isinstance(item, str):
        fields["item"] = item
    elif isinstance(item, ItemFamily) and item.family is not None:
        fields["family"] = item.family
        fields["family_low"] = whole_or_none(item.low)
        fields["family_high"] = whole_or_none(item.high)
        fields["family_except"] = list(item.excepted or [])
    elif isinstance(item, ItemFamily) and item.computed is not None:
        fields["item_computed"] = item.computed
    if isinstance(leaf.spawn_count, int | float) and not isinstance(leaf.spawn_count, bool):
        fields["spawn_count"] = leaf.spawn_count
    quantity = leaf.quantity
    if isinstance(quantity, int | float) and not isinstance(quantity, bool):
        fields["quantity"] = quantity
    elif isinstance(quantity, RolledNumber) and quantity.random is not None:
        fields["quantity_low"] = quantity.low
        fields["quantity_high"] = quantity.high
    elif isinstance(quantity, RolledNumber) and quantity.computed is not None:
        fields["quantity_computed"] = quantity.computed
    return fields


def stepped_quantity(leaf: RollLeaf) -> SteppedDraw | None:
    """The leaf's quantity where the code steps it by a power of a uniform draw (`SteppedDraw`)."""
    return leaf.quantity.stepped if isinstance(leaf.quantity, RolledNumber) else None
