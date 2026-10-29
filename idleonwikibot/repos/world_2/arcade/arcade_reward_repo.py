"""The arcade's reward tables."""

from __future__ import annotations

from idleonwikibot.models.world_2.arcade.arcade_reward import ArcadeReward
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place


class ArcadeRewardRepo(Repository[ArcadeReward]):
    """`ArcadeRewardPossibilities`, keyed by tier and reward.

    One list per tier, each holding that tier's rewards as three-value rows.
    Keyed by the pair because a reward id appears in several tiers at different
    chances -- ``a7`` is in five of the seven -- and keying on the id alone
    would keep one of them.
    """

    tiers = GroupedSection(ArcadeReward, "ArcadeRewardPossibilities", group="tier")
    place = Place("Arcade")

    def build(self) -> None:
        for tier in self.tiers:
            for reward in tier.rows.values():
                self.add(f"{tier.position}:{reward.id}", reward)

