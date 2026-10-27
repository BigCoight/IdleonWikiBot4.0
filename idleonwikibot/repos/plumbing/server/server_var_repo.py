"""ServerVar."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.server_var import ServerVar
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section the server pass writes the `_vars` document as.
VARS = "_server_vars"


class ServerVarRepo(Repository[ServerVar]):
    """Every server variable, keyed by its name, as the server last held it for this build."""

    sections = (VARS,)
    place = Place("Server")

    def build(self) -> None:
        payload = self.section()
        for name, value in sorted(payload["fields"].items()):
            try:
                row = ServerVar(
                    name=name,
                    value=value,
                    taken=payload["taken"],
                    updated=payload.get("updated"),
                )
            except ValueError as error:
                self.version.problem(f"{VARS} {name}: {error}")
                continue
            self.add(name, row)

    def is_placeholder(self, key: str, value: ServerVar) -> bool:
        """Never. A name is the server's own key, and ``Test`` is one of them.

        The shared rule reads ``Test`` as padding and drops it from the keyed
        view; here it is a variable the server holds like any other.
        """
        return False
