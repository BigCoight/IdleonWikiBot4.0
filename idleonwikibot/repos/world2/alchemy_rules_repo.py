"""Alchemy's code-held rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world2.alchemy_rules import (
    AlchemyLevelUpGift,
    AlchemyRules,
    AlchemyShopReward,
)
from idleonwikibot.repos.base import Repository

#: The one row of the one-row repositories.
ONLY = "alchemy"


class AlchemyRulesRepo(Repository[AlchemyRules]):
    """The cauldrons' bubble requirements and the vials' rules, which the game keeps
    in code: one row, ``alchemy``, from the ``alchemy_rules`` code fact.

    ``unlock_fixed`` are the bars the first bubbles of a cauldron need, and
    ``unlock_scale``, ``unlock_shift``, ``unlock_power`` and ``unlock_growth``
    the curve every later bubble needs (``AlchemyRules.requirement``).
    ``vial_liquid_per_level`` is the liquid a vial's upgrade takes per level it
    has, up to ``vial_max_level``; ``vial_dice`` is the roll a dropped item
    finds its vial on, against the vial's chance.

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


class AlchemyShopRewardRepo(Repository[AlchemyShopReward]):
    """What each Liquid Shop purchase gives, from ``_customEvent_AlchShopPurchase``:
    one row per purchase that gives an item, keyed by its index in
    ``AlchemyDescription[5]``, from the ``alchemy_shop_rewards`` code fact.

    A fixed purchase names its item and quantity; a random one is a chain of
    ``steps`` on one roll, each giving its items alike below its threshold
    (``AlchemyShopReward.odds``). A purchase that raises a bonus and gives no
    item has no row.
    """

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
            self.add(index, AlchemyShopReward(index=int(index), **reward))


class AlchemyLevelUpGiftRepo(Repository[AlchemyLevelUpGift]):
    """What the Level Up Gift bubble drops when a character or a skill levels up:
    one row, ``alchemy``, from the ``level_up_gift`` code fact.

    ``bands`` is the chain of thresholds on one roll: each band gives its items
    below its threshold, picked alike or by class level, may split further on
    the same roll, and names the conditions it needs (class level, skill level,
    the skill, a stamp not yet found, gifts given today).
    """

    sections = ("_customblocks",)
    category = "Worlds/2"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get("level_up_gift")
        if found is None:
            self.version.problem("level_up_gift is not in _customblocks; the gift's drops were not read")
            return
        self.add(ONLY, AlchemyLevelUpGift(**found))
