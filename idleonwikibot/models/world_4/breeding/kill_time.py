"""Kills that hand time to another screen, and what that screen spends the time on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class KillTimeSkip(Model):
    """A talent whose kills roll for extra time on another screen.

    ``MonsterKill`` runs ``AFKcode(afk, seconds)`` when talent ``talent`` is
    learnt, its enhancement is on, and a roll below ``chance`` lands.
    """

    talent: Count
    chance: float
    #: The ``AFKcode`` key: which screen's elapsed time grows.
    afk: str
    seconds: float

    def render(self) -> str:
        return f"talent {self.talent}: {self.chance:g} chance of {self.seconds:g} s on {self.afk}"


class KillTime(Model):
    """Every kill clause above, and where its time goes."""

    skips: list[KillTimeSkip] = []
    #: Each ``AFKcode`` key's spends: every value its screen adds the elapsed
    #: time to, as the code writes the target (``OptionsListAccount[87]``).
    spends: dict[str, list[str]] = {}
    #: Where ``MonsterKill`` is called, as ``<behaviour>.<method>``.
    callers: list[str] = []

    def render(self) -> str:
        return f"{len(self.skips)} skips, called from {', '.join(self.callers)}"
