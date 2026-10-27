"""ServerVarHistory."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.server_var_reading import ServerVarReading
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section the server pass writes the readings as.
HISTORY = "_server_vars_history"


class ServerVarHistoryRepo(Repository[ServerVarReading]):
    """Every reading of the server variables, oldest first, keyed by the moment it was taken."""

    sections = (HISTORY,)
    place = Place("Server")

    def build(self) -> None:
        for reading in self.section(HISTORY)["readings"]:
            try:
                row = ServerVarReading(**reading)
            except ValueError as error:
                self.version.problem(f"{HISTORY} {reading.get('taken')}: {error}")
                continue
            self.add(row.taken, row)
