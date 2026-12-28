"""A levelled upgrade bought with one currency, as four of the game's tables hold it."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: The game appends this to a name whose tile shows a tooltip. It is a marker,
#: not part of what the upgrade is called.
TOOLTIP_MARKER = "製"

#: What an upgrade of the Armory costs by its shelf, before the two that have a price of their own.
_SHELF_PRICE = "25 * pow(1.24, {shelf}) * (3 + 5 * {shelf}) * {base_cost} * pow({cost_scaling}, L)"


class TieredUpgrade(BonusCurved, WordsInDescription):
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

    #: ``level × <list>[t][5]`` (``GrimoireUpgBonus``, ``ArcaneUpgBonus``, ``ArmoryUpgBonus``).
    level_times: ClassVar[str] = "value"


class TesseractUpgrade(TieredUpgrade):
    """`ArcaneUpg`'s rows, whose column 3 says which currency the cost is in."""

    #: The developer's notes: `Cost TYPE`. Six values across the 63 rows.
    cost_type: Count = at(3)
    #: The developer's notes: `filler`. `0` on all 63 rows.
    filler_1: Numeric = at(7)
    #: The developer's notes: `filler`. `0` on all 63 rows.
    filler_2: Numeric = at(8)

    class Meta(TieredUpgrade.Meta):
        costs = (Cost(
            formula="3 * pow(1.04, {place}) * (L + ({base_cost} + L) * pow({cost_scaling} + 0.01, L))",
            paid_in="cost_type", item="Tach{}", levels="max_level",
        ),)


class ArmoryUpgrade(TieredUpgrade):
    """`ArmoryUpg`'s rows, and the shelf of the Armory each upgrade sits on.

    **Two columns describe a shelf rather than the row's upgrade.** The upgrade
    on shelf *k* is `ArmoryUpg[Research[43][k]]`, but the screen reads the
    resource and the unlock threshold at `ArmoryUpg[k]`: *"Shelf #k+1 of the
    Armory requires `ArmoryUpg[k][6]` - total more upgrades"*, beside
    `RGres{ArmoryUpg[k][3]}.png`. So :attr:`cost_type` and
    :attr:`unlock_requirement` are the shelf at this row's position, and
    :attr:`shelf_cost_type` and :attr:`shelf_requires` are the shelf this
    row's upgrade is on.
    """

    #: The developer's notes: `Cost TYPE`. The resource the shelf at this row's
    #: position is paid in. Twenty-eight values across the 83 rows.
    cost_type: Count = at(3)
    #: The total upgrades bought at which the shelf at this row's position
    #: opens. Rises through the table: 0, 1, 4 … 2800, then `8800` on the last
    #: 13 rows, which are past the last shelf.
    unlock_requirement: Count = at(6)
    #: The developer's notes: `filler`. `0` on all 83 rows.
    filler_1: Numeric = at(7)
    #: The developer's notes: `filler`. `0` on all 83 rows.
    filler_2: Numeric = at(8)
    #: What the screen fills the text's ``$`` with at each level, where it
    #: follows the upgrade's own level (``ArmoryUpgradeRepo`` sets it from the
    #: Armory's constants); None where it is a constant or follows another row.
    dollar_curve: LevelCurve | None = None

    #: The shelf holding this upgrade, counting from 0: its position in
    #: `Research[43]`. None for the 14 upgrades the list leaves out, which the
    #: game does not draw.
    shelf: Count | None = None
    #: The resource the shelf holding this upgrade is paid in.
    shelf_cost_type: Count | None = None
    #: The total upgrades bought at which the shelf holding this upgrade opens.
    shelf_requires: Count | None = None
    #: Whether the code reads this upgrade at a written index, by its bonus or its
    #: level (``royal_armory_reads``); None on a build without the fact.
    read: bool | None = None
    #: The Spelunking shop's number of upgrades, where code that reads the Armory
    #: reads the shop upgrade of this row's index (``spelunking_shop_reads``); else None.
    shop_read: int | None = None

    class Meta(TieredUpgrade.Meta):
        hide = ("read", "shop_read")
        #: Two upgrades hold a price of their own for their first levels.
        costs = (Cost(
            formula=f"ifequal({{place}}, 46, ifless(L, 3, 2, {_SHELF_PRICE}), "
                    f"ifequal({{place}}, 58, ifless(L, 1, 3, {_SHELF_PRICE}), {_SHELF_PRICE}))",
            levels="max_level",
        ),)


class GrimoireUpgrade(TieredUpgrade):
    """`GrimoireUpg`'s rows, whose column 3 is the bone each upgrade costs.

    **The developer's notes do not cover this table.** Column 3 is answered by
    the game's code: buying an upgrade takes its cost from the account slot
    ``330 + GrimoireUpg[t][3]``, the count of one of the four bones (items
    ``Bone0`` to ``Bone3``). Columns 7 and 8 are `0` throughout and stay on the
    developer list.
    """

    #: Which bone the upgrade is paid in: the cost comes out of `OptionsListAccount[330
    #: + this]`.
    cost_type: Numeric = at(3)
    #: Unread: nothing in the game reads column 7, which is `0` in all 55 rows.
    unread_column_7: Numeric = at(7, asked=True)
    #: Unread: nothing in the game reads column 8, which is `0` in all 55 rows.
    unread_column_8: Numeric = at(8, asked=True)

    class Meta(TieredUpgrade.Meta):
        costs = (Cost(
            formula="3 * pow(1.05, {place}) * (L + ({base_cost} + L) * pow({cost_scaling} + 0.01, L))",
            paid_in="cost_type", item="Bone{}", levels="max_level",
        ),)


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
    #: The Vault Mastery upgrade (its position) whose bonus multiplies this
    #: one's; ``None`` for an upgrade no Mastery boosts. From the game's code
    #: (``facts.account.upgrade_vault.upgrade_vault_rules``), as are the fields below.
    mastery: Count | None = None
    #: ``[per level, past level]`` pairs: the bonus gains ``per level`` more for
    #: each level past ``past level``.
    extra_levels: list[list[float]] | None = None
    #: ``[levels, divisor]``: the bonus is also multiplied by
    #: ``1 + floor(level / levels) / divisor``.
    every_levels: list[float] | None = None
    #: What the game multiplies this upgrade's cost by for its position.
    cost_multiplier: Numeric | None = None
    #: The line the screen writes under the upgrade when it is tapped, one per
    #: class where it depends on the player's class (Beginner, Warrior, Archer,
    #: Mage); ``None`` where it writes none (``facts.account.upgrade_vault.upgrade_vault_hints``).
    hints: list[DisplayText] | None = None
    #: The expressions the game's code reads this upgrade's bonus in, as the bundle writes them
    #: (``facts.account.upgrade_vault.upgrade_vault_reads``): empty where no code reads it;
    #: ``None`` on a build without the fact.
    reads: list[str] | None = None

    class Meta:
        width = 11
        match_on = "name"
        hide = ("reads",)
        costs = (Cost(
            formula="pow(1.1, max(0, {place} - 61)) * (L + ({base_cost} + L) * pow({cost_scaling}, L))",
            currency="Coins", levels="max_level",
        ),)
