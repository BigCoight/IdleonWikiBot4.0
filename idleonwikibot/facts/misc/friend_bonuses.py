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

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import Prefix, occurrences
from idleonwikibot.facts.shapes.branches import PerBranch, Value
from idleonwikibot.facts.shapes.composite import OneOf, Terms
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model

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
QTY = InBranch("Thingies", "FriendBonusQTY", PerBranch(arm=ARM, otherwise=Value(), record=lambda read: read.keys))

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


def read_screen(root: Node, source: bytes) -> Record:
    """The screen's texts, and what it pushes next: the offered bonuses, or the
    server variable listing them.

    Raises:
        FactNotFound: If the texts are not pushed once, followed by a push.
    """
    found = []
    for string in occurrences(root, source, TEXTS):
        call = string.parent.parent if string.parent is not None and string.parent.parent is not None else None
        if call is None or call.type != "call_expression":
            continue
        item = call
        while item.parent is not None and item.parent.type == "parenthesized_expression":
            item = item.parent
        following = item.next_named_sibling
        arguments = unwrapped(following).child_by_field_name("arguments") if following is not None else None
        if arguments is None or len(arguments.named_children) != 1:
            continue
        pushed = unwrapped(arguments.named_children[0])
        offered_by = None
        if pushed.type == "call_expression":
            named = pushed.child_by_field_name("arguments")
            if named is None or not named.named_children or named.named_children[0].type != "string":
                continue
            offered_by = str(literal(named.named_children[0], source))
            offered = None
        elif pushed.type == "string":
            offered = [int(one) for one in str(literal(pushed, source)).split(",") if one]
        else:
            continue
        found.append({"texts": str(literal(string, source)).split(","), "offered": offered, "offered_by": offered_by})
    if len(found) != 1:
        raise FactNotFound(f"the screen's texts are pushed {len(found)} ways, not one")
    return found[0]


def _record(parts: dict[str, Any]) -> Record:
    """The bonuses, the curve, what is offered and the companions' shares.

    Raises:
        FactNotFound: If the arms disagree on the curve, or no companion shares the multiplier.
    """
    arms = parts["qty"]
    curves = {(one["cap"], one["floor"], one.get("scale", 1.0), one["level"], one["half"]) for one in arms.values()}
    if len(curves) != 1:
        raise FactNotFound(f"the arms do not share one curve: {curves}")
    cap, floor, scale, level_cap, half = curves.pop()
    screen = parts["screen"]
    texts = screen["texts"]
    bonuses = [{"index": int(index), "text": texts[int(index)].replace("_", " "), "base": arm["base"]}
               for index, arm in arms.items() if int(index) < len(texts)]
    shares = [{"companion": one["companion"], "percent": one["percent"], "plus": one["kind"] == 1}
              for one in parts["shares"]["sum"]["terms"]]
    if not shares:
        raise FactNotFound("FriendBonusXtraMulti: no companion shares it")
    return {
        "bonuses": bonuses,
        "curve": {"cap": cap, "floor": floor, "scale": scale, "level_cap": level_cap, "half": half},
        "offered": screen["offered"], "offered_by": screen["offered_by"], "shares": shares,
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
    read=Join({"qty": QTY, "screen": read_screen, "shares": SHARES}, record=_record),
    gives=FriendBonusesRecord,
)
