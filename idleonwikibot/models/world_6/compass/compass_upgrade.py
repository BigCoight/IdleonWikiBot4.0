"""One compass upgrade."""

from __future__ import annotations

from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class CompassUpgrade(BonusCurved):
    """An upgrade, and which of the compass's five groups it belongs to.

    ``group`` is not on the row. Five `RANDOlist` entries hold the indices of
    each group's upgrades, and each names itself by its contents --
    `Elemental_Vision`, `Tempest_Damage`, `Tempest_Defence`, `Jade_Coinage`,
    `Abomination_Slayer_I`. The five partition 165 of the 173 upgrades with no
    overlap; the other 8 belong to no group and say so.
    """

    name: DisplayText = at(0)
    base_cost: Numeric = at(1)
    cost_scaling: Numeric = at(2)
    #: Which dust the upgrade is bought with.
    dust_type: Count = at(3)
    max_level: Count = at(4)
    bonus_value: Numeric = at(5)
    #: Unread: nothing in the game reads column 6, which is `0` in all 173 rows.
    unread_column_6: Numeric = at(6, asked=True)
    #: Where the upgrade's node sits on the compass map, across, before zoom.
    map_x: Numeric = at(7)
    #: Where the upgrade's node sits on the compass map, down, before zoom.
    map_y: Numeric = at(8)
    #: `1` for a circle-shaped upgrade: those are multiplied by *Circle Supremacy* and
    #: drawn with `CompassCirSel.png`.
    circle_shaped: Numeric = at(9)
    #: Which path the upgrade is on: `RANDOlist[105 + path]` lists the path's upgrades,
    #: and the cost grows with the upgrade's place in it.
    path: Numeric = at(10)
    description: DisplayText = at(11)

    #: The group's name, or empty for the 8 in none.
    group: str = ""

    #: The upgrade's place in its path's list, as the cost looks it up: `-1` where the list leaves it out.
    path_place: int | None = None
    #: How many upgrades its path's list holds.
    path_length: Count | None = None

    #: What the screen fills the text's ``$`` with at each level, where it
    #: computes it from the level (its fill repository); None where it reads
    #: the player's state or writes no ``$``.
    dollar_curve: LevelCurve | None = None

    class Meta:
        width = 12
        match_on = "name"
        hide: tuple[str, ...] = ("path_place", "path_length")
        #: ``CompassUpgCost``.
        costs = (Cost(
            formula="6.2 * {base_cost} / 2 * max(1, pow(3.69 - {path_length} / 27, {path_place})) * pow({cost_scaling}, L)",
            paid_in="dust_type", item="Dust{}", levels="max_level",
            note="At the lowest price of dust the server can set.",
        ),)

    def render(self) -> str:
        return str(self.name)
