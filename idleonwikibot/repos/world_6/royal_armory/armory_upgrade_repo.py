"""The Armory's upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts.world_6.royal_armory.armory_fills import ARMORY_FILLS
from idleonwikibot.facts.world_6.royal_armory.royal_armory_reads import ROYAL_ARMORY_READS
from idleonwikibot.facts.world_7.spelunking.spelunking_shop.spelunking_shop_reads import (
    SPELUNKING_SHOP_READS,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.tiered_upgrade import ArmoryUpgrade, TieredUpgrade
from idleonwikibot.models._core.units import Percent
from idleonwikibot.repos._core.misc.upgrades.base import TieredUpgradeRepo
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The entry of `Research` holding the order the Armory's shelves draw
#: upgrades in. The developer's notes: `/43 - Royal Armory order of upgrades/`.
SHELF_ORDER = section_index("Research", "ArmoryUpgradeOrder")


class ArmoryUpgradeRepo(TieredUpgradeRepo):
    """`ArmoryUpg` and `Research[43]`, keyed by the upgrade's name.

    `ArmoryUpg` is a fourth table of the same ten columns as the other
    levelled-upgrade tables. `Research[43]` puts its upgrades on shelves: its
    *k*th entry is the upgrade on shelf *k*. It holds 69 of the 83 rows on 1.22;
    the other 14 are on no shelf and keep :attr:`ArmoryUpgrade.shelf` None.
    """

    armory_rows = Section(Texts, "ArmoryUpg")
    shop_upgrades = Section(Texts, "SpelunkUpg")
    shelf_order = Section(Texts, "Research", entry=SHELF_ORDER, one=True, optional=True)
    sections = ("ArmoryUpg", "Research", "SpelunkUpg")
    facts_optional = True
    columns_from = "ArmoryUpg"
    place = Place("Royal Armory")
    row_model: type[TieredUpgrade] = ArmoryUpgrade

    def build(self) -> None:
        self._reads = self.fact(ROYAL_ARMORY_READS)
        self._shop = self.fact(SPELUNKING_SHOP_READS)
        self._shelves = self._read_shelves()
        super().build()
        self._dollar_curves()

    def _dollar_curves(self) -> None:
        """Each row's ``$`` where the Armory screen fills it from the row's own
        level, from the constants the screen's code holds (`ArmoryFills`)."""
        fills = self.fact(ARMORY_FILLS)
        if fills is None:
            return
        rows = self.as_list
        per = {at: float(one.value) for at, one in enumerate(rows)}
        made: dict[int, LevelCurve | None] = {}
        # A rank-EXP unit's rate: `BarExpRate_Base`, one plus its bonus in hundredths.
        for low, high in fills.ranges:
            if low == fills.rank_exp_rows.first:
                for at in range(low, high + 1):
                    made[at] = LevelCurve.per_level(Percent.to_fraction(per[at]), 1)
        # The rows the screen fills by a rule of their own, which comes before a range.
        made.update(
            {
                # Purified maps: one plus the purify base and the level's bonus, in hundredths.
                1: LevelCurve.per_level(Percent.to_fraction(per[1]), Percent.to_factor(float(fills.purify_base))),
                19: LevelCurve.per_level(per[19], float(fills.worker_base)),
                21: LevelCurve.per_level(per[21], float(fills.guard_base)),
                23: LevelCurve.per_level(
                    Percent.to_fraction(float(fills.militia_base) * per[23]), float(fills.militia_base)
                ),
                39: LevelCurve.per_level(per[39]),
                40: LevelCurve.per_level(per[40]),
            }
        )
        for at, curve in made.items():
            one = rows[at] if at < len(rows) else None
            if isinstance(one, ArmoryUpgrade):
                one.dollar_curve = curve

    def _read_shelves(self) -> dict[int, int]:
        """Each shelved upgrade's row, mapped to its shelf."""
        order = self.shelf_order
        if order is None:
            self.version.problem(f"Research has no entry {SHELF_ORDER}, the Armory's shelf order")
            return {}
        shelves: dict[int, int] = {}
        for shelf, which in enumerate(order.values):
            try:
                shelves[int(which)] = shelf
            except (TypeError, ValueError):
                self.version.problem(
                    f"Research[{SHELF_ORDER}] shelf {shelf} reads {which!r}, "
                    f"which is not an upgrade index"
                )
        return shelves

    def placed(self, index: int) -> dict[str, Any]:
        """The shelf holding row ``index``'s upgrade, and whether the code reads it."""
        return {**self._shelf_of(index), **self._read_of(index)}

    def _read_of(self, index: int) -> dict[str, object]:
        """Whether a written read names row ``index``, and the shop's length where code
        that reads the Armory reads the Spelunking shop upgrade of the same index."""
        own, shop = self._reads, self._shop
        if own is None or shop is None:
            return {}
        routed = set(shop.reads.get(str(index), [])) & set(own.places)
        return {"read": index in own.read, "shop_read": len(self.shop_upgrades) if routed else None}

    def _shelf_of(self, index: int) -> dict[str, object]:
        """The shelf holding row ``index``'s upgrade, read where the game reads it."""
        shelf = self._shelves.get(index)
        if shelf is None:
            return {}
        rows = self.armory_rows
        if shelf >= len(rows):
            self.version.problem(
                f"Research[{SHELF_ORDER}] puts an upgrade on shelf {shelf}; "
                f"ArmoryUpg holds {len(rows)} rows"
            )
            return {"shelf": shelf}
        return {
            "shelf": shelf,
            "shelf_cost_type": rows[shelf].values[3],
            "shelf_requires": rows[shelf].values[6],
        }
