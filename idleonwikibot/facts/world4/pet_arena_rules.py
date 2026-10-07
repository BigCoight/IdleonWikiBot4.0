"""The endless pet arena's enemy health, as the wave setup computes it.

The arena copies each wave of ``TerritoryINF`` into ``TerritoryInfo[14]``, one
group of four per enemy slot ``k``, and for every enemy whose id does not begin
``Mob`` replaces the health with a formula of the wave ``this._DN1`` (the row),
the cycle ``this._DN2`` (how many times the fifty rows have been fought) and
the slot::

    TerritoryInfo[14][9 + 4*k] = (75 + Math.pow(wave + cycle*rows + 4, 2)) * ...

The expression is stored with the slot's variable as its input.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.rules import RuleBranch
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Named, Raw
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.base import Model


def _record(holes: dict[str, Any]) -> Record:
    """The health, kept as the bundle writes it, as a rule of the slot: of the
    values written into a slot's column 9, the one that is a formula.

    Raises:
        FactNotFound: If not exactly one is.
    """
    formulas = {
        (slot, health) for slot, health in zip(holes["slot"], holes["health"], strict=True) if "Math.pow" in health
    }
    if len(formulas) != 1:
        raise FactNotFound(f"the arena's enemy health is computed in {len(formulas)} places, not one")
    slot, health = formulas.pop()
    return {"rules": {"health": {"inputs": [slot], "statements": [], "expression": health}}}


class RulesRecord(Model):
    """``PetArenaRulesRecord.rules``."""

    health: RuleBranch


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
)
