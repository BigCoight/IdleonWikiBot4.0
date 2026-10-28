"""The event a build runs."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import FACTS_SECTION, as_record
from idleonwikibot.facts.events.event_state import EVENT_NAMES, EVENT_STATUS, JACKPOT_PITY
from idleonwikibot.models.events.running_event import RunningEvent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class RunningEventFacts(Repository[RunningEvent]):
    """`_customblocks.event_status`, `.event_names` and `.jackpot_pity`, as one row.

    A record the build lacks leaves its fields empty, and is reported.
    """

    place = Place("Events")

    def build(self) -> None:
        if not self.version.has_section(FACTS_SECTION):
            return
        status = self.fact(EVENT_STATUS)
        names = self.fact(EVENT_NAMES)
        pity = self.fact(JACKPOT_PITY)
        try:
            row = RunningEvent.model_validate(
                {
                    "server_keys": status.server_keys if status else [],
                    "epochs": [as_record(one) for one in status.epochs] if status else [],
                    "names": dict(names.names) if names else {},
                    "pity_starts": [as_record(one) for one in pity.starts] if pity else [],
                    "pity_counts_down_in": pity.counts_down_in if pity else [],
                }
            )
        except ValueError as error:
            self.version.problem(f"{type(self).__name__}: {error}")
            return
        self.add(row.key, row)
