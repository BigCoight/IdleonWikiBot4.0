"""The divinity gods."""

from __future__ import annotations

from idleonwikibot.facts.world_5.divinity.divinity_blessing_scale import (
    DIVINITY_BLESSING_SCALE,
)
from idleonwikibot.facts.world_5.divinity.divinity_blessings import DIVINITY_BLESSINGS
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_5.divinity.divinity_god import DivinityGod
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DivinityGodRepo(Repository[DivinityGod]):
    """`GodsInfo`, keyed by the god's name.

    **Every row is read as it stands and the `bonusIndex` pointer is kept.**
    Following it into another row and copying that row's major bonus, passive
    bonus and passive maximum over the god's own publishes three fields from
    somewhere else with no record of where. What the god grants is set beside
    them instead (``grantedMajor``, ``grantedPassive``, ``grantedPassiveMax``
    and the passive's curve), from row ``bonusIndex``, as the game reads it.
    The blessing's currency and most level are the ``divinity_blessings`` code
    fact's; the bounds of the factor one god's blessing is scaled by are the
    ``divinity_blessing_scale`` fact's.
    """

    sections = ("GodsInfo",)
    place = Place("Divinity")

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
        blessings = self.fact(DIVINITY_BLESSINGS)
        scale = self.fact(DIVINITY_BLESSING_SCALE)
        for index, god in enumerate(gods):
            if scale is not None and scale.god == index:
                god.blessing_scale_low, god.blessing_scale_high = scale.low, scale.high
            if blessings:
                god.blessing_currency = blessings.currencies.get(str(index), blessings.otherwise)
                god.blessing_max_level = blessings.max_level
            if 0 <= god.bonus_index < len(gods):
                granted = gods[god.bonus_index]
                god.granted_major = granted.major_bonus
                god.granted_passive = granted.passive_bonus
                god.granted_passive_max = granted.passive_max
                god.passive_curve = LevelCurve.decayed(granted.passive_max, DivinityGod.PASSIVE_HALF)
