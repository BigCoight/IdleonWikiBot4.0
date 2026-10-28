"""The friend screen's bonuses: which there are, which are offered, and what each is worth.

A friend sends one bonus with their account level; the receiver gets
``FriendBonusQTY(bonus, level)`` times ``FriendBonusXtraMulti``::

    "FriendBonusQTY":  0 == t ? 100 * min(1.5, .25 + min(3e4, max(0, L)) / (min(3e4, max(0, L)) + 12e3) * 1.5)
                     : 1 == t ? 30 * ... : 0
    "FriendBonusXtraMulti": 1 + (100 * Companions(30) + 25 * CompLV2(44)) / 100

so a bonus is ``base * min(cap, floor + scale * Lc / (Lc + half))`` with
``Lc = min(level_cap, max(0, L))`` (builds before 1.19 write no ``* scale``:
``scale`` is 1). The screen's texts are one string pushed into its
``_GeneralINFO`` (``"{%_Total_Damage,{%_Class_EXP_gain,…,{%_filler"``), and the
next push is the offered bonuses: a list in the code (``"0,1,2,3,4,5"``), or the
server variable it is read from (``getServerVarLoadString("A_friendBons")``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Prefix
from idleonwikibot.facts.shapes.branches import PerBranch, Value
from idleonwikibot.facts.shapes.composite import OneOf, Terms
from idleonwikibot.facts.shapes.holes import Int, Number, Text, Words
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries, number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

NUMBER = Number()
CURVE = {"cap": NUMBER, "level": NUMBER, "half": NUMBER, "floor": NUMBER, "base": NUMBER}
#: The level read, capped: ``Math.min(level_cap, Math.max(0, L))``.
LEVEL = "min($level, max(0, $_))"

#: ``FriendBonusQTY``: each bonus's base times one curve of the friend's level
#: (builds before 1.19 write no ``* scale``).
ARM = OneOf((
    ("scaled", f"min($cap, {LEVEL} / ({LEVEL} + $half) * $scale + $floor) * $base", {**CURVE, "scale": NUMBER}),
    ("plain", f"min($cap, {LEVEL} / ({LEVEL} + $half) + $floor) * $base", CURVE),
))
QTY = InBranch("Thingies", "FriendBonusQTY", PerBranch(arm=ARM, otherwise=Value(), keys=True))

#: ``FriendBonusXtraMulti``: one plus each companion's share, in hundredths.
SHARES = InBranch("Thingies", "FriendBonusXtraMulti", Pieces(
    ("$sum / 100 + 1",),
    holes={"sum": Terms(kinds=(
        ("Companions($companion) * $percent", {"companion": Int(), "percent": NUMBER}),
        ("CompLV2($companion) * $percent", {"companion": Int(), "percent": NUMBER}),
    ))},
))

#: The screen's texts, pushed as one comma-joined string.
TEXTS = Prefix("{%_Total_Damage")


#: The screen pushes its texts, then the bonuses offered: a list, or the
#: server variable listing them.
SCREEN = Pieces(
    ("$_.push($texts), $_.push($offered)",),
    holes={
        "texts": Words(",", first="{%_Total_Damage"),
        "offered": OneOf((
            ("served", 'engine.getServerVarLoadString($by)', {"by": Text()}),
            ("listed", "$listed", {"listed": Text()}),
        )),
    },
    anchor=TEXTS,
)


def _record(parts: dict[str, Json]) -> Record:
    """The bonuses, the curve, what is offered and the companions' shares.

    Raises:
        FactNotFound: If the arms disagree on the curve, or no companion shares the multiplier.
    """
    arms = {index: table(arm) for index, arm in table(parts["qty"]).items()}
    curves = {(number(one, "cap"), number(one, "floor"), number(one, "scale") if "scale" in one else 1.0,
               number(one, "level"), number(one, "half")) for one in arms.values()}
    if len(curves) != 1:
        raise FactNotFound(f"the arms do not share one curve: {curves}")
    cap, floor, scale, level_cap, half = curves.pop()
    screen = table(parts["screen"])
    texts, offered = entries(screen, "texts"), table(screen["offered"])
    bonuses: list[Json] = [{"index": int(index), "text": dug(texts[int(index)], str).replace("_", " "), "base": arm["base"]}
               for index, arm in arms.items() if int(index) < len(texts)]
    shares: list[Json] = [{"companion": one["companion"], "percent": one["percent"], "plus": one["kind"] == 1}
              for one in rows(parts, "shares", "sum", "terms")]
    if not shares:
        raise FactNotFound("FriendBonusXtraMulti: no companion shares it")
    return {
        "bonuses": bonuses,
        "curve": {"cap": cap, "floor": floor, "scale": scale, "level_cap": level_cap, "half": half},
        "offered": [int(one) for one in dug(offered, str, "listed").split(",") if one] if offered["kind"] == "listed" else None,
        "offered_by": offered.get("by"), "shares": shares,
    }


class FriendBonus(Model):
    """One bonus: its place, the screen's text (``{`` the value) and its base."""

    index: int
    text: str
    base: float

    class Meta:
        hide = ("index",)


class FriendCurve(Model):
    """``min(cap, floor + scale * Lc / (Lc + half))``, ``Lc = min(level_cap, max(0, L))``."""

    cap: float
    floor: float
    scale: float
    level_cap: float
    half: float


class FriendShare(Model):
    """``percent``% more of every bonus with companion ``companion`` (its upgraded form where ``plus``)."""

    companion: int
    percent: float
    plus: bool


class FriendBonusesRecord(Model):
    """The ``friend_bonuses`` record."""

    bonuses: list[FriendBonus]
    curve: FriendCurve
    #: The bonuses offered, where the code lists them; None where the server does.
    offered: list[int] | None
    #: The server variable that lists them, where it does.
    offered_by: str | None
    shares: list[FriendShare]


FRIEND_BONUSES = Fact(
    name="friend_bonuses",
    at=WHOLE_FILE,
    about="the friend bonuses: their texts and bases, the level curve, which are offered and the companions' shares",
    read=Join({"qty": QTY, "screen": SCREEN, "shares": SHARES}, record=_record),
    gives=FriendBonusesRecord,
    place=Place("Friends"),
)
