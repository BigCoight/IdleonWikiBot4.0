"""The bonus keys each stamp book can point at."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.stamps.stamp_bonus_index import StampBonusIndex
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import stamp_books
from idleonwikibot.repos._core.places import Place


class StampBonusIndexRepo(Repository[StampBonusIndex]):
    """`StampBonusIndex`, keyed by book and position.

    The section is three lists and names none of them, so the books come from
    `overrides/tables/item_tables.toml` by position -- the same table and the same
    order `StampDescriptionRepo` reads, because a second list of book names is a
    second list to go stale. A fourth list appearing is reported rather than
    numbered.

    Keyed by ``book:index`` and not by the keyword: ``Filler`` appears in more
    than one book, and keying on the word would lose every repeat to a
    collision.
    """

    books = Section(Texts, "StampBonusIndex")
    place = Place("Stamps", plumbing=True)

    def build(self) -> None:
        books = stamp_books()
        groups = self.books
        if len(groups) != len(books):
            self.version.problem(
                f"StampBonusIndex holds {len(groups)} list(s) but "
                f"overrides/tables/item_tables.toml names {len(books)} stamp book(s): "
                f"{', '.join(books)}"
            )
        for position, keys in groups.items():
            if position >= len(books):
                self.version.problem(
                    f"StampBonusIndex[{position}] has no book name; add one to "
                    f"overrides/tables/item_tables.toml"
                )
                continue
            book = books[position]
            for index, bonus in enumerate(keys.values):
                self.add(
                    f"{book}:{index}",
                    StampBonusIndex(book=book, index=index, bonus=bonus),
                )
