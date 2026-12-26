"""Each bonus as the pages list it: `BonusEntryRepo`'s row joined with its told name, system, family and
page (`BonusRows`), its row's picture (`RowPictures`), the wiki's words where its screen draws none
(`BonusWordings`), its generated notes (`BonusNotes`) and, for a worn item, what it adds (`WornItemRepo`).

Declared as a :class:`~idleonwikibot.repos._core.joined_view.JoinedView`: built for the build being sent,
never exported, so the wiki's names never reach the changelog.
"""

from __future__ import annotations

import re

from pydantic import Field

from idleonwikibot.core.bonuses.text_effect import Mismatch
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models.items.worn_item import WornItem
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.views.picture_index import RowPictures
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows
from idleonwikibot.views.plumbing.bonus_index.bonus_notes import BonusNotes, LastOnly
from idleonwikibot.views.plumbing.bonus_index.bonus_wordings import (
    BonusWording,
    BonusWordings,
)
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import HiddenCap
from idleonwikibot.views.upgrade_caps import Cap

#: The words after a worn item's amounts where ``TotalStats`` skips its slot once a system's ``Gallery``
#: switch is on (`WornSlots.gated`), by the switch; a switch a build reads without words fails the page.
GATE_WORDS = {"GalleryBonusSystemON": "(not once the Gallery is unlocked)",
              "PremHatBonusesSystemON": "(not once the Hat Rack is unlocked)",
              "CapevineBonusesSystemON": "(not once the Cape Vine is unlocked)"}

#: The words after a worn item's amounts where it is summed inside a dungeon, as no other item is.
IN_DUNGEON = "(in a dungeon)"

#: What ``wording`` says of a row whose words are the wiki's, not the game's.
BOT_WORDS = "bot"

#: The game's picture of a bit, drawn in its font, and the word a page writes for it.
BIT_MARK = re.compile(r"\s*₣")
BITS = " Bits"


def bonus_text(entry: BonusEntry) -> str:
    """The game's words for the bonus, a bit's picture written as the word; "" for a worn item's, which
    a page writes from the stats it adds (`subjects/_core/bonus_shown.py`)."""
    return BIT_MARK.sub(BITS, entry.text).strip()


class CurveShown(Model):
    """A bonus's curve and fixed amount, as a page writes them."""

    curve: CountedCurve | None = None
    fixed: float | None = None


class WornAmount(Model):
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
    #: What the item adds where worn, for a bonus a stat sums over what is worn.
    worn_item: WornItem | None = None
    #: The wiki's words for a row whose screen draws none, and what its count is called.
    wiki_words: BonusWording | None = None
    #: Whether its system's ``{`` is the player's own save (`BonusRows`).
    reads_save: bool | None = None
    #: What its generated notes say (`BonusNotes`).
    summed: Mismatch | None = Field(default=None, exclude=True)
    multiplies: str | None = Field(default=None, exclude=True)
    last_only: LastOnly | None = Field(default=None, exclude=True)
    hidden_caps: list[HiddenCap] | None = Field(default=None, exclude=True)
    upgrade_caps: tuple[Cap, ...] | None = Field(default=None, exclude=True)

    class Meta(BonusEntry.Meta):
        # What the code reads, not what the bonus gives.
        hide = ("reads_save",)

    def derived(self) -> dict[str, object]:
        """Beside the curve's growth: ``wording``, ``bot`` where its words are the wiki's; ``item``, the name
        the bonus had before it was told apart, where telling apart changed it; ``icon``, ``item`` where its item's hover card draws it. A worn item is
        one of hundreds a stat's list draws: its name is plain text, a card each would fill the page's
        include size."""
        told = {"item": self.base if self.base is not None and self.base != self.listed_name else "",
                "icon": "item" if self.picture_item and not self.worn else "",
                "wording": BOT_WORDS if self.worded else ""}
        return super().derived() | {name: value for name, value in told.items() if value}

    @property
    def words(self) -> str:
        """The game's words for the bonus (`bonus_text`), the wiki's where it has none (`BonusWording.words`)."""
        own = bonus_text(self)
        return self.wiki_words.words(own) if self.wiki_words is not None else own

    @property
    def shown_curve(self) -> CurveShown:
        """Its curve and fixed amount as a page writes them: a row the wiki words as a switch is its
        bonus while on (``at``), no curve; a curve grows with the wiki's counter where it names one."""
        worded = self.wiki_words
        if worded is not None and self.worded and worded.at is not None and self.curve is not None:
            return CurveShown(curve=None, fixed=self.curve.curve.at(worded.at))
        curve = worded.counting(self.curve) if worded is not None else self.curve
        return CurveShown(curve=curve, fixed=self.fixed)

    @property
    def growth(self) -> str | None:
        """How its curve as a page writes it grows; None where it has none."""
        curve = self.shown_curve.curve
        return curve.growth if curve is not None and curve.growth else None

    @property
    def worded(self) -> bool:
        """Whether its words are the wiki's: the game draws none."""
        return self.wiki_words is not None and not bonus_text(self) and bool(self.wiki_words.text)

    @property
    def worn_stats(self) -> list[WornAmount]:
        """What a worn item with no words of its own adds to the stats the game totals over what is
        worn, in `WornStat`'s order; none for any other bonus."""
        if self.text or not self.worn or self.worn_item is None:
            return []
        return [WornAmount(label=stat.label, amount=amount) for stat, amount in self.worn_item.amounts.items()]

    @property
    def worn_when(self) -> list[str]:
        """When a worn item adds its amounts, where that is not always (`GATE_WORDS`, `IN_DUNGEON`).

        Raises:
            KeyError: If its slot's switch has no words.
        """
        worn = self.worn_item
        if worn is None:
            return []
        return ([GATE_WORDS[worn.gate]] if worn.gate is not None else []) + ([IN_DUNGEON] if worn.in_dungeon else [])


class BonusListing(JoinedView[BonusListingRow]):
    """Each bonus `BonusEntryRepo` holds, by its key there, as the pages list it."""

    primary = BonusEntryRepo
    joins = (
        Join(BonusRows, rename={"name": "listed_name"}),
        Join(RowPictures, on="{repository}|{key}", rename={"file": "picture", "item": "picture_item"}),
        Join(WornItemRepo, on="{repository}|{key}", into="worn_item"),
        Join(BonusWordings, on="{repository}|{key}", into="wiki_words"),
        Join(BonusNotes),
    )
