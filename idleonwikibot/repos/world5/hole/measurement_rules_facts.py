"""What Minau's measurements multiply by, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world5.measurement_rules import (
    MEASUREMENT_RULES,
    MeasurementRulesRecord,
)
from idleonwikibot.repos.base import Repository

#: The one row.
ONLY = "measurements"


class MeasurementRulesFacts(Repository[MeasurementRulesRecord]):
    """One row, ``measurements``, from the ``measurement_rules`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    category = "Worlds/5"

    def build(self) -> None:
        fact = self.fact(MEASUREMENT_RULES)
        if fact is None:
            return
        self.add(ONLY, fact)
