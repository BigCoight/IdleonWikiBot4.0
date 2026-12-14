"""What the wiki calls one of the game's ids."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model


class DecidedBy(StrEnum):
    """Which rule produced a name.

    Kept on the row rather than worked out again by a reader, so that a change
    in the *rule* is visible as a change in the data. A test can say how many
    names each rule accounts for, and a regression then shows up as a count
    moving rather than as one wrong string on a published page.
    """

    #: The string the game itself ships for the id.
    GAME = "game"
    #: A card, named after what it depicts. The item table calls all 278
    #: `DONTFILL`.
    CARD = "card"
    #: A name the wiki chose, because two ids ship the same one and a wiki has
    #: one page per title.
    OVERRIDE = "override"
    #: An item the item table names by a shared filler, named by the Spelunking
    #: haul the game counts it from.
    HAUL = "haul"


class DisplayName(Model):
    """One id and the name to print for it.

    Keyed by namespace and id together, because **the same id means different
    things in different namespaces** -- `Copper` is an ore node as a monster and
    Copper Ore as an item, and 52 ids are in both. So `key` is the pair, and it
    is what a row is matched on across versions.
    """

    #: ``item``, ``monster`` or ``npc``, joined to the id by a colon.
    key: str
    namespace: str
    internal_name: str
    display_name: str
    decided_by: DecidedBy

    class Meta:
        match_on = "key"
        hide = ("internal_name", "key")

    def render(self) -> str:
        return self.display_name
