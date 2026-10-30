"""The Bell's improvement methods."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import number_of
from idleonwikibot.models.world_5.the_caverns.the_bell.bell_method import BellMethod
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The base costs (``BellCosts``), the texts, and the multipliers
#: (``BellMethodsQTY``), by position.
BASE_COSTS, TEXTS, MULTIPLIERS = section_indexes("HolesInfo", "BellCosts", "BellMethodTexts", "BellMethodsQTY")


class BellMethodRepo(Repository[BellMethod]):
    """`HolesInfo[60]` with `[42]` and `[61]`, keyed by the method's position.

    The texts fix the rows; `HolesInfo[42]` runs on past them with values no
    rule reads, which are not rows. A method another list does not reach is
    reported and left out.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "The Bell")

    def build(self) -> None:
        found = entries(self, BASE_COSTS, TEXTS, MULTIPLIERS)
        if found is None:
            return
        costs, texts, multipliers = found
        for index, text in enumerate(texts):
            try:
                method = BellMethod(
                    index=index,
                    description=text,
                    base_cost=number_of(costs[index]),
                    building_multiplier=number_of(multipliers[index]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"HolesInfo[{TEXTS}][{index}]: {error}")
                continue
            self.add(str(index), method)
