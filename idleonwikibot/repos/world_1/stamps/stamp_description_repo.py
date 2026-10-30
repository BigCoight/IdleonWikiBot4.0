"""The bonus text for every stamp, one entry per stamp book."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.stamps.stamp_description import StampDescription
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import stamp_books
from idleonwikibot.repos._core.places import Place


class StampDescriptionRepo(Repository[StampDescription]):
    """Stamp bonus text, keyed by the book it belongs to.

    The section is three lists of differing length and carries no names at all,
    so the books come from `overrides/tables/item_tables.toml` by position. A fourth
    list appearing would therefore have nowhere to go: that is reported rather
    than numbered, because a stamp book nobody has named is not something this
    can invent a name for.
    """

    books = Section(Texts, "StampDescriptions")
    place = Place("Stamps")
    ts_keyed = True

    def build(self) -> None:
        books = stamp_books()
        groups = self.books
        if len(groups) != len(books):
            self.version.problem(
                f"StampDescriptions holds {len(groups)} book(s) but "
                f"overrides/tables/item_tables.toml names {len(books)}: "
                f"{', '.join(books)}"
            )
        for index, lines in groups.items():
            if index >= len(books):
                self.version.problem(
                    f"StampDescriptions[{index}] has no book name; add one to "
                    f"overrides/tables/item_tables.toml"
                )
                continue
            self.add(books[index], StampDescription(descriptions=lines.values))
