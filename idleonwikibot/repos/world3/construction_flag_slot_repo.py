"""Each Construction board slot's flag requirement, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.world3.construction_flag_slot import ConstructionFlagSlot
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, game_rules
from idleonwikibot.repos.world3.construction_flag_requirement_repo import (
    ConstructionFlagRequirementRepo,
)

RULES, REQUIREMENT, BOARD = "flag_rules", "FlagReq", "flag_board"


class ConstructionFlagSlotRepo(Repository[ConstructionFlagSlot]):
    """One row per slot, keyed by slot: the main board's, then the tiny columns'.

    The board's shape is the ``flag_board`` code fact; each requirement is the
    ``FlagReq`` rule run on the slot, reading `FlagReqs` for the main board.
    """

    sections = (FACTS,)
    category = "Worlds/3"

    stored: ConstructionFlagRequirementRepo

    def build(self) -> None:
        board = code_fact(self, BOARD)
        rules = game_rules(self, RULES)
        if board is None or rules is None:
            return
        stored = [entry.requirement for entry in self.stored.as_list]
        bindings = {"CustomLists": {"h": {"FlagReqs": stored}}}
        opened = set(board["open"])
        slots = [("main", slot, slot // board["perRow"], slot % board["perRow"]) for slot in range(board["main"])]
        slots += [("tiny", board["tinyFrom"] + at, at % board["perColumn"], at // board["perColumn"])
                  for at in range(board["tiny"])]
        for kind, slot, row, column in slots:
            try:
                requirement = None if slot in opened else rules[REQUIREMENT].run(slot, 0, bindings=bindings)
            except RuleRefused as error:
                self.version.problem(f"{RULES} {slot}: {error}")
                continue
            self.add(str(slot), ConstructionFlagSlot(slot=slot, board=kind, row=row, column=column,
                                                     requirement=requirement))
