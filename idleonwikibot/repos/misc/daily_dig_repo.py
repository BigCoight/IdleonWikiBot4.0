"""The Daily Dig's treasure kinds."""

from __future__ import annotations

from idleonwikibot.models.misc.daily_dig_kind import DailyDigKind
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the dig under.
FACT = "daily_dig"


class DailyDigRepo(Repository[DailyDigKind]):
    """`_customblocks.daily_dig`, one row per kind, keyed by kind."""

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for kind in found["kinds"]:
            try:
                row = DailyDigKind.model_validate({**kind, "kind_field": found["kind_field"]})
            except ValueError as error:
                self.version.problem(f"{FACT} kind {kind.get('kind')}: {error}")
                continue
            self.add(str(row.kind), row)
