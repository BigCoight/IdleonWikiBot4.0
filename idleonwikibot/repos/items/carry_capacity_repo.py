"""The carry-capacity bags and what each holds."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.items.carry_capacity_bag import CarryCapacityBag
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CarryCapacityRepo(Repository[CarryCapacityBag]):
    """`CarryCapItemNames`, keyed by the bag's position.

    Keyed by the index rather than by what the bag carries: two bags list the
    same pair of item kinds, so keying on the contents would lose one of them.
    """

    sections = ("CarryCapItemNames",)
    place = Place("Items")

    def build(self) -> None:
        bags: Any = self.section()
        if not isinstance(bags, list):
            self.version.problem(
                f"CarryCapItemNames is a {type(bags).__name__}, not the one list "
                f"per bag this repository reads"
            )
            return
        for index, carries in enumerate(bags):
            if not isinstance(carries, list):
                self.version.problem(
                    f"CarryCapItemNames[{index}] is a {type(carries).__name__}, "
                    f"not a list of item kinds"
                )
                continue
            self.add(
                str(index),
                CarryCapacityBag(index=index, carries=[str(one) for one in carries]),
            )
