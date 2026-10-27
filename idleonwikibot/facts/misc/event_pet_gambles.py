"""The event pet gambles: what a try costs, the odds the screen shows, and the tries to a sure win.

Two screens buy a try with Pet Crystals (``getMyStars``) and send it to the
server (``buyCompanionBox(box)``); the server decides the win, and keeps the
tries made (``getCompanionGuarantee(box)``, ``n`` below):

- **The wish** (box 501, from 1.04): a try costs ``cost``
  (``275 <= getMyStars()``); the screen shows ``"1 in " + ceil(base / (1 + n /
  divide) * 10) / 10`` and ``max(0, pity - n)`` tries left.
- **The event pet** (box 601, from 1.09): the screen opens above ``least - 1``
  crystals (``2999 < getMyStars() || 0 < getCompanionGuarantee(601)``), a try
  costs the pushed cost, and the screen shows ``"1 in " + round(10 * (base -
  min(cap, n) / divide)) / 10`` and ``round(pity - n)`` tries left. The pet and
  its cost are two pushes of the screen's ``_GenINFO``, literals or, from 1.19,
  ``RunCodeOfType("Event_SpectacularPetType")`` and ``…Cost``.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import siblings
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model

#: Where both screens read the crystals and the tries.
SCREENS = (Name("getMyStars"), Name("getCompanionGuarantee"))
STARS = "round(max(0, engine.getMyStars()))"
COUNT, NUMBER = Int(0, 99999), Number(0, 1e9)

WISH_COST = f"$$$ && {STARS} >= $cost && (this._GenINFO[$at] = engine.getCompanionGuarantee($box), $$$)"
#: The wish: its cost, its odds and its tries left.
WISH = Pieces(
    (
        Same(WISH_COST),
        Same('"1_in_" + ceil($base / (round(max(0, this._GenINFO[$at])) / $divide + 1) * 10) / 10 + $$$'),
        Same("max(0, $pity - this._GenINFO[$at])"),
    ),
    holes={"cost": COUNT, "at": COUNT, "box": COUNT, "base": NUMBER, "divide": NUMBER, "pity": COUNT},
    anchor=SCREENS,
)

PET_BUY = (
    f"$$$ && {STARS} >= this._GenINFO[$_] && (this._GenINFO[$_] = {STARS}, engine.buyCompanionBox($box), $$$)"
)
#: The event pet: its box, where it opens, its odds and its tries left.
PET = Pieces(
    (
        Same(PET_BUY),
        Same("$opens < engine.getMyStars() || engine.getCompanionGuarantee($box) > 0"),
        Same('"1_in_" + round(($base - min($cap, max(0, engine.getCompanionGuarantee($box)) / $divide)) * 10) / 10'),
        Same("round($pity - max(0, engine.getCompanionGuarantee($box)))"),
    ),
    holes={"box": COUNT, "opens": COUNT, "base": NUMBER, "cap": NUMBER, "divide": NUMBER, "pity": COUNT},
    anchor=SCREENS,
)

#: From 1.19 the pet and its cost are named in ``RunCodeOfType``.
NAMED = Pieces(
    (
        Same('if ($_ == "Event_SpectacularPetType") { return $pet }'),
        Same('if ($_ == "Event_SpectacularPetCost") { return $cost }'),
    ),
    holes={"pet": Text(), "cost": Text()},
    anchor=(Literal("Event_SpectacularPetType"), Literal("Event_SpectacularPetCost")),
)

#: Before, the screen pushes them: ``push(null), push(0), push(<pet>), push(<cost>)``.
PUSHED_NULL = (
    "((call_expression function: (member_expression property: (property_identifier) @p)"
    ' arguments: (arguments (null))) @call (#eq? @p "push"))'
)


def _wish(root: Node, source: bytes) -> Record | None:
    if not Collect(WISH_COST, holes={"cost": COUNT, "at": COUNT, "box": COUNT}, anchor=SCREENS, least=0).entries(root, source):
        return None
    read = WISH(root, source)
    return {"box": read["box"], "cost": read["cost"], "base": read["base"], "divide": read["divide"], "pity": read["pity"]}


def _pushed(root: Node, source: bytes) -> tuple[int, int]:
    found = set()
    for one in matches(root, PUSHED_NULL):
        call = one["call"]
        function = call.child_by_field_name("function")
        if function is None or text_of(function, source) != "this._GenINFO.push":
            continue
        items = siblings(call)
        at = next((index for index, item in enumerate(items) if unwrapped(item) == call), None)
        following = items[at + 1 : at + 4] if at is not None else []
        values = []
        for item in following:
            item = unwrapped(item)
            arguments = item.child_by_field_name("arguments") if item.type == "call_expression" else None
            pushed = arguments.named_children if arguments is not None else []
            values.append(text_of(pushed[0], source) if len(pushed) == 1 and pushed[0].type == "number" else None)
        if len(values) == 3 and values[0] == "0" and values[1] is not None and values[2] is not None:
            found.add((int(values[1]), int(values[2])))
    if len(found) != 1:
        raise FactNotFound(f"the event pet and its cost: {found}")
    return found.pop()


def _pet(root: Node, source: bytes) -> Record | None:
    if not Collect(PET_BUY, holes={"box": COUNT}, anchor=SCREENS, least=0).entries(root, source):
        return None
    read = PET(root, source)
    try:
        named = NAMED(root, source)
        pet, cost = int(named["pet"]), int(named["cost"])
    except FactNotFound:
        pet, cost = _pushed(root, source)
    return {"box": read["box"], "pet": pet, "cost": cost, "least": read["opens"] + 1, "base": read["base"],
            "cap": read["cap"], "divide": read["divide"], "pity": read["pity"]}


def read_event_pet_gambles(root: Node, source: bytes) -> Record:
    """Each gamble screen the build has.

    Raises:
        FactNotFound: If a screen is there but a part of it is not the shape above.
    """
    return {"wish": _wish(root, source), "pet": _pet(root, source)}


class WishGamble(Model):
    """The wish: ``cost`` a try, the screen's odds ``1 in base / (1 + n / divide)``, sure at ``pity``."""

    box: int
    cost: int
    base: float
    divide: float
    pity: int


class PetGamble(Model):
    """The event pet: companion ``pet`` at ``cost`` a try, the screen open from ``least``
    crystals, its odds ``1 in base - min(cap, n) / divide``, sure at ``pity``."""

    box: int
    pet: int
    cost: int
    least: int
    base: float
    cap: float
    divide: float
    pity: int


class EventPetGamblesRecord(Model):
    """The ``event_pet_gambles`` record: each screen the build has."""

    wish: WishGamble | None = None
    pet: PetGamble | None = None


EVENT_PET_GAMBLES = Fact(
    name="event_pet_gambles",
    at=WHOLE_FILE,
    about="the event pet gambles: each try's cost in Pet Crystals, the odds the screen shows and the tries to a sure win",
    read=read_event_pet_gambles,
    gives=EventPetGamblesRecord,
)
