"""The class levels at which each family bonus reaches a whole point."""

from __future__ import annotations

import math

from idleonwikibot.models.talents.family_bonuses.family_bonus_breakpoint import (
    FamilyBonusBreakpoint,
)
from idleonwikibot.models.talents.family_bonuses.game_class import GameClass
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.family_bonuses.game_class_repo import GameClassRepo

#: The curve whose whole points are listed. The others either reach no limit a
#: table could end at, or are text.
CURVE = "decay"

#: The highest class level searched.
MOST_LEVEL = 10**7


class FamilyBonusBreakpointRepo(Repository[FamilyBonusBreakpoint]):
    """One row per class and whole point, keyed ``class:points``.

    The game computes a family bonus as ``FamilyBonsuesREAL``: the class's curve
    (``ClassFamilyBonuses`` columns 1 to 3) at ``max(0, round(level - offset))``,
    the offset being ``ClassAccountBonus[class][1]``. The curve is
    `models.formula`'s port of the game's, through `GameClassRepo`'s ``family_scaling``.
    """

    sections = ()
    place = Place("Family Bonuses", plumbing=True)

    classes: GameClassRepo

    def build(self) -> None:
        for one in self.classes.as_list:
            scaling = one.family_scaling
            if scaling is None or scaling.func != CURVE:
                continue
            points = 1
            while True:

                def reaches(level: int, points: int = points, one: GameClass = one) -> bool:
                    return math.floor(_bonus(one, level)) >= points

                level = least_whole(reaches, 0, MOST_LEVEL)
                if level is None:
                    break
                row = FamilyBonusBreakpoint(class_index=one.index, points=points, level_required=level)
                self.add(f"{one.index}:{points}", row)
                points += 1


def _bonus(one: GameClass, level: int) -> float:
    scaling = one.family_scaling
    assert scaling is not None
    return scaling.at(max(0, round(level - one.account_bonus_level)))
