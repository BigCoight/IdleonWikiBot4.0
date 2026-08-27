"""The divinity gods."""

from __future__ import annotations

from idleonwikibot.models.world5.god_info import GodInfo
from idleonwikibot.repos.base import Repository


class GodInfoRepo(Repository[GodInfo]):
    """`GodsInfo`, keyed by the god's name.

    Every row is read as it stands. 3.0 followed each row's `bonusIndex` into
    another row and copied that row's major bonus, passive bonus and passive
    maximum over the god's own, so what it published for a god was three fields
    from somewhere else with no record of where. The pointer is kept instead.
    """

    sections = ("GodsInfo",)
    category = "Worlds/5"

    def build(self) -> None:
        rows = self.section()
        for index, row in enumerate(rows):
            try:
                god = GodInfo.from_row(row)
            except ValueError as error:
                self.version.problem(f"GodsInfo row {index}: {error}")
                continue
            if not 0 <= god.bonus_index < len(rows):
                self.version.problem(
                    f"GodsInfo[{index}] ({god.name}) points its bonus text at "
                    f"row {god.bonus_index}, which the section has not got"
                )
            self.add(str(god.name), god)
