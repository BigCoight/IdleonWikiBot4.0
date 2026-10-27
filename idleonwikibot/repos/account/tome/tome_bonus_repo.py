"""The labels of the Tome's own bonuses."""

from __future__ import annotations

from idleonwikibot.models.account.tome.tome_bonus import TomeBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `NinjaInfo` holding the labels. The Tome screen draws it.
LABELS = section_index("NinjaInfo", "TomeBonusLabels")


class TomeBonusRepo(Repository[TomeBonus]):
    """`NinjaInfo[33]`, keyed by index.

    `NinjaInfo` is shared with `TomeLineRepo`, `LabBonusRepo` and others, each
    reading its own entry; this one reads only its own.
    """

    sections = ("NinjaInfo",)
    place = Place("Tome")

    def build(self) -> None:
        entries = self.section()
        if len(entries) <= LABELS:
            self.version.problem(f"NinjaInfo has no entry {LABELS}")
            return
        for index, label in enumerate(entries[LABELS]):
            try:
                entry = TomeBonus(index=index, bonus=label)
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{LABELS}][{index}]: {error}")
                continue
            self.add(str(index), entry)
