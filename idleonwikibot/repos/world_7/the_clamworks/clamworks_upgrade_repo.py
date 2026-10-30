"""The Clamworks upgrades."""

from __future__ import annotations

from idleonwikibot.facts.world_7.the_clamworks.clamworks_names import CLAMWORKS_NAMES
from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.the_clamworks.clamworks_upgrade import ClamworksUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` holding the upgrades, in step. The game's own
#: logic annotates the second `ClamBonuses` and the third `Clam_Cost`.
DESCRIPTIONS, PER_LEVEL, GROWTH = section_indexes(
    "Spelunky", "ClamworksUpgradeDescriptions", "ClamBonuses", "Clam_Cost"
)


class ClamworksUpgradeRepo(Repository[ClamworksUpgrade]):
    """`Spelunky[27..29]` and the screen's names, keyed by the upgrade's position.

    A build whose names fact is missing still has its upgrades, unnamed.
    """

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("The Clamworks")

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= GROWTH:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the Clamworks upgrades were "
                f"at {DESCRIPTIONS} to {GROWTH}. The list's layout may have changed."
            )
            return

        said, per_level, growth = (
            section[DESCRIPTIONS],
            section[PER_LEVEL],
            section[GROWTH],
        )
        reach = min(len(said), len(per_level), len(growth))
        if len({len(said), len(per_level), len(growth)}) > 1:
            self.version.problem(
                f"Spelunky[{DESCRIPTIONS}], [{PER_LEVEL}] and [{GROWTH}] hold "
                f"{len(said)}, {len(per_level)} and {len(growth)} values; only the "
                f"first {reach} are read together"
            )

        fact = self.fact(CLAMWORKS_NAMES)
        names = list(fact.names) if fact else []
        for index in range(reach):
            try:
                upgrade = ClamworksUpgrade(
                    index=index,
                    name=names[index] if index < len(names) else None,
                    description=said[index],
                    bonus_per_level=number_of(per_level[index]),
                    cost_growth=number_of(growth[index]),
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{DESCRIPTIONS}][{index}]: {error}")
                continue
            self.add(str(index), upgrade)
