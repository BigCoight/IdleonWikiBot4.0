"""The event-shop stickers Farming's Sticker Depot shows and does not count."""

from __future__ import annotations

from idleonwikibot.models.world6.farming_event_sticker import FarmingEventSticker
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo

#: What the record is filed under inside the section.
FACT = "sticker_depot"


class FarmingEventStickerRepo(Repository[FarmingEventSticker]):
    """The ``sticker_depot`` code fact's event-shop stickers, keyed by the
    upgrade's event-shop index, with the name and text `EventShopUpgradeRepo`
    holds for that index. In the order the depot draws them.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/6"

    shop: EventShopUpgradeRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        upgrades = {int(one.index): one for one in self.shop.as_list}
        for one in found["event_stickers"]:
            index = int(one["event_shop"])
            upgrade = upgrades.get(index)
            if upgrade is None:
                self.version.problem(f"{FACT}: the event shop has no upgrade {index}")
                continue
            self.add(str(index), FarmingEventSticker(
                event_shop=index, name=upgrade.name, description=upgrade.description,
                sprite=str(one["sprite"]),
            ))
