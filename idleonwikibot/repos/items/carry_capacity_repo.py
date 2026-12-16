"""The carry-capacity bags and what each holds."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.items.carry_capacity_bag import CarryCapacityBag
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class CarryCapacityRepo(Repository[CarryCapacityBag]):
    """`CarryCapItemNames`, keyed by the bag's position.

    Keyed by the index rather than by what the bag carries: two bags list the
    same pair of item kinds, so keying on the contents would lose one of them.
    """

    bags = Section(Texts, "CarryCapItemNames")
    place = Place("Items", plumbing=True)

    def build(self) -> None:
        for index, carries in self.bags.items():
            self.add(str(index), CarryCapacityBag(index=index, carries=carries.values))
