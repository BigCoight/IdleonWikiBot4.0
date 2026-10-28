"""How a Sneak Mastery rank rescales the sneaking floors' figures."""

from __future__ import annotations

from idleonwikibot.facts.world_6.sneaking.sneaking_mastery_scaling import (
    SNEAKING_MASTERY_SCALING,
)
from idleonwikibot.models.world_6.sneaking.sneaking_mastery_scaling import (
    SneakingMasteryScaling,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.sneaking.sneaking_floor_repo import (
    COINS,
    DETECTION,
    DOOR_HP,
    EXP,
)

#: `SneakingFloor`'s name for each list `SneakingFloorRepo` reads.
FIGURES = {DOOR_HP: "door_hp", DETECTION: "detection", COINS: "coins", EXP: "exp"}


class SneakingMasteryScalingFacts(Repository[SneakingMasteryScaling]):
    """`_customblocks.sneaking_mastery_scaling`, keyed by the list's `NinjaInfo` entry.

    A rescaled list `SneakingFloorRepo` does not read is reported and kept,
    with no figure name.
    """
    place = Place("Sneaking")

    def build(self) -> None:
        found = self.fact(SNEAKING_MASTERY_SCALING)
        if found is None:
            return
        first = {
            one.list_: one.value
            for one in found.first_floor or []
            if one.entry == 0
        }
        for one in found.lists or []:
            index = one.list_
            if index not in FIGURES:
                self.version.problem(
                    f"{SNEAKING_MASTERY_SCALING.name}: NinjaInfo[{index}] is rescaled, and no floor figure reads it"
                )
            try:
                row = SneakingMasteryScaling(
                    entry=index,
                    figure=FIGURES.get(index),
                    factor=one.factor,
                    base=one.base,
                    first_floor=first.get(index),
                )
            except (ValueError, KeyError) as error:
                self.version.problem(f"{SNEAKING_MASTERY_SCALING.name} NinjaInfo[{index}]: {error}")
                continue
            self.add(str(index), row)
