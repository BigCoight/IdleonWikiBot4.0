"""Killroy's Skull Shop as its code runs it: tiers, bonuses, display and readers.

``SkullShopDesc`` holds each offer's text, price and drop. Everything else the
shop does is code in its behaviour (``scripts.ActorEvents_122``) and in the
dispatch functions:

- **the bonus rule**, ``RandomEvent("KillroyBonuses", t)``, a ternary over
  ``t`` that turns a purchase count kept in ``OptionsListAccount`` into a bonus;
- **the tiers**: the shop's second and third rows of offers are clickable only
  when ``RiftStuff("KillroyXtra")`` or ``RiftStuff("KillroyXtra2")`` is 1, and
  the click adds the row's first offer to the column clicked;
- **the purchases**: ``N == this._Qinfo[7] ? OLA[s] = OLA[s] + 1``, which ties
  offer ``N`` to slot ``s``, and through the slot to its bonus;
- **the display**: ``replace(this._DummyText2, "{", "" + term)`` per offer,
  where ``term`` rounds the bonus the way the shop prints it;
- **the readers**: every other call of the bonus rule, with the term the game
  writes around it.

**A reader is recorded with the term around the call, not with a verdict.**
``Math.max(1, v)`` and ``(1 + v / 100)`` are the term; whether the value is
summed with others, and whether that sum is divided by 100, is ``sum``. The
repository runs the term and decides whether the reader agrees with what the
shop prints. Two readers of row 16 and 17 read a multiplier as a percentage;
that is the game's, and nothing here corrects it.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.rules import RuleBranch
from idleonwikibot.facts.shapes.one.killroy_shop import KillroyShop
from idleonwikibot.models._core.base import Model


class Purchase(Model):
    """One of ``KillroyShopRecord.purchases``."""

    offer: int
    slot: int
    chance: float
    while_below: int | None


class Shown(Model):
    """One of ``KillroyShopRecord.shown``."""

    offer: int
    bonus: int
    mark: str
    term: str
    text: str | None
    first_line: str | None
    from_count: int | None


class Reader(Model):
    """One of ``KillroyShopRecord.readers``."""

    bonus: int
    place: str
    term: str
    sum_: str = Field(alias='sum')


class Candy(Model):
    """``KillroyShopRecord.candy``."""

    chance: float
    then: list[int]
    otherwise: list[int]


class KillroyShopRecord(Model):
    """The ``killroy_shop`` record."""

    bonus: RuleBranch
    tiers: dict[str, RuleBranch]
    tier_first_offers: dict[str, int]
    purchases: list[Purchase]
    shown: list[Shown]
    readers: list[Reader]
    candy: Candy


KILLROY_SHOP = Fact(
    name="killroy_shop",
    at=WHOLE_FILE,
    about="Killroy's Skull Shop: its tiers, bonus rule, purchases, printed terms and readers",
    read=KillroyShop(),
    gives=KillroyShopRecord,
)
