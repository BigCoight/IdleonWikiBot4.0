"""The first wave a monument reward can be offered at."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class MonumentRewardWave(Model):
    """Reward ``position`` of ``monument`` is first offered at ``wave``, from 1.

    `facts.world_5.the_caverns.monuments.monument_reward_waves`; the reward is `MonumentReward` at
    the same monument and position.
    """

    monument: Count
    position: Count
    wave: Count

    class Meta:
        match_on = "position"
        hide = ("position",)

    def render(self) -> str:
        return f"monument {self.monument} reward {self.position}: wave {self.wave}+"
