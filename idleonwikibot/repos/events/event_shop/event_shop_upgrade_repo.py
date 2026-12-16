"""The event shop's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, whole_of
from idleonwikibot.models.events.event_shop.event_shop_upgrade import EventShopUpgrade
from idleonwikibot.overrides.constants.events.event_shop import WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The entry of `NinjaInfo` holding the upgrades, two values to an upgrade.
UPGRADES = section_index("NinjaInfo", "EventShopUpgradeUpgrades")

#: What the game writes between an upgrade's name and its description.
SEPARATOR = "_@_"


class EventShopUpgradeRepo(Repository[EventShopUpgrade]):
    """`NinjaInfo[39]`, cut into pairs and keyed by the upgrade's name.

    **This is every upgrade the game knows, not what is on sale.** The lineup
    of a given event is a list in code; the prices are the ones this build
    charges.
    """

    sections = ("NinjaInfo",)
    upgrade_values = Section(Texts, "NinjaInfo", entry=UPGRADES, one=True, optional=True)
    place = Place("Event Shop")

    def build(self) -> None:
        held = self.upgrade_values
        if held is None:
            self.version.problem(f"NinjaInfo has no entry {UPGRADES}")
            return
        flat = held.values
        if len(flat) % WIDTH:
            self.version.problem(
                f"NinjaInfo[{UPGRADES}] holds {len(flat)} values, not a whole "
                f"number of name-and-price pairs"
            )
        for index in range(len(flat) // WIDTH):
            text, price = flat[WIDTH * index], flat[WIDTH * index + 1]
            name, found, description = str(text).partition(SEPARATOR)
            if not found:
                self.version.problem(
                    f"NinjaInfo[{UPGRADES}] upgrade {index} is {text!r}, with no "
                    f"{SEPARATOR!r} between name and description"
                )
                continue
            try:
                entry = EventShopUpgrade(
                    index=index, name=name, description=description, price=whole_of(price)
                )
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{UPGRADES}] upgrade {index}: {error}")
                continue
            self.add(str(entry.name), entry)
