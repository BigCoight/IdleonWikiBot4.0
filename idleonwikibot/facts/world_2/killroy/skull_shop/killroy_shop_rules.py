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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts._core.rules import RuleBranch
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, Within
from idleonwikibot.facts.shapes.grants import Preceding
from idleonwikibot.facts.shapes.holes import Int, Number, Raw, Text
from idleonwikibot.facts.shapes.inside import Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.rules import BranchReaders, BranchRule
from idleonwikibot.facts.shapes.values import dug, maybe, number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: The shop's behaviour: its clicks, purchases and text.
SHOP = Screen(named="scripts.ActorEvents_122")
#: The ``RiftStuff`` keys that open the shop's second and third rows.
TIER_KEYS = ("KillroyXtra", "KillroyXtra2")
#: The test of which offer is selected.
OFFER = (("$offer == this._Qinfo[7]", {"offer": Int()}),)


def _click(key: str) -> Collect:
    """The offer a click on the row ``key`` opens selects: the column plus the row's first offer."""
    return Collect("this._DummyRepeatIndex = round($_ + $offset)", {"offset": Int()}, anchor=SHOP,
                   tests=((f'RiftStuff("{key}", 0) == 1', {}),))


def _line(name: str) -> Entry:
    """The text the run assigns to ``this.<name>``, None where it assigns none."""
    return Entry(Within(f"this.{name} = $line", {"line": Text()}, absent=True), "line")


#: Each offer's printed bonus: the mark it fills, the term, and the text swapped in before it.
SHOWN = Collect(
    'this._DummyText2 = engine.replace(this._DummyText2, $mark, "" + $term)',
    {"mark": Text(), "term": Readings({
        "bonus": Within('RandomEvent("KillroyBonuses", $bonus, $_)', {"bonus": Int()}), "term": Raw(),
    }, spread=("bonus",))},
    anchor=SHOP, tests=OFFER, optional=(("$from_count <= OptionsListAccount[$_]", {"from_count": Int()}),),
    whole=("swap", Preceding(direct=True, hole=Readings({"text": _line("_DummyText2"), "first_line": _line("_DummyText")}))),
    spread=("term", "swap"), order=("offer", "bonus", "mark", "term", "text", "first_line", "from_count"),
)
#: Each offer's ``+ 1`` to an account slot, with the draw and the slot bound above it.
PURCHASES = Collect(
    ("OptionsListAccount[$slot] = OptionsListAccount[$slot] + 1",
     "OptionsListAccount[$slot] = round(OptionsListAccount[$slot] + 1)"),
    {"slot": Int()}, anchor=SHOP, tests=OFFER,
    optional=(("$draw > random.randomInt($low, $high)", {"draw": Int(), "low": Int(), "high": Int()}),
              ("$while_below > OptionsListAccount[$below_slot]", {"while_below": Int(), "below_slot": Int()})),
)
#: How a dropped item's ``#`` is filled: one of two whole draws, by a draw.
CANDY = Pieces(
    ('$chance > random.randomFloat() ? DropSomething(engine.replace($_, "#", "" + random.randomInt($then_low, $then_high)), $$$)'
     ' : DropSomething(engine.replace($_, "#", "" + random.randomInt($otherwise_low, $otherwise_high)), $$$)',),
    {"chance": Number(), "then_low": Int(), "then_high": Int(), "otherwise_low": Int(), "otherwise_high": Int()},
    anchor=SHOP, layout={"then": ["then_low", "then_high"], "otherwise": ["otherwise_low", "otherwise_high"]},
)


def _record(parts: dict[str, Json]) -> Record:
    """Each row's one first offer, and each purchase once with its chance: the
    share of the whole draws below the draw's bound, and the bound on its own slot.

    Raises:
        FactNotFound: If a row's clicks add no offset, or two.
    """
    firsts: dict[str, Json] = {}
    for key, clicks in table(parts["tier_first_offers"]).items():
        offsets = {dug(one, int, "offset") for one in rows(clicks)}
        if len(offsets) != 1:
            raise FactNotFound(f"the {key} row's clicks add {sorted(offsets)}, not one offset")
        firsts[key] = offsets.pop()
    purchases = {
        (dug(one, int, "offer"), dug(one, int, "slot"),
         1.0 if one["draw"] is None
         else (number(one, "draw") - number(one, "low")) / (number(one, "high") - number(one, "low") + 1),
         maybe(one, int, "while_below") if one["below_slot"] == one["slot"] else None): None
        for one in rows(parts, "purchases")
    }
    listed: list[Json] = [
        {"offer": offer, "slot": slot, "chance": chance, "while_below": below}
        for offer, slot, chance, below in sorted(purchases, key=lambda one: (one[0], one[2]))
    ]
    return {**parts, "tier_first_offers": firsts, "purchases": listed}


KILLROY_SHOP = Fact(
    name="killroy_shop",
    at=WHOLE_FILE,
    about="Killroy's Skull Shop: its tiers, bonus rule, purchases, printed terms and readers",
    read=Join({
        "bonus": BranchRule("RandomEvent", "KillroyBonuses"),
        "tiers": Join({key: BranchRule("RiftStuff", key) for key in TIER_KEYS}),
        "tier_first_offers": Join({key: _click(key) for key in TIER_KEYS}),
        "purchases": PURCHASES,
        "shown": SHOWN,
        "readers": BranchReaders("RandomEvent", "KillroyBonuses", SHOP),
        "candy": CANDY,
    }, record=_record),
    gives=KillroyShopRecord,
    place=Place("Killroy", "Skull Shop"),
)
