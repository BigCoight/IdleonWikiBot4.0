"""Each bonus as the pages list it: `BonusEntryRepo`'s row joined with its told name, system, family and
page (`BonusRows`), its row's picture (`RowPictures`) and, for a worn item, the item's row.

Declared as a :class:`~idleonwikibot.repos._core.joined_view.JoinedView`: built for the build being sent,
never exported, so the wiki's names never reach the changelog.
"""

from __future__ import annotations

import re

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.exported_data import exported_dump
from idleonwikibot.models.items.item import Item
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos._core.row_paths import number_at
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.views.picture_index import RowPictures
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows

#: The game's picture of a bit, drawn in its font, and the word a page writes for it.
BIT_MARK = re.compile(r"\s*₣")
BITS = " Bits"


def bonus_text(entry: BonusEntry) -> str:
    """The game's words for the bonus, a bit's picture written as the word; "" for a worn item's, which
    a page writes from the stats it adds (`subjects/_core/bonus_shown.py`)."""
    return BIT_MARK.sub(BITS, entry.text).strip()


class WornStat(Model):
    """One stat the game totals over what is worn, and the amount a worn item adds to it."""

    label: str
    amount: float


class BonusListingRow(BonusEntry):
    """A bonus with how the pages list it, its picture and the item it is, where worn."""

    #: The name the pages list it by, told apart from others sharing it (`BonusRows`).
    listed_name: str | None = None
    base: str | None = None
    system: str | None = None
    family: str | None = None
    page: str | None = None
    #: The wiki's file of its row's picture, and the item ``{{ItemDisplay}}`` draws it by.
    picture: str | None = None
    picture_item: str | None = None
    #: The item's row, for a bonus a stat sums over what is worn.
    worn_item: Item | None = None

    def derived(self) -> dict[str, object]:
        """Beside the curve's growth: ``item``, the name the bonus had before it was told apart, where
        telling apart changed it; ``icon``, ``item`` where its item's hover card draws it. A worn item is
        one of hundreds a stat's list draws: its name is plain text, a card each would fill the page's
        include size."""
        told = {"item": self.base if self.base is not None and self.base != self.listed_name else "",
                "icon": "item" if self.picture_item and not self.worn else ""}
        return super().derived() | {name: value for name, value in told.items() if value}

    @property
    def words(self) -> str:
        """The game's words for the bonus (`bonus_text`)."""
        return bonus_text(self)

    @property
    def worn_stats(self) -> list[WornStat]:
        """What a worn item with no words of its own adds to the stats the game totals over what is
        worn, in the order ``bonus_terms.toml`` lists the totals, each label once; none for any other bonus."""
        if self.text or not self.worn or self.worn_item is None:
            return []
        row = exported_dump(self.worn_item)
        found: dict[str, float] = {}
        for total in equipment_totals():
            amount = number_at(row, total.field)
            if amount:
                found.setdefault(total.label, amount)
        return [WornStat(label=label, amount=amount) for label, amount in found.items()]


class BonusListing(JoinedView[BonusListingRow]):
    """Each bonus `BonusEntryRepo` holds, by its key there, as the pages list it."""

    primary = BonusEntryRepo
    joins = (
        Join(BonusRows, rename={"name": "listed_name"}),
        Join(RowPictures, on="{repository}|{key}", rename={"file": "picture", "item": "picture_item"}),
        Join(ItemRepo, on="key", into="worn_item"),
    )
