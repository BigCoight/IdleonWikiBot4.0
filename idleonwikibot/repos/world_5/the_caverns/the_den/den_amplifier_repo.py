"""The Dawg Den's amplifiers."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.the_den.den_amplifier import DenAmplifier
from idleonwikibot.overrides.constants.world_5.the_caverns import PAIR
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: Name and description, two entries per amplifier.
AMPLIFIERS = section_index("HolesInfo", "DenAmplifiers")


class DenAmplifierRepo(Repository[DenAmplifier]):
    """`HolesInfo[28]`, read two entries at a time, keyed by the pair's position.

    An odd trailing entry is reported rather than paired with nothing: a list
    that no longer pairs would put every name against its neighbour's text.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "The Den")

    def build(self) -> None:
        found = entries(self, AMPLIFIERS)
        if found is None:
            return
        flat = found[0]
        if len(flat) % PAIR:
            self.version.problem(
                f"HolesInfo[{AMPLIFIERS}] holds {len(flat)} entries, which is not "
                f"a whole number of name-and-description pairs"
            )
        for index in range(len(flat) // PAIR):
            try:
                amplifier = DenAmplifier(
                    index=index,
                    name=flat[PAIR * index],
                    description=flat[PAIR * index + 1],
                )
            except ValueError as error:
                self.version.problem(f"HolesInfo[{AMPLIFIERS}] pair {index}: {error}")
                continue
            self.add(str(index), amplifier)
