"""The Cosmo upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.world_5.the_caverns.cosmo_upgrade import (
    CosmoUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection, Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The first of the `HolesInfo` entries holding each group's enhance caps
#: (``EnhanceMaxLV``: ``HolesInfo[56 + group][index]``).
ENHANCE_MAX = section_index("HolesInfo", "EnhanceMaxLV")
#: The name the game gives a majik it has not made yet.
UNMADE = "Confused_Bonus"


class CosmoUpgradeRepo(Repository[CosmoUpgrade]):
    """`CosmoUpgrades`, keyed by group and position.

    Three lists rather than one flat table, and the level of upgrade *i* of
    group *g* is ``save.Holes[4 + g][i]``, so both numbers are carried and the
    pair is the key.

    Keyed by the pair and not by the name: four rows in one group are all called
    `Confused Bonus` -- the game's own not-written-yet text -- and keying on the
    word would keep one of the four.

    An upgrade's enhance cap is read from `HolesInfo[56 + group]` at its
    position; one the list does not reach has none.
    """

    cosmo_groups = GroupedSection(Texts, "CosmoUpgrades")
    holes = Section(Texts, "HolesInfo")
    columns_from = "CosmoUpgrades"
    place = Place("The Caverns", "Cosmo Upgrades")

    def build(self) -> None:
        holes = self.holes
        for held in self.cosmo_groups:
            group = held.position
            for index, raw in held.rows.items():
                try:
                    caps = holes[ENHANCE_MAX + group].values if ENHANCE_MAX + group in holes else []
                    upgrade = CosmoUpgrade.from_row(
                        raw.values,
                        group=group,
                        index=index,
                        enhance_max_level=caps[index] if index < len(caps) else None,
                    )
                except ValueError as error:
                    self.version.problem(f"CosmoUpgrades[{group}][{index}]: {error}")
                    continue
                self.add(f"{group}:{index}", upgrade)

    def is_placeholder(self, key: str, value: CosmoUpgrade) -> bool:
        """A majik the game has not made: its slot keeps its place, as a group's levels are read by it."""
        return shipped(value.name) == UNMADE
