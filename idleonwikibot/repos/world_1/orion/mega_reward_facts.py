"""The Megafeathers and Megafish, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_1.orion.mega_rewards import MEGA_REWARDS
from idleonwikibot.models.world_1.orion.mega_reward import MegaReward
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class MegaRewardFacts(Repository[MegaReward]):
    """`_customblocks` ``mega_rewards``: Orion's Megafeathers, then Poppy's Megafish.

    Keyed ``<owner>:<index>``. The screen holds the lists in its own code, so a
    build extracted before the fact existed holds nothing here.
    """

    place = Place("Orion")

    def build(self) -> None:
        found = self.fact(MEGA_REWARDS)
        if found is None:
            return
        for owner, screen in found.root.items():
            names, descriptions = screen.names, screen.descriptions
            repeat = screen.repeat
            for index, (word, description) in enumerate(zip(names, descriptions, strict=True)):
                last = index == len(names) - 1
                self.add(
                    f"{owner}:{index}",
                    MegaReward(
                        owner=owner,
                        index=index,
                        name=f"{word}_{screen.kind}",
                        description=description,
                        repeat_first=repeat.first if last and repeat else None,
                        repeat_step=repeat.step if last and repeat else None,
                    ),
                )
