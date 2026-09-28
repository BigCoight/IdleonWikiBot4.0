"""Alchemy's code-held rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world2.alchemy_rules import (
    AlchemyRules,
    LevelUpGift,
    ShopReward,
)
from idleonwikibot.repos.base import Repository

#: The one row of the one-row repositories.
ONLY = "alchemy"


class AlchemyRulesRepo(Repository[AlchemyRules]):
    """`_customblocks` ``alchemy_rules``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/2"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get("alchemy_rules")
        if found is None:
            self.version.problem("alchemy_rules is not in _customblocks; the bubble requirements were not read")
            return
        self.add(ONLY, AlchemyRules(**found))


class ShopRewardRepo(Repository[ShopReward]):
    """`_customblocks` ``alchemy_shop_rewards``: one row per purchase that gives an item, by its index."""

    sections = ("_customblocks",)
    category = "Worlds/2"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get("alchemy_shop_rewards")
        if found is None:
            self.version.problem("alchemy_shop_rewards is not in _customblocks; the shop's rewards were not read")
            return
        for index, reward in sorted(found["purchases"].items(), key=lambda pair: int(pair[0])):
            self.add(index, ShopReward(index=int(index), **reward))


class LevelUpGiftRepo(Repository[LevelUpGift]):
    """`_customblocks` ``level_up_gift``: one row."""

    sections = ("_customblocks",)
    category = "Worlds/2"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get("level_up_gift")
        if found is None:
            self.version.problem("level_up_gift is not in _customblocks; the gift's drops were not read")
            return
        self.add(ONLY, LevelUpGift(**found))
