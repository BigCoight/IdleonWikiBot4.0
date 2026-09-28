"""How a Sneak Mastery rank rescales the sneaking floors' figures."""

from __future__ import annotations

from idleonwikibot.models.world6.sneaking_mastery_scaling import SneakingMasteryScaling
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.world6.sneaking_floor_repo import COINS, DETECTION, DOOR_HP, EXP

#: The record the facts pass writes the rule under.
FACT = "sneaking_mastery_scaling"

#: `SneakingFloor`'s name for each list `SneakingFloorRepo` reads.
FIGURES = {DOOR_HP: "door_hp", DETECTION: "detection", COINS: "coins", EXP: "exp"}


class SneakingMasteryScalingRepo(Repository[SneakingMasteryScaling]):
    """`_customblocks.sneaking_mastery_scaling`, keyed by the list's `NinjaInfo` entry.

    A rescaled list `SneakingFloorRepo` does not read is reported and kept,
    with no figure name.
    """

    sections = (FACTS,)
    category = "Worlds/6"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        first = {
            one["list"]: one["value"]
            for one in found.get("first_floor") or []
            if one.get("entry") == 0
        }
        for one in found.get("lists") or []:
            index = one["list"]
            if index not in FIGURES:
                self.version.problem(
                    f"{FACT}: NinjaInfo[{index}] is rescaled, and no floor figure reads it"
                )
            try:
                row = SneakingMasteryScaling(
                    entry=index,
                    figure=FIGURES.get(index),
                    factor=one["factor"],
                    base=one["base"],
                    first_floor=first.get(index),
                )
            except (ValueError, KeyError) as error:
                self.version.problem(f"{FACT} NinjaInfo[{index}]: {error}")
                continue
            self.add(str(index), row)
