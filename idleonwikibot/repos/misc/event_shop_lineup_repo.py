"""The event shop's lineup."""

from __future__ import annotations

from idleonwikibot.models.misc.event_shop_lineup_slot import EventShopLineupSlot
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo

#: The record the facts pass writes the event screen under.
FACT = "event_screen"


class EventShopLineupRepo(Repository[EventShopLineupSlot]):
    """`_customblocks.event_screen`'s lineup, keyed by position.

    Each upgrade number is named through `EventShopUpgradeRepo`; a number it does
    not hold is reported and kept, unnamed.
    """

    sections = (FACTS,)
    category = "Events"

    upgrades: EventShopUpgradeRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        names = {int(one.index): getattr(one.name, "raw", one.name) for one in self.upgrades.as_list}
        for position, number in enumerate(found.get("lineup") or []):
            name = names.get(int(number))
            if name is None:
                self.version.problem(f"{FACT}: the lineup names upgrade {number}, which NinjaInfo[39] has not got")
            try:
                slot = EventShopLineupSlot(position=position, upgrade_index=number, upgrade=name)
            except ValueError as error:
                self.version.problem(f"{FACT} lineup {position}: {error}")
                continue
            self.add(str(position), slot)
