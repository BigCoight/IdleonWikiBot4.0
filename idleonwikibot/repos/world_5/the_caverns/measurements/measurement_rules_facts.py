"""What Minau's measurements multiply by, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.measurements.measurement_rules import (
    MEASUREMENT_RULES,
    MeasurementRulesRecord,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The one row.
ONLY = "measurements"


class MeasurementRulesFacts(Repository[MeasurementRulesRecord]):
    """One row, ``measurements``, from the ``measurement_rules`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("The Caverns", "Measurements")

    def build(self) -> None:
        fact = self.fact(MEASUREMENT_RULES)
        if fact is None:
            return
        self.add(ONLY, fact)
