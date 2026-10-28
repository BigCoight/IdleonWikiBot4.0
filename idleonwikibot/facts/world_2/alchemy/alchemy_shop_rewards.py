"""What each Liquid Shop purchase gives, from the game's purchase event.

The shop's rows (``AlchemyDescription[5]``) hold each purchase's name, text and
cost, not what it gives. That is the ``_customEvent_AlchShopPurchase`` method,
one branch per purchase on its index::

    "0"==this._TRIGGERtext ? (this._DummyNumber3=c.randomFloat(),
        this._DTreward = .18>R ? "ObolBronze0" : ... : .83>R||.91>R ? "ObolBronzeChoppin" : ... : "ObolBronzeDamage", ...)
    : "2"==this._TRIGGERtext ? (this._DTreward=""+k._customBlock_GiveItem("PureWater",1), ...)
    : ...

A random purchase is a threshold chain on one roll: each step gives what is
below its threshold (the largest of a step's ``||`` thresholds), and
``"ObolGold"+c.randomInt(0,3)`` is one of ObolGold0 to ObolGold3 alike. A fixed
purchase names its item and quantity; a quantity the code computes is None. A
purchase that gives no item (a bonus it raises) has no entry.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.world_2.alchemy.purchases_reader import Purchases
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Step(Model):
    """One of ``Purchase.steps``."""

    below: float | None
    items: list[str]


class Purchase(Model):
    """One value of ``AlchemyShopRewardsRecord.purchases``, by its key."""

    steps: list[Step] | None = None
    item: str | None = None
    quantity: float | None = None


class AlchemyShopRewardsRecord(Model):
    """The ``alchemy_shop_rewards`` record."""

    purchases: dict[str, Purchase]


ALCHEMY_SHOP_REWARDS = Fact(
    name="alchemy_shop_rewards",
    at=WHOLE_FILE,
    about="what each Liquid Shop purchase gives, and the odds of a random one",
    read=Purchases(
        method="_customEvent_AlchShopPurchase", selector="this._TRIGGERtext",
        reward="this._DTreward", give="k._customBlock_GiveItem",
    ),
    gives=AlchemyShopRewardsRecord,
    place=Place("Alchemy"),
)
