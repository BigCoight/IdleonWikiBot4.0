"""The Research grid's shapes."""

from __future__ import annotations

from idleonwikibot.facts.world_7.research.research_shape_text import RESEARCH_SHAPE_TEXT
from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.research.research_shape import ResearchShape
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Research` describing the shapes, in step. The game's own
#: logic annotates `BONUSES` `Grid_Bonus`.
VERTICES, SIZES, NAMES, DESCRIPTIONS, BONUSES = section_indexes(
    "Research",
    "ResearchShapeVertices",
    "ResearchShapeSizes",
    "ResearchShapeNames",
    "ResearchShapeDescriptions",
    "Grid_Bonus",
)
ENTRIES = (VERTICES, SIZES, NAMES, DESCRIPTIONS, BONUSES)


def multiplier_info(value: float) -> str:
    """``value`` as ``NotateNumber(value, "MultiplierInfo")`` writes it below a
    million, less its ``#``: two decimals."""
    return f"{round(100 * value) / 100:.2f}"


class ResearchShapeRepo(Repository[ResearchShape]):
    """`Research[0..5]` less `[2]`, keyed by the shape's name.

    Entry 2 lies between them and belongs to the Posty Notes. A shape's screen
    line is the ``research_shape_text`` code fact filled with its bonus.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Research")

    def build(self) -> None:
        section = values_by_position(self.research_lists)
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

        text = self.fact(RESEARCH_SHAPE_TEXT)
        for index in range(reach):
            try:
                shape = ResearchShape(
                    index=index,
                    name=section[NAMES][index],
                    description=section[DESCRIPTIONS][index],
                    bonus=number_of(section[BONUSES][index]),
                    vertices=section[VERTICES][index],
                    size=section[SIZES][index],
                    screen_text=None
                    if text is None
                    else (
                        text.head
                        + multiplier_info(1 + float(section[BONUSES][index]) / text.per)
                        + text.tail
                    ),
                )
            except ValueError as error:
                self.version.problem(f"Research[{NAMES}][{index}]: {error}")
                continue
            self.add(str(shape.name), shape)
