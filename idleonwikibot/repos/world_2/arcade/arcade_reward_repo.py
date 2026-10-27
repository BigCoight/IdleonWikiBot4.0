"""The arcade's reward tables."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world_2.arcade.arcade_reward import ArcadeReward
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ArcadeRewardRepo(Repository[ArcadeReward]):
    """`ArcadeRewardPossibilities`, keyed by tier and reward.

    One list per tier, each holding that tier's rewards as three-value rows.
    Keyed by the pair because a reward id appears in several tiers at different
    chances -- ``a7`` is in five of the seven -- and keying on the id alone
    would keep one of them.
    """

    sections = ("ArcadeRewardPossibilities",)
    place = Place("Arcade")

    def build(self) -> None:
        tiers: Any = self.section()
        if not isinstance(tiers, list):
            self.version.problem(
                f"ArcadeRewardPossibilities is a {type(tiers).__name__}, not the "
                f"one list per tier this repository reads"
            )
            return
        for tier, rewards in enumerate(tiers):
            for index, raw in enumerate(rewards):
                try:
                    reward = ArcadeReward.from_row(raw, tier=tier)
                except ValueError as error:
                    self.version.problem(
                        f"ArcadeRewardPossibilities[{tier}][{index}]: {error}"
                    )
                    continue
                self.add(f"{tier}:{reward.id}", reward)
