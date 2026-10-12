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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

STARS = r"\w\.getMyStars\(\)"
WISH_COST = re.compile(r"(\d+)<=Math\.round\(Math\.max\(0,c\.asNumber\(" + STARS + r"\)\)\)&&\(this\._GenINFO\[(\d+)\]="
                       r"c\.asNumber\(\w\.getCompanionGuarantee\((\d+)\)\)")
WISH_ODDS = r'"1_in_"\+Math\.ceil\((\d+)/\(1\+Math\.round\(Math\.max\(0,c\.asNumber\(this\._GenINFO\[{at}\]\)\)\)/(\d+)\)\*10\)/10'
WISH_PITY = r"Math\.max\(0,(\d+)-c\.asNumber\(this\._GenINFO\[{at}\]\)\)"
PET_BUY = re.compile(r"Math\.round\(Math\.max\(0,c\.asNumber\(" + STARS + r"\)\)\)>=c\.asNumber\(this\._GenINFO\[\d+\]\)&&"
                     r"\(this\._GenINFO\[\d+\]=Math\.round\(Math\.max\(0,c\.asNumber\(" + STARS + r"\)\)\),"
                     r"\w\.buyCompanionBox\((\d+)\)")
PET_OPENS = r"\((\d+)<c\.asNumber\(" + STARS + r"\)\|\|0<c\.asNumber\(\w\.getCompanionGuarantee\({box}\)\)\)"
PET_ODDS = (r'"1_in_"\+Math\.round\(10\*\((\d+)-Math\.min\((\d+),Math\.max\(0,c\.asNumber\(\w\.getCompanionGuarantee'
            r"\({box}\)\)\)/(\d+)\)\)\)/10")
PET_PITY = r"_DN1=Math\.round\((\d+)-Math\.max\(0,c\.asNumber\(\w\.getCompanionGuarantee\({box}\)\)\)\)"
PET_PUSHED = re.compile(r"push\(null\),this\._GenINFO\.push\(0\),this\._GenINFO\.push\((\d+)\),this\._GenINFO\.push\((\d+)\)")
PET_NAMED = re.compile(r'"Event_SpectacularPet(Type|Cost)"==e\)return"(\d+)"')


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


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} different matches")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def _wish(text: str) -> Record | None:
    costs = set(WISH_COST.findall(text))
    if not costs:
        return None
    if len(costs) != 1:
        raise FactNotFound(f"the wish's cost: {costs}")
    cost, at, box = costs.pop()
    base, divide = _one(WISH_ODDS.format(at=at), text, "the wish's odds")
    (pity,) = _one(WISH_PITY.format(at=at), text, "the wish's tries left")
    return {"box": int(box), "cost": int(cost), "base": float(base), "divide": float(divide), "pity": int(pity)}


def _pet(text: str) -> Record | None:
    boxes = set(PET_BUY.findall(text))
    if not boxes:
        return None
    if len(boxes) != 1:
        raise FactNotFound(f"the event pet's box: {boxes}")
    box = boxes.pop()
    (opens,) = _one(PET_OPENS.format(box=box), text, "the event pet's opening")
    base, cap, divide = _one(PET_ODDS.format(box=box), text, "the event pet's odds")
    (pity,) = _one(PET_PITY.format(box=box), text, "the event pet's tries left")
    named = dict(PET_NAMED.findall(text))
    if {"Type", "Cost"} <= named.keys():
        pet, cost = named["Type"], named["Cost"]
    else:
        pushed = set(PET_PUSHED.findall(text))
        if len(pushed) != 1:
            raise FactNotFound(f"the event pet and its cost: {pushed}")
        pet, cost = pushed.pop()
    return {"box": int(box), "pet": int(pet), "cost": int(cost), "least": int(opens) + 1, "base": float(base),
            "cap": float(cap), "divide": float(divide), "pity": int(pity)}


def read_event_pet_gambles(root: Node, source: bytes) -> Record:
    """Each gamble screen the build has.

    Raises:
        FactNotFound: If a screen is there but a part of it is not the shape above.
    """
    text = text_of(root, source)
    return {"wish": _wish(text), "pet": _pet(text)}


EVENT_PET_GAMBLES = Fact(
    name="event_pet_gambles",
    at=WHOLE_FILE,
    about="the event pet gambles: each try's cost in Pet Crystals, the odds the screen shows and the tries to a sure win",
    read=read_event_pet_gambles,
    gives=EventPetGamblesRecord,
)
