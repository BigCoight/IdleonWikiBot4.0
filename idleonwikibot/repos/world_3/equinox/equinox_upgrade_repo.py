"""DreamUpgrade, with what raises each upgrade's most levels."""

from __future__ import annotations

from idleonwikibot.facts.world_3.equinox.equinox_upgrade_max import EQUINOX_UPGRADE_MAX
from idleonwikibot.models.world_3.equinox.equinox_upgrade import EquinoxUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class EquinoxUpgradeRepo(Repository[EquinoxUpgrade]):
    """`DreamUpg`, keyed by the upgrade's number.

    Each row also takes, from the game's code, the dream clouds, the summoning
    win bonus and the super bit that raise its most levels; a build extracted
    before the fact existed leaves them empty.
    """

    rows = Section(EquinoxUpgrade, "DreamUpg")
    place = Place("Equinox")
    facts_optional = True

    def build(self) -> None:
        found = self.fact(EQUINOX_UPGRADE_MAX)
        raised = {} if found is None else found.upgrades
        for index, row in self.rows.items():
            more = raised.get(str(index))
            if more is not None:
                row = row.model_copy(update={"max_clouds": more["clouds"], "max_win_bonus": more["win_bonus"],
                                             "max_super_bit": more["super_bit"]})
            self.add(f"{index}", row)
