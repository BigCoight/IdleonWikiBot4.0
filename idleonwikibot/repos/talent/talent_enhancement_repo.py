"""Talent enhancements."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.talent.talent_enhancement import TalentEnhancement
from idleonwikibot.repos.base import Repository


class TalentEnhancementRepo(Repository[TalentEnhancement]):
    """`TalentEnhDisp`, keyed by the talent id.

    The section arrives as a mapping of talent id to text, so the ids are read
    from it rather than counted: it holds eleven of the game's 680 talents and
    numbering by position would key the first one 0, which is a real talent and
    not this one.

    Sorted numerically. The section is a JSON object, and ``"318"`` sorts before
    ``"36"`` as text.

    **Built for `TalentRepo` and written to no file.** All eleven ids are
    talents, so every row lands on a talent as its ``enhancement`` and a file of
    its own only made a reader look a talent up twice.
    """

    sections = ("TalentEnhDisp",)
    category = "Talents"
    exported = False

    def build(self) -> None:
        rows: Any = self.section()
        if not isinstance(rows, dict):
            self.version.problem(
                f"TalentEnhDisp is a {type(rows).__name__}, not the id-to-text "
                f"mapping this repository reads"
            )
            return
        for talent, text in sorted(self._numbered(rows)):
            self.add(str(talent), TalentEnhancement(talent=talent, description=text))

    def _numbered(self, rows: dict[str, Any]) -> list[tuple[int, str]]:
        """The entries with their talent ids read as numbers.

        An id that is not a number is reported and left out: no talent could
        point at it, and giving it a position would file the text under a talent
        the game never named.
        """
        numbered = []
        for key, text in rows.items():
            try:
                numbered.append((int(key), str(text)))
            except ValueError:
                self.version.problem(
                    f"TalentEnhDisp has the non-numeric talent id {key!r}; every "
                    f"key in this table is a talent's own id"
                )
        return numbered
