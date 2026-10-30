"""The shared build for the four levelled-upgrade tables.

`GrimoireUpg`, `ArcaneUpg`, `ArmoryUpg` and `UpgradeVault` hold the same ten
columns in the same order, so there is one loop and each subclass declares only
its section and its model. Four repositories with the same body and the names
changed means the same block of column comments written out four times.

**The model is per table and the loop is shared.** Seven of the ten columns mean
the same thing in all four, and three of them do not -- the developer's own
notes call `ArcaneUpg` column 3 a cost type and `UpgradeVault` column 3 filler
-- so each table brings its own subclass of `TieredUpgrade` and there is no
default. A repository that forgets one fails on its first row rather than
building every row with three columns missing.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.tiered_upgrade import TOOLTIP_MARKER, TieredUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import rows_of


class TieredUpgradeRepo(Repository[TieredUpgrade]):
    """A levelled-upgrade table, keyed by the upgrade's name."""

    #: The model to build each row with, declared by every subclass. No
    #: default: the base names seven of the ten columns and the other three
    #: differ per table, so a repository built with the base would silently
    #: drop the three its own table answers.
    row_model: type[TieredUpgrade]

    @classmethod
    def model_class(cls) -> type[TieredUpgrade]:
        """The model this repository actually builds.

        Overridden because the generic parameter cannot say it: every subclass
        here inherits `Repository[TieredUpgrade]` and each builds a different
        subclass of it. Anything asking the repository what its rows are --
        the TypeScript export, the unnamed-column sweep -- would otherwise be
        told the base, and the sweep would then attribute `GrimoireUpg`'s three
        unanswered columns to all four tables.
        """
        return cls.row_model

    def build(self) -> None:
        for index, held in rows_of(self.version, Texts, self.sections[0]).items():
            row = held.values
            name, has_tooltip = _strip_tooltip(row[0])
            try:
                upgrade = self.row_model.from_row(
                    [name, *row[1:]], has_tooltip=has_tooltip, **self.placed(index)
                )
            except ValueError as error:
                self.version.problem(f"{self.sections[0]}[{index}]: {error}")
                continue
            self.add(str(upgrade.name), upgrade)

    def placed(self, index: int) -> dict[str, Any]:
        """Fields row ``index`` takes from outside its own row. None by default."""
        return {}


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
