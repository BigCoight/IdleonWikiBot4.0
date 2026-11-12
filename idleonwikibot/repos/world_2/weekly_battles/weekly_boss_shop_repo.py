"""The weekly boss shop."""

from __future__ import annotations

from idleonwikibot.facts.world_2.weekly_battles.weekly_shop_books import (
    WEEKLY_SHOP_BOOKS,
    WeeklyShopBook,
)
from idleonwikibot.models._core.plain_values import Figures, Texts
from idleonwikibot.models.world_2.weekly_battles.weekly_boss_shop import WeeklyBossShop
from idleonwikibot.models.world_2.weekly_battles.weekly_shop_section import (
    WeeklyShopSection,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection, Value
from idleonwikibot.repos._core.places import Place

#: The section's two groups, in order.
SECTIONS_IN_ORDER = (WeeklyShopSection.UI, WeeklyShopSection.Items)

#: The item a talent book row hands out (``WeeklySHOP[1][row][2]``).
BOOK_ITEM = "TalentBook"


class WeeklyBossShopRepo(Repository[WeeklyBossShop]):
    """`WeeklySHOP`, keyed by the purchasable's name.

    A talent book row carries its talent and levels from the purchase
    (`WEEKLY_SHOP_BOOKS`), matched by its place among the items; the talent is
    ``TalentOrder`` at the book's slot, as the game reads every book.
    """

    halves = GroupedSection(Texts, "WeeklySHOP")
    talent_order = Value(Figures, "TalentOrder")
    place = Place("Weekly Battles")

    def build(self) -> None:
        groups = self.halves
        if len(groups) != len(SECTIONS_IN_ORDER):
            self.version.problem(
                f"WeeklySHOP holds {len(groups)} group(s); this repository knows "
                f"{len(SECTIONS_IN_ORDER)}, and the group's position is the only "
                f"thing that says which half of the shop a row belongs to"
            )
        books = self._books()
        for held in groups:
            group, rows = held.position, held.rows
            if group >= len(SECTIONS_IN_ORDER):
                continue
            items = SECTIONS_IN_ORDER[group] is WeeklyShopSection.Items
            for position, row in rows.items():
                book = books.pop(int(position), None) if items else None
                try:
                    entry = WeeklyBossShop.from_row(
                        row.values, section=SECTIONS_IN_ORDER[group], **self._book_fields(book))
                except ValueError as error:
                    self.version.problem(f"WeeklySHOP[{group}] row {position}: {error}")
                    continue
                if str(entry.internal_name).startswith(BOOK_ITEM) and book is None:
                    self.version.problem(
                        f"WeeklySHOP[{group}] row {position} ({entry.name}) sells a talent book "
                        f"the purchase gives no book branch for")
                self.add(str(entry.name), entry)
        for left in books:
            self.version.problem(f"the purchase gives a talent book for item row {left}, which WeeklySHOP has not got")

    def _books(self) -> dict[int, WeeklyShopBook]:
        """Each item row's book from the purchase, by the row; none on a build without the fact."""
        fact = self.fact(WEEKLY_SHOP_BOOKS)
        return {one.row: one for one in fact.books} if fact is not None else {}

    def _book_fields(self, book: WeeklyShopBook | None) -> dict[str, int | None]:
        """A book row's talent and levels; a slot past ``TalentOrder``'s end is reported."""
        if book is None:
            return {}
        order = self.talent_order.values
        if not 0 <= book.slot < len(order):
            self.version.problem(f"the shop's book slot {book.slot} is past the end of TalentOrder")
            return {}
        return {"book_talent": int(order[book.slot]), "book_least_level": book.least_level,
                "book_most_level": book.most_level}
