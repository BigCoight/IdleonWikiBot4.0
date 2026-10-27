"""The cases brought to the Justice monument."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.monuments.justice_case import JusticeCase
from idleonwikibot.overrides.constants import bot_parameter, column
from idleonwikibot.overrides.constants.world_5.the_caverns import JUSTICE_CASE_FIELDS
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, at, entries

#: The cases, and the names of the people who bring them.
CASES, NPCS = section_indexes("HolesInfo", "JusticeCases", "Justice_EnemyName")

#: A case's six ``|``-separated fields.
NPC = column(0)
TEXT = column(1)
APPROVE = column(2)
REJECT = column(3)
SCALED = bot_parameter(4, why="a bound, step or probe of the bot's own search, not a value of the game")
CHECK = column(5)


class JusticeCaseRepo(Repository[JusticeCase]):
    """`HolesInfo[62]` with the names of `[63]`, keyed by the case's position.

    A case of any other width than six fields is reported and left out: the
    game reads each field by its position, so a short one would move every
    later field into its neighbour's place.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = entries(self, CASES, NPCS)
        if found is None:
            return
        cases, npcs = found
        for index, raw in enumerate(cases):
            fields = str(raw).split("|")
            if len(fields) != JUSTICE_CASE_FIELDS:
                self.version.problem(
                    f"HolesInfo[{CASES}][{index}] has {len(fields)} fields, not "
                    f"{JUSTICE_CASE_FIELDS}"
                )
                continue
            try:
                npc = int(fields[NPC])
                case = JusticeCase(
                    index=index,
                    npc_index=npc,
                    npc=at(npcs, npc),
                    text=fields[TEXT],
                    approve_effects=fields[APPROVE],
                    reject_effects=fields[REJECT],
                    scaled_currencies=fields[SCALED],
                    approve_check=fields[CHECK],
                )
            except ValueError as error:
                self.version.problem(f"HolesInfo[{CASES}][{index}]: {error}")
                continue
            self.add(str(index), case)
