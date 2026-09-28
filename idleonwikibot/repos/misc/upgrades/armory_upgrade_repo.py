"""The Armory's upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.tiered_upgrade import ArmoryUpgrade, TieredUpgrade
from idleonwikibot.repos.misc.upgrades.base import TieredUpgradeRepo

#: The entry of `Research` holding the order the Armory's shelves draw
#: upgrades in. The developer's notes: `/43 - Royal Armory order of upgrades/`.
SHELF_ORDER = 43


class ArmoryUpgradeRepo(TieredUpgradeRepo):
    """`ArmoryUpg` and `Research[43]`, keyed by the upgrade's name.

    `ArmoryUpg` is a fourth table of the same ten columns as the other
    levelled-upgrade tables. `Research[43]` puts its upgrades on shelves: its
    *k*th entry is the upgrade on shelf *k*. It holds 69 of the 83 rows on 1.22;
    the other 14 are on no shelf and keep :attr:`ArmoryUpgrade.shelf` None.
    """

    sections = ("ArmoryUpg", "Research")
    columns_from = "ArmoryUpg"
    category = "Worlds/7"
    row_model: type[TieredUpgrade] = ArmoryUpgrade

    def build(self) -> None:
        self._shelves = self._read_shelves()
        super().build()

    def _read_shelves(self) -> dict[int, int]:
        """Each shelved upgrade's row, mapped to its shelf."""
        research = self.section("Research")
        if len(research) <= SHELF_ORDER:
            self.version.problem(
                f"Research holds {len(research)} entries; the Armory's shelf "
                f"order is entry {SHELF_ORDER}"
            )
            return {}
        shelves: dict[int, int] = {}
        for shelf, which in enumerate(research[SHELF_ORDER]):
            try:
                shelves[int(which)] = shelf
            except (TypeError, ValueError):
                self.version.problem(
                    f"Research[{SHELF_ORDER}] shelf {shelf} reads {which!r}, "
                    f"which is not an upgrade index"
                )
        return shelves

    def placed(self, index: int) -> dict[str, Any]:
        """The shelf holding row ``index``'s upgrade, read where the game reads it."""
        shelf = self._shelves.get(index)
        if shelf is None:
            return {}
        rows = self.section("ArmoryUpg")
        if shelf >= len(rows):
            self.version.problem(
                f"Research[{SHELF_ORDER}] puts an upgrade on shelf {shelf}; "
                f"ArmoryUpg holds {len(rows)} rows"
            )
            return {"shelf": shelf}
        return {
            "shelf": shelf,
            "shelf_cost_type": rows[shelf][3],
            "shelf_requires": rows[shelf][6],
        }
