"""Each post office box's bonuses at the most boxes it takes, from the game's own rule."""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.post_office.post_office_rules import POST_OFFICE_RULES
from idleonwikibot.models._core import formula
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.post_office.post_office_box_cap import PostOfficeBoxCap
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.post_office.post_office_box_upgrade_repo import (
    MAX_LEVEL_COLUMN,
    PostOfficeBoxUpgradeRepo,
)

RULE = "BonusAmount"
SECTION = "PostOffUpgradeInfo"

#: A box's three bonuses.
BONUSES = bot_parameter(range(3), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class PostOfficeBoxCapRepo(Repository[PostOfficeBoxCap]):
    """One row per box, keyed by its name, with ``BonusAmount`` at its most boxes.

    The rule reads the character's boxes in the shipment
    (``PostOfficeInfo[3][box][0]``) and the box's row; the curve it calls,
    ``ArbitraryCode5Inputs``, is :func:`models.formula.evaluate`.
    """

    upgrade_rows = Section(Texts, SECTION)
    place = Place("Post Office")

    boxes: PostOfficeBoxUpgradeRepo

    def build(self) -> None:
        rules = self.rules(POST_OFFICE_RULES)
        if rules is None:
            return
        rows = self.upgrade_rows
        lists = self.version.section_read_by_rules(SECTION)
        for index, (name, _box) in enumerate(self.boxes.items()):
            most = math.ceil(float(rows[index].values[MAX_LEVEL_COLUMN])) - 1
            bindings = _bindings(lists, len(rows), index, most)
            try:
                values = [rules[RULE].run(index, which, bindings=bindings) for which in BONUSES]
            except RuleRefused as error:
                self.refused(f"{POST_OFFICE_RULES.name} {name}", error)
                continue
            self.add(name, PostOfficeBoxCap(box=name, most_boxes=most, at_most=values))


def _bindings(rows: GameValue, count: int, index: int, boxes: int) -> dict[str, Any]:
    """What ``BonusAmount`` reads, with ``boxes`` in the box at ``index`` of ``count``."""
    invested = [[0] for _ in range(count)]
    invested[index] = [boxes]
    return {
        "CustomLists": {"h": {SECTION: rows}},
        "PostOfficeInfo": [[], [], [], invested],
        "DNSM": {"h": {}},
        "ArbitraryCode5Inputs(...)": lambda func, x1, x2, level, *_: formula.evaluate(
            str(func), float(x1), float(x2), float(level)),
    }
