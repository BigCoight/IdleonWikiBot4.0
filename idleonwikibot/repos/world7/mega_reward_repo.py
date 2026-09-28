"""The Megafeathers and Megafish, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.mega_reward import MegaReward
from idleonwikibot.repos.base import Repository

#: The record the facts pass writes the rewards under.
FACT = "mega_rewards"


class MegaRewardRepo(Repository[MegaReward]):
    """`_customblocks` ``mega_rewards``: Orion's Megafeathers, then Poppy's Megafish.

    Keyed ``<owner>:<index>``. The screen holds the lists in its own code, so a
    build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Megafeathers and Megafish were not read")
            return
        for owner, screen in found.items():
            names, descriptions = screen["names"], screen["descriptions"]
            repeat = screen.get("repeat") or {}
            for index, (word, description) in enumerate(zip(names, descriptions, strict=True)):
                last = index == len(names) - 1
                self.add(
                    f"{owner}:{index}",
                    MegaReward(
                        owner=owner,
                        index=index,
                        name=f"{word}_{screen['kind']}",
                        description=description,
                        repeat_first=repeat.get("first") if last else None,
                        repeat_step=repeat.get("step") if last else None,
                    ),
                )
