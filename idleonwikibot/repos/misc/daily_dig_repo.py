"""The Daily Dig's treasure kinds."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import as_record
from idleonwikibot.facts.misc.daily_dig import DAILY_DIG
from idleonwikibot.models.misc.daily_dig_kind import DailyDigKind
from idleonwikibot.repos.base import Repository

#: The record the facts pass writes the dig under.
FACT = "daily_dig"


class DailyDigRepo(Repository[DailyDigKind]):
    """`_customblocks.daily_dig`, one row per kind, keyed by kind."""
    category = "Events"

    def build(self) -> None:
        found = self.fact(DAILY_DIG)
        if found is None:
            return
        for kind in found.kinds:
            try:
                row = DailyDigKind.model_validate({**as_record(kind), "kind_field": found.kind_field})
            except ValueError as error:
                self.version.problem(f"{FACT} kind {kind.kind}: {error}")
                continue
            self.add(str(row.kind), row)
