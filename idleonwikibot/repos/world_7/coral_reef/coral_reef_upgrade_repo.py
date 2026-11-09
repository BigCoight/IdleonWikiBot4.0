"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_7.coral_reef.coral_reef_upgrade import CoralReefUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_rows import add_declared_rows
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.coral_reef.coral_reef_fill_facts import (
    CoralReefFillFacts,
)


class CoralReefUpgradeRepo(Repository[CoralReefUpgrade]):
    """The reef's corals; each coral's ``mark_curves`` are the curves the screen fills its text's marks with."""

    rows = Section(CoralReefUpgrade, "CoralReef")
    place = Place("Coral Reef")
    fills: CoralReefFillFacts

    def build(self) -> None:
        add_declared_rows(self)
        curves: dict[int, dict[str, LevelCurve]] = {}
        for fill in self.fills.as_list:
            if fill.curve is not None:
                curves.setdefault(int(fill.coral), {})[fill.mark] = fill.curve
        for at, coral in enumerate(self.as_list):
            coral.mark_curves = curves.get(at, {})
