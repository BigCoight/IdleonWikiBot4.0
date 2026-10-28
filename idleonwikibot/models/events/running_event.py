"""The event a build runs: its server key, its epochs, its names and its pity."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class EventEpoch(Model):
    """A time the event's status test compares the clock with."""

    #: Milliseconds since 1970, UTC.
    epoch: int
    #: The comparison it sits in, as the code writes it. Which epoch is the
    #: start and which the end is this test's to say.
    test: str


class EventJackpotPityStart(Model):
    """A value the jackpot pity count (``OptionsListAccount[344]``) is set to."""

    value: Numeric
    #: ``<behaviour>.<block>`` that sets it.
    set_in: str


class RunningEvent(Model):
    """What one build's code says about the event it runs.

    Read off the code (``facts.events.event_state``): the status block
    ``_customBlock_eventStatus``, the ``Event_*`` branches of
    ``_customBlock_RunCodeOfType`` (from 1.09a) and the assignments to
    ``OptionsListAccount[344]``. One row per build, keyed ``running``.
    """

    key: str = "running"
    #: The ``EventActive`` server values the status test accepts.
    server_keys: list[str] = []
    epochs: list[EventEpoch] = []
    #: Each ``Event_*`` key and the literal its branch returns; empty in a
    #: build older than the branches.
    names: dict[str, str] = {}
    pity_starts: list[EventJackpotPityStart] = []
    #: ``<behaviour>.<method>`` where the pity count is lowered by one.
    pity_counts_down_in: list[str] = []

    class Meta:
        match_on = "key"
        hide = ("key", "server_keys")

    def render(self) -> str:
        return ", ".join(self.server_keys) or "no event"
