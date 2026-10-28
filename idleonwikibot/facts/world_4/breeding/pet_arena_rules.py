"""The endless pet arena's enemy health, as the wave setup computes it.

The arena copies each wave of ``TerritoryINF`` into ``TerritoryInfo[14]``, one
group of four per enemy slot ``k``, and for every enemy whose id does not begin
``Mob`` replaces the health with a formula of the wave ``this._DN1`` (the row),
the cycle ``this._DN2`` (how many times the fifty rows have been fought) and
the slot::

    TerritoryInfo[14][9 + 4*k] = (75 + Math.pow(wave + cycle*rows + 4, 2)) * ...

The expression is stored with the slot's variable as its input.

With Crucible Mode (a Menagerie unlock) on (``OptionsListAccount[627]`` is 1) the
health is that formula times ``1e5 * pow(1.03, this._GenINFO[66])``, ``_GenINFO[66]``
being the round fought counted from the first wave (``wave + cycle*rows``);
``hard_health`` holds that second formula.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts._core.rules import RuleBranch
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Named, Raw
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What marks the second arena's formula: the round counted from the first wave.
HARD_MARK = "_GenINFO"


def _record(holes: dict[str, Json]) -> Record:
    """The health, kept as the bundle writes it, as a rule of the slot: of the
    values written into a slot's column 9, the one that is a formula.

    Raises:
        FactNotFound: If not exactly one is.
    """
    formulas = {
        (slot, health)
        for slot, health in zip(
            [dug(one, str) for one in entries(holes, "slot")],
            [dug(one, str) for one in entries(holes, "health")],
            strict=True,
        )
        if "Math.pow" in health
    }
    hard = {one for one in formulas if HARD_MARK in one[1]}
    plain = formulas - hard
    if len(plain) != 1 or len(hard) > 1:
        raise FactNotFound(
            f"the arena's enemy health is computed in {len(plain)} places, not one, and {len(hard)} harder ones"
        )

    def branch(slot: str, health: str) -> dict[str, Json]:
        return {"inputs": [slot], "statements": [], "expression": health}

    rules: dict[str, Json] = {"health": branch(*plain.pop())}
    if hard:
        rules["hard_health"] = branch(*hard.pop())
    return {"rules": rules}


class RulesRecord(Model):
    """``PetArenaRulesRecord.rules``."""

    health: RuleBranch
    #: The second arena, which the Menagerie unlocks; None before it.
    hard_health: RuleBranch | None = None


class PetArenaRulesRecord(Model):
    """The ``pet_arena_rules`` record."""

    rules: RulesRecord


#: Each wave writes every arena slot's health into ``TerritoryInfo[14]``, four
#: columns a slot from column 9.
PET_ARENA_RULES = Fact(
    name="pet_arena_rules",
    at=WHOLE_FILE,
    about="the endless pet arena's enemy health by wave, cycle and slot",
    read=Pieces(
        anchor=Name("TerritoryINF"),
        pieces=(Each("CustomLists.h.TerritoryInfo[14][9 + $_ * $slot] = $health"),),
        holes={"slot": Named(), "health": Raw()},
        record=_record,
    ),
    gives=PetArenaRulesRecord,
    place=Place("Breeding"),
)
