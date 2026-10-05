"""The divinity gods."""

from __future__ import annotations

from idleonwikibot.models.common.level_curve import LevelCurve
from idleonwikibot.models.world5.divinity_god import DivinityGod
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact


class DivinityGodRepo(Repository[DivinityGod]):
    """`GodsInfo`, keyed by the god's name.

    **Every row is read as it stands and the `bonusIndex` pointer is kept.**
    Following it into another row and copying that row's major bonus, passive
    bonus and passive maximum over the god's own publishes three fields from
    somewhere else with no record of where. What the god grants is set beside
    them instead (``grantedMajor``, ``grantedPassive``, ``grantedPassiveMax``
    and the passive's curve), from row ``bonusIndex``, as the game reads it.
    The blessing's currency and most level are the ``divinity_blessings`` code
    fact's.
    """

    sections = ("GodsInfo", FACTS)
    category = "Worlds/5"

    def build(self) -> None:
        rows = self.section("GodsInfo")
        for index, row in enumerate(rows):
            try:
                god = DivinityGod.from_row(row)
            except ValueError as error:
                self.version.problem(f"GodsInfo row {index}: {error}")
                continue
            if not 0 <= god.bonus_index < len(rows):
                self.version.problem(
                    f"GodsInfo[{index}] ({god.name}) points its bonus text at "
                    f"row {god.bonus_index}, which the section has not got"
                )
            self.add(str(god.name), god)
        gods = self.as_list
        blessings = code_fact(self, "divinity_blessings") or {}
        for index, god in enumerate(gods):
            if blessings:
                god.blessing_currency = blessings["currencies"].get(str(index), blessings["otherwise"])
                god.blessing_max_level = blessings["maxLevel"]
            if 0 <= god.bonus_index < len(gods):
                granted = gods[god.bonus_index]
                god.granted_major = granted.major_bonus
                god.granted_passive = granted.passive_bonus
                god.granted_passive_max = granted.passive_max
                god.passive_curve = LevelCurve.decayed(granted.passive_max, DivinityGod.PASSIVE_HALF)
