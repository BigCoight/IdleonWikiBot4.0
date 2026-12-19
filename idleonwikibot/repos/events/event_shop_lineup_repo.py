"""The event shop's lineup."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.events.event_shop_rotation import (
    EVENT_SHOP_ROTATION,
    ROTATION,
    rotated_lineup,
)
from idleonwikibot.models.events.event_shop_lineup_slot import EventShopLineupSlot
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)


class EventShopLineupRepo(Repository[EventShopLineupSlot]):
    """`_customblocks.event_screen`'s lineup, keyed by position.

    Where the screen pushes what ``EventShop_Rotation`` returns, the lineup is that branch run in
    this build. Each upgrade number is named through `EventShopUpgradeRepo`; a number it does
    not hold is reported and kept, unnamed.
    """
    place = Place("Events")

    upgrades: EventShopUpgradeRepo

    def build(self) -> None:
        found = self.fact(EVENT_SCREEN)
        if found is None:
            return
        lineup = found.lineup
        if lineup is None and found.lineup_from is not None:
            lineup = self._rotated()
        names = {int(one.index): getattr(one.name, "raw", one.name) for one in self.upgrades.as_list}
        for position, number in enumerate(lineup or []):
            name = names.get(int(number))
            if name is None:
                self.version.problem(f"{EVENT_SCREEN.name}: the lineup names upgrade {number}, which NinjaInfo[39] has not got")
            try:
                slot = EventShopLineupSlot(position=position, upgrade_index=number, upgrade=name)
            except ValueError as error:
                self.version.problem(f"{EVENT_SCREEN.name} lineup {position}: {error}")
                continue
            self.add(str(position), slot)

    def _rotated(self) -> list[int] | None:
        """The lineup ``EventShop_Rotation`` returns in this build; None, with the problem recorded, where it cannot run."""
        rules = self.rules(EVENT_SHOP_ROTATION)
        if rules is None:
            return None
        try:
            return rotated_lineup(rules[ROTATION], environment(self))
        except (RuleRefused, ValueError) as error:
            self.version.problem(f"{EVENT_SHOP_ROTATION.name}: {error}")
            return None
