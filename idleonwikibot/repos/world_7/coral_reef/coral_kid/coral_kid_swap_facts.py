"""The Coral Kid upgrades whose text changes for a companion's owner, from the screen's code."""

from __future__ import annotations

from idleonwikibot.facts.world_7.coral_reef.coral_kid.coral_kid_swaps import (
    CORAL_KID_SWAPS,
)
from idleonwikibot.models.world_7.coral_reef.coral_kid.coral_kid_swap import CoralKidSwap
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CoralKidSwapFacts(Repository[CoralKidSwap]):
    """The ``coral_kid_swaps`` code fact, keyed by the upgrade's index.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Coral Reef", "Coral Kid")

    def build(self) -> None:
        found = self.fact(CORAL_KID_SWAPS)
        if found is None:
            return
        for one in found.swaps:
            swap = CoralKidSwap(upgrade=int(str(one["upgrade"])), companion=int(str(one["companion"])),
                                phrase=str(one["phrase"]), replacement=str(one["replacement"]))
            self.add(str(swap.upgrade), swap)
