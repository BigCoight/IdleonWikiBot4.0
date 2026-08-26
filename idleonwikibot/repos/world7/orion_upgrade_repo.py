"""Orion and Poppy upgrades.

Both live in the ``Owlz`` table: Orion takes the first nine rows and Poppy the
rest. The split is the fork's, and matches the game's own UI grouping.
"""

from __future__ import annotations

from idleonwikibot.models.world7.orion_upgrade import OwlUpgrade
from idleonwikibot.repos.base import Repository

#: Where Orion's upgrades end and Poppy's begin.
POPPY_STARTS_AT = 9

#: The game writes an absent unlock requirement as a word.
NO_UNLOCK = "Nah"


def _upgrade(row: list[str]) -> OwlUpgrade:
    # Validated from a dict rather than constructed: every value here is a string
    # straight out of the row, and the model's validators are what turn them into
    # numbers.
    return OwlUpgrade.model_validate(
        {
            # The name column joins two parts with a pipe.
            "name": row[0].replace("|", " "),
            "x0": row[1],
            "x1": row[2],
            "unlock": 0 if row[3] == NO_UNLOCK else row[3],
            "description": row[5],
            "x2": row[6],
        }
    )


class OrionUpgradeRepo(Repository[OwlUpgrade]):
    sections = ("Owlz",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, row in enumerate(self.section()[:POPPY_STARTS_AT]):
            try:
                self.add(str(index), _upgrade(row))
            except (ValueError, IndexError) as error:
                self.version.problem(f"Owlz row {index}: {error}")


class PoppyUpgradeRepo(Repository[OwlUpgrade]):
    sections = ("Owlz",)
    category = "Worlds/7"

    def build(self) -> None:
        rows = self.section()
        for index, row in enumerate(rows[POPPY_STARTS_AT:], start=POPPY_STARTS_AT):
            try:
                self.add(str(index), _upgrade(row))
            except (ValueError, IndexError) as error:
                self.version.problem(f"Owlz row {index}: {error}")
