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

import math

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.join import Either, Join, Present
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.scratch import Pushes
from idleonwikibot.facts.shapes.values import dug, entries, number, table, whole
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: Where both screens read the crystals and the tries.
SCREENS = (Name("getMyStars"), Name("getCompanionGuarantee"))
STARS = "round(max(0, engine.getMyStars()))"
COUNT, NUMBER = Int(), Number()

WISH_COST = f"$$$ && {STARS} >= $cost && (this._GenINFO[$at] = engine.getCompanionGuarantee($box), $$$)"
#: The wish: its cost, its odds and its tries left.
WISH = Pieces(
    (
        Same(WISH_COST),
        Same('"1_in_" + ceil($base / (round(max(0, this._GenINFO[$at])) / $divide + 1) * 10) / 10 + $$$'),
        Same("max(0, $pity - this._GenINFO[$at])"),
    ),
    holes={"box": COUNT, "cost": COUNT, "at": COUNT, "base": NUMBER, "divide": NUMBER, "pity": COUNT},
    anchor=SCREENS,
    checks=("at",),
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
PUSHED = Pieces(
    (Each("this._GenINFO.push(null), this._GenINFO.push($run)"),),
    holes={"run": Pushes(0)},
    anchor=SCREENS,
    record=lambda values: _pushed(values["run"]),
)


def _pushed(pushed: Json) -> Record:
    """The pet and its cost: the two numbers pushed after a ``null`` and a ``0``.

    Raises:
        FactNotFound: If not one run is of that shape.
    """
    runs = [entries(run) for run in entries(pushed)]
    found = {
        (whole(run, 1), whole(run, 2)) for run in runs
        if len(run) >= 3 and all(isinstance(one, int | float) for one in run[1:3])  # noqa: PLR2004 -- 0, pet, cost
    }
    if len(found) != 1:
        raise FactNotFound(f"the event pet and its cost: {found}")
    pet, cost = found.pop()
    return {"pet": str(pet), "cost": str(cost)}


def _pet(parts: dict[str, Json]) -> Record:
    """The pet screen: its box, the pet and cost, the fewest crystals that open it, its odds."""
    read, named = table(parts["read"]), table(parts["named"])
    return {"box": read["box"], "pet": int(dug(named, str, "pet")), "cost": int(dug(named, str, "cost")),
            "least": number(read, "opens") + 1,
            "base": read["base"], "cap": read["cap"], "divide": read["divide"], "pity": read["pity"]}


class WishGamble(Model):
    """The wish: ``cost`` a try, the screen's odds ``1 in base / (1 + n / divide)``, sure at ``pity``."""

    box: int
    cost: int
    base: float
    divide: float
    pity: int

    def shown_odds(self, tries: int) -> float:
        """The ``N`` of the ``1 in N`` the screen shows after ``tries`` tries (:data:`WISH`'s odds piece)."""
        return math.ceil(self.base / (1 + tries / self.divide) * 10) / 10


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

    def shown_odds(self, tries: int) -> float:
        """The ``N`` of the ``1 in N`` the screen shows after ``tries`` tries (:data:`PET`'s odds piece)."""
        return math.floor(10 * (self.base - min(self.cap, tries) / self.divide) + 0.5) / 10


class EventPetGamblesRecord(Model):
    """The ``event_pet_gambles`` record: each screen the build has."""

    wish: WishGamble | None = None
    pet: PetGamble | None = None


EVENT_PET_GAMBLES = Fact(
    name="event_pet_gambles",
    at=WHOLE_FILE,
    about="the event pet gambles: each try's cost in Pet Crystals, the odds the screen shows and the tries to a sure win",
    read=Join(
        {
            "wish": Present(Collect(WISH_COST, holes={"cost": COUNT, "at": COUNT, "box": COUNT}, anchor=SCREENS, least=0), WISH),
            "pet": Present(
                Collect(PET_BUY, holes={"box": COUNT}, anchor=SCREENS, least=0),
                Join({"read": PET, "named": Either(NAMED, PUSHED)}, record=_pet),
            ),
        },
    ),
    gives=EventPetGamblesRecord,
    place=Place("Events"),
)
