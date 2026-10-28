"""Each Construction board slot's flag requirement, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_3.construction.flag_board import FLAG_BOARD
from idleonwikibot.facts.world_3.construction.flag_rules import FLAG_RULES
from idleonwikibot.models.world_3.construction.construction_flag_slot import (
    ConstructionFlagSlot,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.construction.construction_flag_requirement_repo import (
    ConstructionFlagRequirementRepo,
)

REQUIREMENT = "FlagReq"


class ConstructionFlagSlotRepo(Repository[ConstructionFlagSlot]):
    """One row per slot, keyed by slot: the main board's, then the tiny columns'.

    The board's shape is the ``flag_board`` code fact; each requirement is the
    ``FlagReq`` rule run on the slot, reading `FlagReqs` for the main board.
    """
    place = Place("Construction")

    stored: ConstructionFlagRequirementRepo

    def build(self) -> None:
        board = self.fact(FLAG_BOARD)
        rules = self.rules(FLAG_RULES)
        if board is None or rules is None:
            return
        stored = [entry.requirement for entry in self.stored.as_list]
        bindings = {"CustomLists": {"h": {"FlagReqs": stored}}}
        opened = set(board.open_)
        slots = [("main", slot, slot // board.per_row, slot % board.per_row) for slot in range(board.main)]
        slots += [("tiny", board.tiny_from + at, at % board.per_column, at // board.per_column)
                  for at in range(board.tiny)]
        for kind, slot, row, column in slots:
            try:
                requirement = None if slot in opened else rules[REQUIREMENT].run(slot, 0, bindings=bindings)
            except RuleRefused as error:
                self.refused(f"{FLAG_RULES.name} {slot}", error)
                continue
            self.add(str(slot), ConstructionFlagSlot(slot=slot, board=kind, row=row, column=column,
                                                     requirement=requirement))
