"""Each Arcade bucket's rewards, in the order its code draws them, with what each hands out."""

from __future__ import annotations

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.world_2.arcade.arcade_bucket import (
    ArcadeBucket,
    ArcadeBucketReward,
    ArcadeGrantShare,
)
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import panel_agrees
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.world_2.arcade.arcade_reward import ArcadeReward


class ArcadeBucketRepo(Repository[ArcadeBucket]):
    """Each bucket's rewards, keyed by tier, each with what it hands out (`ArcadeGrantFacts`): its
    items, each with its share where the code picks one of several, and the other kinds of grant."""

    place = Place("Arcade")

    draws: ArcadeReward
    grants: ArcadeGrantFacts

    def build(self) -> None:
        tiers: dict[int, list[ArcadeBucketReward]] = {}
        names: dict[int, str | None] = {}
        for one in self.draws.as_list:
            tiers.setdefault(one.tier, []).append(self._reward(one.reward, one.amount, one.chance, one.listed))
            names[one.tier] = one.bucket
        for tier, rewards in sorted(tiers.items()):
            self.add(str(tier), ArcadeBucket(tier=tier, name=names[tier], rewards=rewards))

    def _reward(self, reward: str, amount: str | None, chance: float, listed: float | None) -> ArcadeBucketReward:
        grant = self.grants.get(reward)
        drawn = ArcadeBucketReward(id=reward, picture=picture_number(reward), amount=amount, chance=chance,
                                   listed=listed, panel_agrees=panel_agrees(chance, listed))
        if grant is None:
            return drawn
        shares = [ArcadeGrantShare(item=ItemId(one.item), count=one.qty, share=share)
                  for one, share in zip(grant.items, grant.shares(chance), strict=True)]
        return ArcadeBucketReward(
            id=reward, picture=picture_number(reward), amount=amount, chance=chance, listed=listed,
            panel_agrees=drawn.panel_agrees, items=shares, slots=grant.slots, currencies=grant.currencies,
            gems=grant.gems, money=grant.money, placed=grant.placed, portal=grant.portal,
        )
