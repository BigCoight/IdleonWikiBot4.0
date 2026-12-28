"""The compass upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.compass.compass_upgrade import CompassUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world_6.compass.compass_upgrade_fill_repo import (
    CompassUpgradeFillRepo,
)

#: The five `RANDOlist` entries grouping the upgrades, and what each group is
#: called. Each names itself by its contents, which is why these are readings
#: rather than guesses -- see `CompassUpgrade`.
GROUPS = (
    ("compass_elemental_upgrades", "Elemental"),
    ("compass_fighter_upgrades", "Fighter"),
    ("compass_survival_upgrades", "Survival"),
    ("compass_nomadic_upgrades", "Nomadic"),
    ("compass_abomination_upgrades", "Abomination"),
)


class CompassUpgradeRepo(Repository[CompassUpgrade]):
    """`CompassUpg`, keyed by the upgrade's name.

    An upgrade in no group keeps an empty one rather than the word `Unknown`.
    Eight of the 173 are in none, and a label that reads like an answer is worse
    than an admitted blank.
    """

    upgrade_rows = Section(Texts, "CompassUpg")
    place = Place("Compass")

    fills: CompassUpgradeFillRepo

    rando: RandoListRepo

    def build(self) -> None:
        group_of = self._groups()
        for index, row in self.upgrade_rows.items():
            try:
                upgrade = CompassUpgrade.from_row(row.values, group=group_of.get(index, ""))
            except ValueError as error:
                self.version.problem(f"CompassUpg row {index}: {error}")
                continue
            path = self._path(int(upgrade.path))
            upgrade.path_length = len(path)
            upgrade.path_place = path.index(str(index)) if str(index) in path else -1
            self.add(str(upgrade.name), upgrade)
        self._fills()

    def _path(self, path: int) -> list[str]:
        """The upgrades of a path by their numbers, in the order the cost counts them: a path's list is its group's.

        A group with no list is a problem :meth:`_groups` records.
        """
        try:
            return [str(one) for one in self.rando.elements(GROUPS[path][0])]
        except KeyError:
            return []

    def _groups(self) -> dict[int, str]:
        """Upgrade index to its group's name."""
        found: dict[int, str] = {}
        for listing, label in GROUPS:
            try:
                members = self.rando.elements(listing)
            except KeyError:
                self.version.problem(
                    f"RANDOlist has no entry named {listing!r}, so the "
                    f"{label} compass upgrades have no group"
                )
                continue
            for member in members:
                index = int(member)
                if index in found:
                    self.version.problem(
                        f"CompassUpg[{index}] is in both the {found[index]} and "
                        f"the {label} group; keeping the first"
                    )
                    continue
                found[index] = label
        return found

    def _fills(self) -> None:
        """Each row's curves from the compass screen's fills, joined by its place among the keyed rows."""
        held = {int(one.index): one for one in self.fills.as_list}
        for at, one in enumerate(self.by_key.values()):
            found = held.get(at)
            if found is None:
                continue
            one.bonus_curve = found.bonus or one.bonus_curve
            one.dollar_curve = found.dollar
