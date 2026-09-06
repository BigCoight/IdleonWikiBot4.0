"""A levelled upgrade bought with one currency, as four of the game's tables hold it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric

#: The game appends this to a name whose tile shows a tooltip. It is a marker,
#: not part of what the upgrade is called.
TOOLTIP_MARKER = "製"


class TieredUpgrade(Model):
    """One upgrade: what it costs, how far it goes, and what it gives.

    `GrimoireUpg`, `ArcaneUpg`, `ArmoryUpg` and `UpgradeVault` are the same ten
    columns in the same order, and seven of them mean the same thing in all
    four. Those seven are here; **columns 3, 7 and 8 are not**, because the
    developer's own notes answer them differently per table -- `ArcaneUpg`
    column 3 is a cost type and `UpgradeVault` column 3 is filler -- so one
    field over four tables would have to be right about all of them and cannot
    be. Each table's subclass names its own three.

    That is the same reason these were `x1`, `x2` and `x3` before anybody had an
    answer, and it is why the answer arrived as four answers rather than one.
    """

    name: DisplayText = at(0)
    base_cost: Numeric = at(1)
    #: What the cost is multiplied by per level. The developer's notes call it
    #: `cost increase 1.N^lv`.
    cost_scaling: Numeric = at(2)
    #: The developer's notes: `Max LV (99999 = infinite)`.
    max_level: Count = at(4)
    #: The size of the bonus at one level. The developer's notes: `Bonus per LV`.
    value: Numeric = at(5)
    #: How many upgrades must be bought before this one unlocks. The developer's
    #: notes: `Tot UPG req`.
    unlock_requirement: Count = at(6)
    description: DisplayText = at(9)

    #: Whether the game marks this upgrade's tile as having a tooltip.
    has_tooltip: bool = False

    class Meta:
        width = 10
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


class TesseractUpgrade(TieredUpgrade):
    """`ArcaneUpg`'s rows, whose column 3 says which currency the cost is in."""

    #: The developer's notes: `Cost TYPE`. Six values across the 63 rows.
    cost_type: Count = at(3)
    #: The developer's notes: `filler`. `0` on all 63 rows.
    filler_1: Numeric = at(7)
    #: The developer's notes: `filler`. `0` on all 63 rows.
    filler_2: Numeric = at(8)


class ArmoryUpgrade(TieredUpgrade):
    """`ArmoryUpg`'s rows, which name a cost type out of twenty-eight."""

    #: The developer's notes: `Cost TYPE`. Twenty-eight values across the 83
    #: rows, which is the kingdom's resources rather than a handful of
    #: currencies.
    cost_type: Count = at(3)
    #: The developer's notes: `filler`. `0` on all 83 rows.
    filler_1: Numeric = at(7)
    #: The developer's notes: `filler`. `0` on all 83 rows.
    filler_2: Numeric = at(8)


class GrimoireUpgrade(TieredUpgrade):
    """`GrimoireUpg`'s rows, whose three spare columns nobody has answered.

    **The developer's notes do not cover this table.** Its columns 3, 7 and 8
    hold what `ArcaneUpg`'s do -- four values, then `0` throughout -- and that
    is a shape, not an answer: the same three columns are a cost type in one
    table and filler in another, so reading this one off its neighbour is the
    invented name the whole exercise refuses. They stay on the developer list.
    """

    x1: Numeric = at(3)
    x2: Numeric = at(7)
    x3: Numeric = at(8)


class VaultUpgrade(TieredUpgrade):
    """`UpgradeVault`'s rows, which carry a second description line.

    A subclass rather than an optional field on the parent: the eleventh column
    exists in one of the four tables and giving all four a field only one fills
    is the widening `coding_style.md` forbids.
    """

    #: The developer's notes: `Filler` -- capitalised, and in the one table of
    #: the four where column 3 is not a cost type. `0` on all 90 rows.
    filler_1: Numeric = at(3)
    #: The developer's notes: `filler`. `0` on all 90 rows.
    filler_2: Numeric = at(7)
    #: The developer's notes: `filler`. `0` on all 90 rows.
    filler_3: Numeric = at(8)
    #: `_` where the game has nothing to say, which becomes empty.
    description_2: DisplayText = at(10)

    class Meta:
        width = 11
        match_on = "name"
