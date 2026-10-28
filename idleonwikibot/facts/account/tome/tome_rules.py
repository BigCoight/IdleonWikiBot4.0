"""The Tome's bonuses, read from the rules that compute them.

``Summoning("TomeBonus", t)`` answers each of the Tome's bonuses by its
number, in Tome points (``points``, the Tome screen's ``_GenInfo[84]``)::

    0 == t ? 10 * Math.pow(Math.floor(points / 100), .7) * (1 + ...)
    : 1 == t ? 1 == OptionsListAccount[196] ? 4 * Math.pow(Math.floor(Math.max(0, points - 4e3) / 100), .7) * (...) : 0
    : 3 == t ? DNSM.AlchBubbles.W8
    : 6 == t ? 1 == Summoning("EventShopOwned", 0) ? 4 * Math.pow(Math.floor(points / 1e3), .4) * (...) : 0 ...

so each is a coefficient times a floored, offset, divided point count to a
power, behind an account slot or an event-shop upgrade; or a bubble's value.
The screen draws bonuses 6 and 7 beside 0 and 2, as their multipliers.

The epilogue's bonuses (``Thingies("LoreEpiBon", i)``) share one shape:
``max * x / (half + x)``, ``x = Math.floor(Math.max(0, points - from) / step) ** power``,
``max`` and ``from`` each bonus's own (``Spelunky[21]``).
"""

from __future__ import annotations

from collections.abc import Mapping

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import MemberOf, OneOf, Within
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import dug, number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The Tome's points, as the screen keeps them.
POINTS = 'PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229")._GenInfo[84]'
NUMBER = Number()
INDEX = Int()

#: A bonus's formula: a coefficient times the floored, offset, divided points to a power.
FORMULAS: tuple[tuple[str, Mapping[str, HoleType]], ...] = (
    (f"pow(floor({POINTS} / $step), $power) * $coefficient * $$$", {"step": NUMBER, "power": NUMBER, "coefficient": NUMBER}),
    (f"pow(floor(max(0, {POINTS} - $from) / $step), $power) * $coefficient * $$$",
     {"from": NUMBER, "step": NUMBER, "power": NUMBER, "coefficient": NUMBER}),
)

def _with(holes: Mapping[str, HoleType], **more: HoleType) -> dict[str, HoleType]:
    """``holes`` with the holes in ``more`` added."""
    return {**holes, **more}


#: What a bonus's arm is: a formula, behind an account slot or an event-shop upgrade, or a bubble's value.
ARM = OneOf(
    tuple(("formula", formula, holes) for formula, holes in FORMULAS)
    + tuple(("slot", f"OptionsListAccount[$slot] == 1 ? {formula} : 0", _with(holes, slot=INDEX))
            for formula, holes in FORMULAS)
    + tuple(("upgrade", f'Summoning("EventShopOwned", $upgrade, 0) == 1 ? {formula} : 0', _with(holes, upgrade=INDEX))
            for formula, holes in FORMULAS)
    + tuple(("keyed", f'$_ == $bonus && Summoning("EventShopOwned", $upgrade, 0) == 1 ? {formula} : 0',
             _with(holes, bonus=INDEX, upgrade=INDEX)) for formula, holes in FORMULAS)
    + (("bubble", "$bubble", {"bubble": MemberOf("DNSM.h.AlchBubbles.h")}),),
)

#: ``Summoning("TomeBonus", t)``: one arm per bonus, after a test the screen is open.
BONUSES = InBranch("Summoning", "TomeBonus", PerBranch(around="$_ ? 0 : $chain", arm=ARM))

#: Where the Event Shop's Tome multipliers are drawn: the upgrade's place and the bonus it shows.
BESIDE = Collect(
    '$_ == $base && Summoning("EventShopOwned", $_, 0) == 1 && $drawn',
    holes={"base": INDEX, "drawn": Within('Summoning("TomeBonus", $multiplier, 0)', {"multiplier": INDEX})},
    anchor=Literal("TomeBonus"),
)

#: The epilogue's curve: the points past a cell, stepped, to a power, over a half plus itself.
EPILOGUE = Pieces(
    (Same(f"pow(floor(max(0, {POINTS} - $_) / $step), $power) / (pow($$$) + $half)"),),
    holes={"step": NUMBER, "power": NUMBER, "half": NUMBER},
    anchor=Name("Spelunky"),
)


def _bonus(key: str, arm: Mapping[str, Json]) -> dict[str, Json]:
    if arm["kind"] == "bubble":
        return {"bonus": int(key), "bubble": arm["bubble"]}
    return {
        "bonus": arm.get("bonus", int(key) if key else None), "coefficient": arm["coefficient"],
        "from": arm.get("from", 0.0), "step": arm["step"], "power": arm["power"],
        "slot": arm.get("slot"), "upgrade": arm.get("upgrade"),
    }


def _record(parts: dict[str, Json]) -> Record:
    """``{"bonuses": [...], "beside": {multiplier: base}, "epilogue": {...}}``.

    Raises:
        FactNotFound: If the bonuses are fewer than two, or no multiplier is drawn.
    """
    read = table(parts["bonuses"])
    otherwise = read["otherwise"]
    bonuses = [_bonus(key, table(arm)) for key, arm in table(read["keys"]).items()]
    if otherwise is not None and table(otherwise).get("kind") == "keyed":
        bonuses.append(_bonus("", table(otherwise)))
    if len(bonuses) < 2:
        raise FactNotFound(f'Summoning("TomeBonus") reads as {len(bonuses)} bonuses')
    beside: dict[str, Json] = {str(dug(one, int, "drawn", "multiplier")): one["base"] for one in rows(parts, "beside")}
    if not beside:
        raise FactNotFound("the Tome's multipliers are not drawn")
    return {"bonuses": sorted(bonuses, key=lambda one: number(one, "bonus")), "beside": beside, "epilogue": parts["epilogue"]}


class Bonus(Model):
    """One of ``TomeRulesRecord.bonuses``."""

    bonus: int
    coefficient: float | None = None
    from_: float | None = Field(default=None, alias='from')
    step: float | None = None
    power: float | None = None
    slot: int | None = None
    upgrade: int | None = None
    bubble: str | None = None


class Epilogue(Model):
    """``TomeRulesRecord.epilogue``."""

    step: float
    power: float
    half: float


class TomeRulesRecord(Model):
    """The ``tome_rules`` record."""

    bonuses: list[Bonus]
    beside: dict[str, int]
    epilogue: Epilogue


TOME_RULES = Fact(
    name="tome_rules",
    at=WHOLE_FILE,
    about="the Tome's bonuses and its epilogue's shape, from the rules that compute them",
    read=Join({"bonuses": BONUSES, "beside": BESIDE, "epilogue": EPILOGUE}, record=_record),
    gives=TomeRulesRecord,
    place=Place("Tome"),
)
