"""The Tesseract's code-held rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.tesseract_rules import TesseractRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "tesseract_rules"

#: The one row: the screen has one set of rules.
ONLY = "tesseract"


class TesseractRulesRepo(Repository[TesseractRules]):
    """`_customblocks` ``tesseract_rules``: one row.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Tesseract's rules were not read")
            return
        self.add(ONLY, TesseractRules(**found))
