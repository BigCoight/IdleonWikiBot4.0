"""The first wave each monument reward can be offered at, from the reward rolls."""

from __future__ import annotations

from idleonwikibot.facts.world5.hole.monument_reward_waves import MONUMENT_REWARD_WAVES
from idleonwikibot.models.world5.hole.monument_reward_wave import MonumentRewardWave
from idleonwikibot.repos.base import Repository

FACT = "monument_reward_waves"


class MonumentRewardWaveRepo(Repository[MonumentRewardWave]):
    """``_customblocks.monument_reward_waves``, keyed ``monument:position`` like `MonumentRewardRepo`."""
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = self.fact(MONUMENT_REWARD_WAVES)
        if found is None:
            return
        for monument, waves in found.root.items():
            for position, wave in enumerate(waves):
                key = f"{monument}:{position}"
                self.add(key, MonumentRewardWave(monument=int(monument), position=position, wave=wave))
