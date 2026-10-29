"""The Jelly Operator's obstructions."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.jelly_operation.jelly_obstruction import (
    JellyObstruction,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Research` describing the obstructions, one value each,
#: indexed by the place in the fight order.
NAMES, BONUSES, AMOUNTS = section_indexes(
    "Research", "JellyObstructionNames", "JellyObstructionBonuses", "RoG_BonusQTY"
)
ENTRIES = (NAMES, BONUSES, AMOUNTS)


class JellyObstructionRepo(Repository[JellyObstruction]):
    """`Research[45..47]`, keyed by the obstruction's place in the fight order.

    **Lists out of step would pair an obstruction with another's bonus**, so
    lists of different lengths are reported and only the places all three
    reach are read.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Jelly Operation")

    def build(self) -> None:
        section = values_by_position(self.research_lists)
        if len(section) <= max(ENTRIES):
            self.version.problem(
                f"Research has {len(section)} entries; the Jelly obstructions are at {ENTRIES}"
            )
            return
        lengths = [len(section[entry]) for entry in ENTRIES]
        reach = min(lengths)
        if len(set(lengths)) > 1:
            self.version.problem(
                f"Research entries {ENTRIES} hold {lengths} values; only the first {reach} are read together"
            )
        for position in range(reach):
            try:
                one = JellyObstruction(
                    position=position,
                    name=section[NAMES][position],
                    bonus=section[BONUSES][position],
                    bonus_amount=number_of(section[AMOUNTS][position]),
                )
            except ValueError as error:
                self.version.problem(f"Research[{NAMES}] position {position}: {error}")
                continue
            self.add(str(position), one)
