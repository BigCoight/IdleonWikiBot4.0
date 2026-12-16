"""The Jade Emporium's display order."""

from __future__ import annotations

from idleonwikibot.facts.world_6.sneaking.jade_emporium.jade_emporium_prices import (
    JADE_EMPORIUM_PRICES,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.sneaking.jade_emporium.jade_emporium_slot import (
    JadeEmporiumSlot,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade_repo import (
    JadeEmporiumUpgradeRepo,
)

#: The entry of `NinjaInfo` holding the order, one `JadeUpg` row number a place.
ORDER = section_index("NinjaInfo", "JadeEmporiumOrderOrder")


class JadeEmporiumOrderRepo(Repository[JadeEmporiumSlot]):
    """`NinjaInfo[24]`, keyed by position.

    Each row number is named through `JadeEmporiumUpgradeRepo`'s ordered view. A
    placeholder row is kept unnamed; a number past the end of ``JadeUpg`` is
    reported and kept, unnamed.
    """

    # The prices are read with `code_fact`, not declared: a build extracted
    # before the facts pass still has the order, and its prices are None.
    sections = ("NinjaInfo",)
    order = Section(Texts, "NinjaInfo", entry=ORDER, one=True, optional=True)
    place = Place("Sneaking", "Jade Emporium")
    facts_optional = True

    upgrades: JadeEmporiumUpgradeRepo

    def build(self) -> None:
        order = self.order
        if order is None:
            self.version.problem(f"NinjaInfo has no entry {ORDER}")
            return
        rows = self.upgrades.as_list
        found = self.fact(JADE_EMPORIUM_PRICES)
        prices = list(found.prices or []) if found is not None else []
        for position, number in enumerate(order.values):
            index = int(number)
            name = None
            if index >= len(rows):
                self.version.problem(
                    f"NinjaInfo[{ORDER}] names JadeUpg row {index}, which JadeUpg has not got"
                )
            elif not self.upgrades.is_placeholder(str(rows[index].name), rows[index]):
                name = getattr(rows[index].name, "raw", rows[index].name)
            try:
                slot = JadeEmporiumSlot(
                    position=position,
                    upgrade_index=index,
                    upgrade=name,
                    price=prices[position] if position < len(prices) else None,
                )
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{ORDER}] place {position}: {error}")
                continue
            self.add(str(position), slot)
