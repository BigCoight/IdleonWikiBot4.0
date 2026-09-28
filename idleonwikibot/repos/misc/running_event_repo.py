"""The event a build runs."""

from __future__ import annotations

from idleonwikibot.models.misc.running_event import RunningEvent
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The records the facts pass writes the event's state under.
STATUS, NAMES, PITY = "event_status", "event_names", "jackpot_pity"


class RunningEventRepo(Repository[RunningEvent]):
    """`_customblocks.event_status`, `.event_names` and `.jackpot_pity`, as one row.

    A record the build lacks leaves its fields empty; `code_fact` reports it.
    """

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        if not self.version.has_section(FACTS):
            return
        status = code_fact(self, STATUS) or {}
        names = code_fact(self, NAMES) or {}
        pity = code_fact(self, PITY) or {}
        try:
            row = RunningEvent.model_validate(
                {
                    "server_keys": status.get("server_keys", []),
                    "epochs": status.get("epochs", []),
                    "names": {key: str(value) for key, value in names.get("names", {}).items()},
                    "pity_starts": pity.get("starts", []),
                    "pity_counts_down_in": pity.get("counts_down_in", []),
                }
            )
        except ValueError as error:
            self.version.problem(f"{type(self).__name__}: {error}")
            return
        self.add(row.key, row)
