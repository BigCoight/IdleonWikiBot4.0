"""The items a shop purchase counts toward a task, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.items.vendors.shop_task_purchases import SHOP_TASK_PURCHASES
from idleonwikibot.models.items.vendors.shop_task_purchase import ShopTaskPurchase
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ShopTaskPurchaseFacts(Repository[ShopTaskPurchase]):
    """The ``shop_task_purchases`` code fact, keyed by ``world:task``.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Vendors")

    def build(self) -> None:
        fact = self.fact(SHOP_TASK_PURCHASES)
        if fact is None:
            return
        for one in fact.purchases:
            row = ShopTaskPurchase(item=str(one["item"]), world=int(one["world"]), task=int(one["task"]))
            self.add(f"{row.world}:{row.task}", row)
