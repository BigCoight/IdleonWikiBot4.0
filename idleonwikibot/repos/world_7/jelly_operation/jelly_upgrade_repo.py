"""The Jelly Operation's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.sushi import SushiStationUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `Research` holding the order the upgrades are bought in. The
#: game's `CanWeBuyUpg` reads it: position *t* can be bought only once the
#: upgrade at position *t - 1* has a level.
UPGRADE_ORDER = section_index("Research", "JellyUpgradeOrder")


class JellyUpgradeRepo(Repository[SushiStationUpgrade]):
    """`JellyUPG` and `Research[44]`, keyed by the upgrade's name.

    The same six columns as the sushi station's upgrades, and the Jelly rules
    make the same four claims about them -- `CanWeBuyUpg` against column 1 with
    its `> 998` arm, `UpgCost` on columns 2 and 4, `UpgradeQTY` on column 3 --
    so it shares that model.

    **`Research[44]` is longer than the table.** Its first entries are a
    permutation of the rows; the rest are padding, each entry equal to its own
    position and past the end of `JellyUPG`. Only entries pointing into the table
    place an upgrade. A row with no position or two, and an entry past the table
    that is not its own position, are reported rather than raised, and the
    upgrades are still published.
    """

    sections = ("JellyUPG", "Research")
    jelly_upg_lists = Section(Texts, "JellyUPG")
    research_lists = Section(Texts, "Research")
    columns_from = "JellyUPG"
    place = Place("Jelly Operation")

    def build(self) -> None:
        rows = values_by_position(self.jelly_upg_lists)
        places = self._places(len(rows), self.research_lists[UPGRADE_ORDER].values)

        for index, row in rows.items():
            try:
                upgrade = SushiStationUpgrade.from_row(
                    row, display_order=places.get(index, -1)
                )
            except ValueError as error:
                self.version.problem(f"JellyUPG row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)

    def _places(self, width: int, order: list[str]) -> dict[int, int]:
        """Each row's position in the buying order, checked against the table.

        Returns:
            Row index to position, for every row the order places. A row it
            does not place is absent.
        """
        where = f"Research[{UPGRADE_ORDER}]"
        places: dict[int, int] = {}
        for position, which in enumerate(order):
            try:
                row = int(str(which))
            except ValueError:
                self.version.problem(
                    f"{where} position {position} reads {which!r}, which is not "
                    f"an upgrade index"
                )
                continue
            if row >= width:
                if row != position:
                    self.version.problem(
                        f"{where} position {position} points at row {row}, past "
                        f"the {width} upgrade(s) of JellyUPG"
                    )
                continue
            if row in places:
                self.version.problem(
                    f"{where} places JellyUPG row {row} at {places[row]} and {position}"
                )
                continue
            places[row] = position
        unplaced = [row for row in range(width) if row not in places]
        if unplaced:
            self.version.problem(f"{where} gives no position to JellyUPG rows {unplaced}")
        return places
