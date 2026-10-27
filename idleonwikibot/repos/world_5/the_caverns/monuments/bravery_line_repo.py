"""The Bravery monument's story at the end of a run."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.monuments.bravery_line import BraveryLine
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: The lines said when a run is lost, and when it is fled.
DEFEAT, FLED = section_indexes("HolesInfo", "BraveryDefeatLines", "BraveryFledLines")
KINDS = {DEFEAT: "defeat", FLED: "fled"}


class BraveryLineRepo(Repository[BraveryLine]):
    """`HolesInfo[35]` and `[36]`, keyed ``kind:index``.

    Every line is a row, repeated texts included: the game draws by position.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "Monuments")

    def build(self) -> None:
        found = entries(self, DEFEAT, FLED)
        if found is None:
            return
        for entry, lines in zip((DEFEAT, FLED), found, strict=True):
            kind = KINDS[entry]
            for index, text in enumerate(lines):
                try:
                    line = BraveryLine(kind=kind, index=index, text=text)
                except ValueError as error:
                    self.version.problem(f"HolesInfo[{entry}][{index}]: {error}")
                    continue
                self.add(f"{kind}:{index}", line)
