"""One event shop upgrade, with every edition of the shop that sold it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class EventShopEdition(Model):
    """One edition of the event shop that sold an upgrade, as that build sold it."""

    #: The first build that sold this edition, by its label.
    build: str
    #: The server key the event runs under (``EventActive``), or `None` where
    #: the build tests more than one.
    event: str | None = None
    #: The game's own name for the event (``Event_Game_Name``); `None` before
    #: 1.09a, which states none.
    event_name: DisplayText | None = None
    #: The edition as the wiki names it (``Summer Break 2025``), from
    #: `overrides/wiki/event_editions.toml` by its server key; `None` where the
    #: table names no edition for the key. The server key and the build label
    #: are the game's internal names and are never shown on the wiki.
    edition: str | None = None
    #: The upgrade's name in that build.
    name: DisplayText | None = None
    #: Event Points, in that build.
    price: Count | None = None
    #: The upgrade's place in that edition's lineup, from 0.
    position: Count

    def render(self) -> str:
        return f"{self.build} {self.event}: {self.price}"

    class Meta:
        hide = ("position",)


class EventShopHistory(Model):
    """An event shop upgrade and every edition that sold it, oldest first.

    **The index is the upgrade's identity; its name is not.** Upgrade 17 is
    ``Extra_Page`` at 22 points to 1.07 and ``Another_Page`` at 50 from 1.09a,
    with the same effect, so each edition keeps the name and price its own build
    gave it, and ``name`` is this build's.
    """

    #: The upgrade's number in `NinjaInfo[39]`.
    index: Count
    #: Its name in this build, or `None` where this build no longer has it.
    name: DisplayText | None = None
    editions: list[EventShopEdition] = []

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.name}: " + ", ".join(one.build for one in self.editions)
