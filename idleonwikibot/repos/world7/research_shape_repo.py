"""The Research grid's shapes."""

from __future__ import annotations

from idleonwikibot.models.world7.research_shape import ResearchShape
from idleonwikibot.repos.base import Repository

#: The entries of `Research` describing the shapes, in step. The game's own
#: logic annotates `BONUSES` `Grid_Bonus`.
VERTICES, SIZES, NAMES, DESCRIPTIONS, BONUSES = 0, 1, 3, 4, 5
ENTRIES = (VERTICES, SIZES, NAMES, DESCRIPTIONS, BONUSES)


class ResearchShapeRepo(Repository[ResearchShape]):
    """`Research[0..5]` less `[2]`, keyed by the shape's name.

    Entry 2 lies between them and belongs to the Posty Notes.
    """

    sections = ("Research",)
    category = "Worlds/7"

    def build(self) -> None:
        section = self.section()
        if len(section) <= max(ENTRIES):
            self.version.problem(
                f"Research has {len(section)} entries; the shapes were at "
                f"{ENTRIES}. The list's layout may have changed."
            )
            return

        lengths = [len(section[entry]) for entry in ENTRIES]
        reach = min(lengths)
        if len(set(lengths)) > 1:
            self.version.problem(
                f"Research entries {ENTRIES} hold {lengths} values; only the first "
                f"{reach} are read together"
            )

        for index in range(reach):
            try:
                shape = ResearchShape(
                    index=index,
                    name=section[NAMES][index],
                    description=section[DESCRIPTIONS][index],
                    bonus=section[BONUSES][index],
                    vertices=section[VERTICES][index],
                    size=section[SIZES][index],
                )
            except ValueError as error:
                self.version.problem(f"Research[{NAMES}][{index}]: {error}")
                continue
            self.add(str(shape.name), shape)
