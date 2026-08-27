"""The shared build for the three levelled-upgrade tables.

`GrimoireUpg`, `ArcaneUpg` and `UpgradeVault` hold the same ten columns in the
same order. 3.0 had three repositories whose bodies were the same code with the
names changed, each repeating a block of comments about which column was which.
One loop, and each subclass declares only its section and model.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.tiered_upgrade import TOOLTIP_MARKER, TieredUpgrade
from idleonwikibot.repos.base import Repository


class TieredUpgradeRepo(Repository[TieredUpgrade]):
    """A levelled-upgrade table, keyed by the upgrade's name."""

    #: The model to build each row with. `UpgradeVault` overrides it.
    row_model: type[TieredUpgrade] = TieredUpgrade

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            name, has_tooltip = _strip_tooltip(row[0])
            try:
                upgrade = self.row_model.from_row(
                    [name, *row[1:]], has_tooltip=has_tooltip
                )
            except ValueError as error:
                self.version.problem(f"{self.sections[0]}[{index}]: {error}")
                continue
            self.add(str(upgrade.name), upgrade)


def _strip_tooltip(raw: Any) -> tuple[str, bool]:
    """The upgrade's name, and whether the game marked its tile with a tooltip.

    The marker is a single character the game appends to the name. Leaving it in
    would put it in the key and in every export; dropping it without recording
    that it was there would lose a fact about the tile.
    """
    name = str(raw)
    if TOOLTIP_MARKER not in name:
        return name, False
    return name[: name.index(TOOLTIP_MARKER)].strip("_ "), True
