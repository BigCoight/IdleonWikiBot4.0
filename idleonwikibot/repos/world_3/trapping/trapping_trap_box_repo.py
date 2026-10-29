"""Trap yields, one entry per trap set."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures
from idleonwikibot.models.world_3.trapping.trap_box import TrapBox, TrapBoxTime
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.world_3.trapping import EXPERIENCE, SHINY
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: Columns of a `TrapBoxInfo` row.
TIME = section_column(0)
QTY = section_column(1)
MULTIPLIER = section_column(2)
KIND = section_column(3)

#: What the fourth column selects. The multiplier in column 2 is experience when
#: this is 0 and shiny chance when it is 1; the game has no third kind.


class TrappingTrapBoxRepo(Repository[TrapBox]):
    """The seven trap sets, keyed by their position.

    The section carries no names, and the items that grant traps are matched to
    it by their id rather than by any key here, so the keys are invented --
    `TrapBoxSet1` upward. They exist so the keyed export has
    something to file each set under, not because the game uses them.
    """

    boxes = GroupedSection(Figures, "TrapBoxInfo")
    place = Place("Trapping")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for box in self.boxes:
            index = box.position + 1
            times = []
            for position, entry in box.rows.items():
                row = entry.values
                if len(row) != KIND + 1:
                    self.version.problem(
                        f"TrapBoxInfo[{index - 1}][{position}] has {len(row)} "
                        f"column(s), expected {KIND + 1}"
                    )
                    continue
                kind = int(row[KIND])
                if kind not in (EXPERIENCE, SHINY):
                    self.version.problem(
                        f"TrapBoxInfo[{index - 1}][{position}] multiplies "
                        f"kind {kind}, which is neither experience nor shiny"
                    )
                    continue
                times.append(
                    TrapBoxTime.model_validate({
                        "time": row[TIME],
                        "qty_x": row[QTY],
                        "exp_x": row[MULTIPLIER] if kind == EXPERIENCE else 0,
                        "shiny_x": row[MULTIPLIER] if kind == SHINY else 0,
                    })
                )
            self.add(f"TrapBoxSet{index}", TrapBox(times=times))
