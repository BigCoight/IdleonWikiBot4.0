"""The Jelly page's join: each term of the slot purchases allowed, by the name of what it reads.

Built for the build being sent, never exported; a View's row sits with it.
"""

from __future__ import annotations

from idleonwikibot.models.world_7.jelly_operation.jelly_slot_purchase import (
    JellySlotPurchase,
)
from idleonwikibot.models.world_7.jelly_operation.jelly_slot_source import (
    JellySlotSource,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_obstruction_repo import (
    JellyObstructionRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_slot_purchase_repo import (
    JellySlotPurchaseRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_repo import (
    JellyUpgradeRepo,
)
from idleonwikibot.repos.world_7.legend_talents.legend_talent_repo import (
    LegendTalentRepo,
)


class JellySlotSourceView(View[JellySlotSource]):
    """`JellySlotPurchaseRepo`'s terms joined by index with `JellyUpgradeRepo` (its row),
    `JellyObstructionRepo` (its place), `LegendTalentRepo` (its position) and
    `EventShopUpgradeRepo` (its index). **A term naming a row the build lacks, or of a
    kind this view does not join, is a problem** and is left out."""

    place = Place("Jelly Operation")

    purchases: JellySlotPurchaseRepo
    upgrades: JellyUpgradeRepo
    obstructions: JellyObstructionRepo
    talents: LegendTalentRepo
    shop: EventShopUpgradeRepo

    def build(self) -> None:
        for key, one in self.purchases.items():
            source = self._joined(one)
            if source is None:
                self.version.problem(f"JellySlotSourceView: {key} names no row of this build")
                continue
            self.add(key, source)

    def _joined(self, one: JellySlotPurchase) -> JellySlotSource | None:
        """The term with its name, and the amounts its source's own row holds."""
        at = int(one.reference) if one.reference.isdigit() else -1
        if one.kind == "upgrade":
            upgrades = self.upgrades.as_list
            if not 0 <= at < len(upgrades):
                return None
            upgrade = upgrades[at]
            if upgrade.max_level == 1:
                return JellySlotSource(kind=one.kind, title=str(upgrade.name), how="bought", each=upgrade.bonus_per_level)
            return JellySlotSource(kind=one.kind, title=str(upgrade.name), how="level", each=upgrade.bonus_per_level,
                                   cap=upgrade.bonus_per_level * upgrade.max_level)
        if one.kind == "obstruction":
            obstruction = self.obstructions.get(one.reference)
            if obstruction is None:
                return None
            return JellySlotSource(kind=one.kind, title=str(obstruction.name), how="removed",
                                   each=obstruction.bonus_amount)
        if one.kind == "legend talent":
            talent = next((row for row in self.talents.as_list if row.position == at), None)
            if talent is None:
                return None
            return JellySlotSource(kind=one.kind, title=str(talent.name), how="levels", per=one.per, cap=one.cap)
        if one.kind == "event shop":
            upgrade_bought = next((row for row in self.shop.as_list if row.index == at), None)
            if upgrade_bought is None:
                return None
            return JellySlotSource(kind=one.kind, title=str(upgrade_bought.name), how="bought", each=one.each)
        if one.kind == "bundle":
            return JellySlotSource(kind=one.kind, title=one.reference, how="owned",
                                   picture=f"{one.reference}.png")
        return None
