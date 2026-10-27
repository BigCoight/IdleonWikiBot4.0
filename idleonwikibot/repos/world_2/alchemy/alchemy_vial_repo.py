"""The alchemy vials."""

from __future__ import annotations

from idleonwikibot.models.world_2.alchemy.alchemy_vial import AlchemyVial
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The group of `AlchemyDescription` holding the vials' names and text. The
#: cauldrons come first; see `overrides/tables/cauldrons.toml` for the order.
VIALS = section_column(4)

#: Which column of a vial's row carries its name.
NAME = section_column(0)


class AlchemyVialRepo(Repository[AlchemyVial]):
    """`AlchemyVialItems`, `AlchemyVialItemsPCT` and the vials' names.

    Three tables in step -- the *n*th vial, the *n*th item, the *n*th chance --
    and none of the three was read by anything before. The names come from the
    fifth group of `AlchemyDescription`, which `AlchemyBubbleRepo` reads for the same
    vials' text.

    `AlchemyVialQTYreq` is read once rather than per vial: its fourteen numbers
    are the quantity needed at each level and they are the same for every vial,
    so copying them onto 86 rows would be 86 copies of one fact. `AlchemyVialLevelRepo`
    holds them as rows.
    """

    sections = (
        "AlchemyVialItems",
        "AlchemyVialItemsPCT",
        "AlchemyVialQTYreq",
        "AlchemyDescription",
    )
    columns_from = "AlchemyVialItems"
    place = Place("Alchemy")

    def build(self) -> None:
        items = self.section("AlchemyVialItems")
        chances = self.section("AlchemyVialItemsPCT")
        groups = self.section("AlchemyDescription")

        names = groups[VIALS] if len(groups) > VIALS else []
        if not len(items) == len(chances) == len(names):
            self.version.problem(
                f"The vial tables are not in step: AlchemyVialItems has "
                f"{len(items)}, AlchemyVialItemsPCT {len(chances)} and "
                f"AlchemyDescription[{VIALS}] {len(names)}"
            )

        for index, item in enumerate(items):
            if index >= len(names) or index >= len(chances):
                continue
            name = str(names[index][NAME]).replace("_", " ").strip()
            self.add(
                name,
                AlchemyVial(
                    index=index,
                    name=names[index][NAME],
                    item=str(item),
                    chance=chances[index],
                ),
            )

    @property
    def thresholds(self) -> list[int]:
        """How many of a vial's item each level costs. Shared by every vial."""
        return [int(value) for value in self.section("AlchemyVialQTYreq")]
