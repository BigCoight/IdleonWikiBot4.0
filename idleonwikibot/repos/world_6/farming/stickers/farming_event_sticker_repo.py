"""The event-shop stickers Farming's Sticker Depot shows and does not count."""

from __future__ import annotations

from idleonwikibot.facts.world_6.farming.stickers.sticker_depot import STICKER_DEPOT
from idleonwikibot.models.world_6.farming.stickers.farming_event_sticker import (
    FarmingEventSticker,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)


class FarmingEventStickerRepo(Repository[FarmingEventSticker]):
    """The ``sticker_depot`` code fact's event-shop stickers, keyed by the
    upgrade's event-shop index, with the name and text `EventShopUpgradeRepo`
    holds for that index. In the order the depot draws them.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Farming", "Stickers")

    shop: EventShopUpgradeRepo

    def build(self) -> None:
        found = self.fact(STICKER_DEPOT)
        if found is None:
            return
        upgrades = {int(one.index): one for one in self.shop.as_list}
        for one in found.event_stickers:
            index = int(one.event_shop)
            upgrade = upgrades.get(index)
            if upgrade is None:
                self.version.problem(f"{STICKER_DEPOT.name}: the event shop has no upgrade {index}")
                continue
            self.add(str(index), FarmingEventSticker(
                event_shop=index, name=upgrade.name, description=upgrade.description,
                sprite=str(one.sprite),
            ))
