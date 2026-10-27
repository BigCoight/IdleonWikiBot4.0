"""The bonus text for every stamp in one book."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class StampDescription(Model):
    """One stamp book's list of bonuses, in stamp order.

    The game keeps these apart from the stamps themselves: `StampDescriptions`
    is three bare lists of text and nothing in it says which book is which or
    which stamp a line belongs to. Both are worked out from the stamp's id --
    see `overrides/tables/item_tables.toml` and `StampItem`.

    The `{` in a line is where the stamp's current value is substituted at
    display time. It is left in place: replacing it here would mean picking a
    level, and the wiki template does the substitution itself.
    """

    descriptions: list[DisplayText]

    def render(self) -> str:
        return f"{len(self.descriptions)} stamps"
