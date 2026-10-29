"""Alchemy's code-held rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_2.alchemy.alchemy_shop_rewards import ALCHEMY_SHOP_REWARDS
from idleonwikibot.models.world_2.alchemy.alchemy_rules import (
    AlchemyShopReward,
    AlchemyShopStep,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class AlchemyShopRewardFacts(Repository[AlchemyShopReward]):
    """What each Liquid Shop purchase gives, from ``_customEvent_AlchShopPurchase``:
    one row per purchase that gives an item, keyed by its index in
    ``AlchemyDescription[5]``, from the ``alchemy_shop_rewards`` code fact.

    A fixed purchase names its item and quantity; a random one is a chain of
    ``steps`` on one roll, each giving its items alike below its threshold
    (``AlchemyShopReward.odds``). A purchase that raises a bonus and gives no
    item has no row.
    """

    place = Place("Alchemy")

    def build(self) -> None:
        found = self.fact(ALCHEMY_SHOP_REWARDS)
        if found is None:
            return
        for index, reward in sorted(found.purchases.items(), key=lambda pair: int(pair[0])):
            self.add(index, AlchemyShopReward(
                steps=AlchemyShopStep.from_records_or_none(reward.steps),
                item=reward.item,
                quantity=reward.quantity,
                index=int(index),
            ))
