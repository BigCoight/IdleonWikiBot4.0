"""The Luminous Menagerie's missions."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.luminous_menagerie.menagerie import MenagerieMission
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Research` describing the missions, one value each, by the
#: mission's place in the game's order.
TEXTS, STEPS, BASES, UNITS = section_indexes(
    "Research",
    "MenagerieMissionTexts",
    "MenagerieMissionSteps",
    "MenagerieMissionBases",
    "MenagerieMissionUnits",
)
ENTRIES = (TEXTS, STEPS, BASES, UNITS)


class MenagerieMissionRepo(Repository[MenagerieMission]):
    """`Research[52..55]`, keyed by the mission's place in the game's order.

    A build before the Menagerie holds none of these entries and has no
    missions. Lists of different lengths are reported, and only the places
    all four reach are read.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Luminous Menagerie")

    def build(self) -> None:
        section = values_by_position(self.research_lists)
        if len(section) <= TEXTS:
            return
        if len(section) <= max(ENTRIES):
            self.version.problem(
                f"Research has {len(section)} entries; the Menagerie missions are at {ENTRIES}"
            )
            return
        lengths = [len(section[entry]) for entry in ENTRIES]
        reach = min(lengths)
        if len(set(lengths)) > 1:
            self.version.problem(
                f"Research entries {ENTRIES} hold {lengths} values; only the first {reach} are read"
            )
        for position in range(reach):
            try:
                one = MenagerieMission(
                    position=position,
                    text=section[TEXTS][position],
                    step=number_of(section[STEPS][position]),
                    base=number_of(section[BASES][position]),
                    unit=section[UNITS][position],
                )
            except ValueError as error:
                self.version.problem(f"Research[{TEXTS}] position {position}: {error}")
                continue
            self.add(str(position), one)
