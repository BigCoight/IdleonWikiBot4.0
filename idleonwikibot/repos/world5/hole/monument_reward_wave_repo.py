"""The first wave each monument reward can be offered at, from the reward rolls."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.monument_reward_wave import MonumentRewardWave
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "monument_reward_waves"


class MonumentRewardWaveRepo(Repository[MonumentRewardWave]):
    """``_customblocks.monument_reward_waves``, keyed ``monument:position`` like `MonumentRewardRepo`."""

    sections = (FACTS,)
    category = "Worlds/5/Hole"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for monument, waves in found.items():
            for position, wave in enumerate(waves):
                key = f"{monument}:{position}"
                self.add(key, MonumentRewardWave(monument=int(monument), position=position, wave=wave))
