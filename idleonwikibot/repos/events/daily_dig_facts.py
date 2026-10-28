"""The Daily Dig's treasure kinds."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import as_record
from idleonwikibot.facts.events.daily_dig import DAILY_DIG
from idleonwikibot.models.events.daily_dig_kind import DailyDigKind
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DailyDigFacts(Repository[DailyDigKind]):
    """`_customblocks.daily_dig`, one row per kind, keyed by kind."""
    place = Place("Events")

    def build(self) -> None:
        found = self.fact(DAILY_DIG)
        if found is None:
            return
        for kind in found.kinds:
            try:
                row = DailyDigKind.model_validate({**as_record(kind), "kind_field": found.kind_field})
            except ValueError as error:
                self.version.problem(f"{DAILY_DIG.name} kind {kind.kind}: {error}")
                continue
            self.add(str(row.kind), row)
