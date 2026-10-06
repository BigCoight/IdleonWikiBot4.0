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

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.rules import RuleBranch
from idleonwikibot.models.base import Model


def read_pet_arena_rules(root: Node, source: bytes) -> Record:
    """``{"rules": {"health": {"inputs": [slot variable], ...}}}``.

    Raises:
        FactNotFound: If the health is not computed in exactly one place.
    """
    found = {
        (text_of(one["slot"], source), text_of(one["value"], source))
        for one in matches(
            root,
            "((assignment_expression left: (subscript_expression object: (_) @owner"
            " index: (binary_expression left: (number) @first right: (binary_expression"
            " right: (identifier) @slot))) right: (_) @value)"
            ' (#match? @owner "TerritoryInfo.14.$") (#eq? @first "9") (#match? @value "Math[.]pow"))',
        )
    }
    if len(found) != 1:
        raise FactNotFound(f"the arena's enemy health is computed in {len(found)} places, not one")
    slot, expression = found.pop()
    return {"rules": {"health": {"inputs": [slot], "statements": [], "expression": expression}}}


class RulesRecord(Model):
    """``PetArenaRulesRecord.rules``."""

    health: RuleBranch


class PetArenaRulesRecord(Model):
    """The ``pet_arena_rules`` record."""

    rules: RulesRecord


PET_ARENA_RULES = Fact(
    name="pet_arena_rules",
    at=WHOLE_FILE,
    about="the endless pet arena's enemy health by wave, cycle and slot",
    read=read_pet_arena_rules,
    gives=PetArenaRulesRecord,
)
