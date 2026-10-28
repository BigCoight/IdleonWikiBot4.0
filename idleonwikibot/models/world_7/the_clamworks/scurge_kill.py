"""The kill that gives Scurge EXP."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ScurgeKill(Model):
    """The game's rule (``facts.world_7.the_clamworks.scurge_kill``): killing the monster ``monster`` with the
    Scurgeworks open adds the Scurge EXP a kill gives."""

    monster: str

    def render(self) -> str:
        return f"Scurge EXP from killing {self.monster}"
