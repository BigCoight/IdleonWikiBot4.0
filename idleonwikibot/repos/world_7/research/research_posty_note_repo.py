"""The Research screen's Posty Notes."""

from __future__ import annotations

from idleonwikibot.facts.world_7.research.posty_notes import POSTY_NOTES
from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.research.research_posty_note import ResearchPostyNote
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `Research` holding each note's positions, one string per note
#: split on `DELIMITER`, and the entry holding its text.
POSITIONS, DELIMITER = 2, ","
TEXTS = section_index("Research", "ResearchPostyNoteTexts")


class ResearchPostyNoteRepo(Repository[ResearchPostyNote]):
    """`Research[6]` with the positions of `Research[2]`, keyed by position.

    The model's columns are those of a `Research[2]` string, which is what
    `row_path` states.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Research")
    facts_optional = True
    row_path = (POSITIONS, DELIMITER)

    def build(self) -> None:
        section = values_by_position(self.research_lists)
        if len(section) <= TEXTS:
            self.version.problem(
                f"Research has {len(section)} entries; the Posty Notes were at "
                f"{POSITIONS} and {TEXTS}. The list's layout may have changed."
            )
            return

        texts, positions = section[TEXTS], section[POSITIONS]
        if len(texts) != len(positions):
            self.version.problem(
                f"Research[{TEXTS}] holds {len(texts)} notes and [{POSITIONS}] "
                f"holds {len(positions)}; pairing them by position would place a "
                f"note where another is drawn"
            )

        rule = self.fact(POSTY_NOTES)
        for index in range(min(len(texts), len(positions))):
            level = None
            if rule is not None and index < rule.most:
                level = rule.levels_per_note * (index + 1)
            try:
                note = ResearchPostyNote.from_row(
                    str(positions[index]).split(DELIMITER),
                    index=index,
                    description=texts[index],
                    research_level=level,
                )
            except ValueError as error:
                self.version.problem(f"Research[{POSITIONS}][{index}]: {error}")
                continue
            self.add(str(index), note)
