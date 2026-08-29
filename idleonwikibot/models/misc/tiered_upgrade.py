"""A levelled upgrade bought with one currency, as three of the game's tables hold it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric

#: The game appends this to a name whose tile shows a tooltip. It is a marker,
#: not part of what the upgrade is called.
TOOLTIP_MARKER = "製"


class TieredUpgrade(Model):
    """One upgrade: what it costs, how far it goes, and what it gives.

    `GrimoireUpg`, `ArcaneUpg` and `UpgradeVault` are the same ten columns, with
    `UpgradeVault` carrying an eleventh for a second description line. 3.0 had
    three repositories whose bodies were the same code with the field names
    changed, and each carried the same block of comments saying which column was
    which -- including which two it had not worked out.

    Those two keep neutral names here and are asked about per section in
    `reports/questions-for-the-developer.md`, so the same unknown is three separate
    questions about three real tables rather than one guess applied to all.
    """

    name: DisplayText = at(0)
    base_cost: Numeric = at(1)
    #: What the cost is multiplied by per level.
    cost_scaling: Numeric = at(2)
    x1: Numeric = at(3)
    max_level: Count = at(4)
    #: The size of the bonus at one level.
    value: Numeric = at(5)
    #: How many upgrades must be bought before this one unlocks.
    unlock_requirement: Count = at(6)
    x2: Numeric = at(7)
    x3: Numeric = at(8)
    description: DisplayText = at(9)

    #: Whether the game marks this upgrade's tile as having a tooltip.
    has_tooltip: bool = False

    class Meta:
        width = 10
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


class VaultUpgrade(TieredUpgrade):
    """`UpgradeVault`'s rows, which carry a second description line.

    A subclass rather than an optional field on the parent: the eleventh column
    exists in one of the three tables and giving all three a field only one fills
    is the widening `coding_style.md` forbids.
    """

    #: `_` where the game has nothing to say, which becomes empty.
    description_2: DisplayText = at(10)

    class Meta:
        width = 11
        match_on = "name"
