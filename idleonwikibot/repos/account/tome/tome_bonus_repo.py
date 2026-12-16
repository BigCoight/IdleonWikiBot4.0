"""The labels of the Tome's own bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.account.tome.tome_bonus import TomeBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The entry of `NinjaInfo` holding the labels. The Tome screen draws it.
LABELS = section_index("NinjaInfo", "TomeBonusLabels")


class TomeBonusRepo(Repository[TomeBonus]):
    """`NinjaInfo[33]`, keyed by index.

    `NinjaInfo` is shared with `TomeLineRepo`, `LabBonusRepo` and others, each
    reading its own entry; this one reads only its own.
    """

    labels = Section(Texts, "NinjaInfo", entry=LABELS, one=True, optional=True)
    place = Place("Tome")

    def build(self) -> None:
        labels = self.labels
        if labels is None:
            self.version.problem(f"NinjaInfo has no entry {LABELS}")
            return
        for index, label in enumerate(labels.values):
            try:
                entry = TomeBonus(index=index, bonus=label)
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{LABELS}][{index}]: {error}")
                continue
            self.add(str(index), entry)
