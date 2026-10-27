"""The level each obol slot opens at."""

from __future__ import annotations

from idleonwikibot.models.world_2.obols.obol_slot import ObolSlot
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The entries of `ObolXYcoords` that are slots: a character's, then the
#: family's. Entries 2 and 3 are drawn items the level check does not read.
PERSONAL = pending(0)
FAMILY = pending(1)
TABS = (PERSONAL, FAMILY)


class ObolSlotRepo(Repository[ObolSlot]):
    """`ObolXYcoords[0]` and `[1]`, keyed `tab:index`."""

    sections = ("ObolXYcoords",)
    place = Place("Obols")

    def build(self) -> None:
        lists = self.section()
        if len(lists) <= max(TABS):
            self.version.problem(
                f"ObolXYcoords holds {len(lists)} list(s); expected the slots at "
                f"{list(TABS)}"
            )
            return
        for tab in TABS:
            for index, row in enumerate(lists[tab]):
                try:
                    entry = ObolSlot.from_row(row, tab=tab, index=index)
                except ValueError as error:
                    self.version.problem(f"ObolXYcoords[{tab}][{index}]: {error}")
                    continue
                self.add(f"{tab}:{index}", entry)
