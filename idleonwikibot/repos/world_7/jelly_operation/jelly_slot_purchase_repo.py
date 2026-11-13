"""What lets the player buy a plot of Jelly Operation slots."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.jelly_slots import JELLY_SLOTS
from idleonwikibot.models.world_7.jelly_operation.jelly_slot_purchase import (
    JellySlotPurchase,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The prefix the game puts on a bundle's code in its ownership check.
OWNED = "Have_"


class JellySlotPurchaseRepo(Repository[JellySlotPurchase]):
    """Each term of ``SlotPurchasesLeft`` (``jelly_slots``), in the order the game adds them.

    A build whose code lacks a term holds no row for it.
    """

    place = Place("Jelly Operation")

    def build(self) -> None:
        record = self.fact(JELLY_SLOTS)
        if record is None:
            return
        for row in record.allowance_upgrades:
            self.add(
                f"upgrade {row}", JellySlotPurchase(kind="upgrade", reference=str(row))
            )
        obstruction = str(record.allowance_obstruction)
        self.add(
            f"obstruction {obstruction}",
            JellySlotPurchase(kind="obstruction", reference=obstruction),
        )
        bundle = record.allowance_item.removeprefix(OWNED)
        self.add(f"bundle {bundle}", JellySlotPurchase(kind="bundle", reference=bundle))
        if record.spelunk_index is not None:
            talent = JellySlotPurchase(
                kind="legend talent",
                reference=str(record.spelunk_index),
                per=record.spelunk_per,
                cap=record.spelunk_cap,
            )
            self.add(f"legend talent {record.spelunk_index}", talent)
        if record.shop_item is not None:
            upgrade = JellySlotPurchase(
                kind="event shop", reference=str(record.shop_item), each=record.shop_each
            )
            self.add(f"event shop {record.shop_item}", upgrade)
