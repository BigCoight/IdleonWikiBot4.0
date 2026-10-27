"""The Slab's loose constants: what it does not count."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class SlabRules(Model):
    """The Slab's loose constants: what it does not count.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: Items the Slab skips when counting what has been found.
    ignored_items: list[str]
    #: Items taken out of the found list once, on loading, as no longer counted.
    removed_items: list[str]

    def render(self) -> str:
        return "SlabRules"
