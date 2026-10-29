"""The lab bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.laboratory.lab_bonus import LabBonus
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: A lab bonus row is this wide. `NinjaInfo` holds rows of many widths, and this
#: is the first half of what tells a lab bonus from the rest of them.
LAB_WIDTH = section_column(8)


class LabBonusRepo(Repository[LabBonus]):
    """`LabMainBonus` and the four more that live in `NinjaInfo`.

    Keyed by the bonus's name. The four extras are found by shape and by their
    numbering continuing the main table's -- measured on 1.20a, `LabMainBonus`
    numbers 0 to 13 and `NinjaInfo` holds exactly four eight-column rows,
    numbered 14 to 17. **Found by shape, never by an arithmetic offset**: an
    offset built from unrelated constants is a position written as a sum, and it
    moves the day the game adds a row.
    """

    bonuses = Section(Texts, "LabMainBonus")
    ninja = Section(Texts, "NinjaInfo")
    columns_from = "LabMainBonus"
    place = Place("Laboratory")

    def build(self) -> None:
        rows = [one.values for one in self.bonuses.values()]
        highest = max((_number(row) for row in rows), default=-1)
        extra = [
            row
            for row in (one.values for one in self.ninja.values())
            if len(row) == LAB_WIDTH and _number(row) > highest
        ]
        if not extra:
            self.version.problem(
                "NinjaInfo holds no lab bonus rows -- eight columns numbered "
                f"past {highest}. The lab table may have moved."
            )
        for index, row in enumerate(rows + extra):
            try:
                bonus = LabBonus.from_row(row)
            except ValueError as error:
                self.version.problem(f"Lab bonus row {index}: {error}")
                continue
            self.add(str(bonus.name), bonus)


def _number(row: list[str]) -> int:
    """A row's first column as a number, or -1 where it is not one."""
    try:
        return int(row[0])
    except (IndexError, ValueError):
        return -1
