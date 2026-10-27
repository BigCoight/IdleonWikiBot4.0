"""The talent books the game hands out: which talent each is for, and to what level."""

from __future__ import annotations

from typing import Any

from pydantic import model_validator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models._core.types import Numeric


def book_slot(code: str) -> int | None:
    """The tab slot a packed book code names, or ``None`` where the code cannot say.

    The game packs a book into one number: a digit saying how many digits the
    slot's number takes, the number, then the level. ``3615100`` is slot 615;
    ``3`` alone, the head of a code whose talent is chosen when the game runs,
    names none.

    **The number is a slot, not a talent id.** The game reads the talent as
    ``TalentOrder[slot]`` -- the flat run of every tab's slots -- and the two
    agree for 590 of the 680 slots, which is what makes reading it as an id
    tempting. Slot 615 is Cash Money, talent 657; talent 615, Bored To Death,
    sits in slot 657.
    """
    if not code[:1].isdigit():
        return None
    width = int(code[0])
    number = code[1 : 1 + width]
    return int(number) if width and len(number) == width and number.isdigit() else None


def book_level(code: str) -> int | None:
    """The level a packed book code raises its talent's maximum to, where the code holds it.

    The digits after the talent's number: ``3617150`` is level 150. ``None`` for
    a code that ends at the talent (its level is computed) or names no talent.
    """
    if book_slot(code) is None:
        return None
    rest = code[1 + int(code[0]) :]
    return int(rest) if rest.isdigit() else None


class TalentBook(Model):
    """One place a talent's book comes from, and the level it gives.

    **A book sets a talent's maximum level; the talent has none of its own.**
    The levels here are what the book raises the maximum to. A random book has
    two: ``4 * randomInt(1, 25)`` is ``low`` 4 and ``high`` 100. A fixed book has
    both equal, and a book whose level the code computes in a way nothing
    bounds has neither -- an admitted gap, never a guess.

    ``reference``, ``name`` and ``named_by`` mean what they mean on an
    `ItemSource`: the reference identifies the source within its kind (a
    monster's key, a quest's internal name, a shop row, a code handler), the
    name is what a reader is shown, and ``named_by`` says which table gave it
    or why there is none.
    """

    kind: SourceKind
    reference: str = ""
    name: str = ""
    named_by: SourceNamedBy = SourceNamedBy.Unnamed
    #: The level the book gives, or its range.
    low: int | None = None
    high: int | None = None
    #: The odds of the book dropping, for a drop; through a shared table, the
    #: odds of that monster dropping it.
    chance: Numeric | None = None
    #: The shared drop table a drop reaches the book through, where it does.
    table: str = ""
    #: The price, for a shop row, in that shop's own currency.
    cost: Numeric | None = None
    #: Who gives a quest's reward: the NPC's name.
    giver: str = ""
    #: What adds to ``high`` without a top of its own, as the game words it: a
    #: bonus that grows with the player's progress (the Library's summoning win
    #: bonus). ``high`` is the level without it.
    more: str = ""
    #: What the code checks before a coded book is handed over (the
    #: ``talent_book_conditions`` fact): the monsters a kill drop needs, by name;
    #: the merit row it needs bought (shop = world, from 0; row from 0) and how
    #: much each purchase multiplies ``chance`` by, in percent; the island whose
    #: shop sells it, by the game's name (``TRASH``); the chat phrase that unlocks it.
    monsters: list[str] = []
    merit_shop: int | None = None
    merit_row: int | None = None
    per_purchase: Numeric | None = None
    island: str = ""
    phrase: str = ""
    #: The dream cloud, numbered as the game shows it, whose completion the
    #: book's range needs (the Liquid Shop's climbs need Dream Cloud #9).
    dream: int | None = None
    #: The item ``cost`` is paid in, where the shop takes more than one (the
    #: Liquid Shop's liquids, ``Liquid1``); ``cost`` is then the first purchase's.
    currency: str = ""
    #: The repository this was read out of, so a wrong book is traced to its route.
    origin: str = ""

    class Meta:
        match_on = "reference"
        hide = ("origin", "named_by", "merit_row", "reference")

    def render(self) -> str:
        level = f"{self.low}" if self.low == self.high else f"{self.low}-{self.high}"
        return f"{self.kind}: {self.name or self.reference} (level {level})"


class TalentBooks(Model):
    """Every book one talent comes from, and the highest level any gives."""

    talent: int
    name: str
    books: list[TalentBook] = []
    #: The highest level a book gives; ``None`` where no book's level is known.
    max_level: int | None = None

    class Meta:
        match_on = "talent"
        #: A changelog shows the highest book level a player can reach, not where each book drops.
        hide = ("books",)

    @model_validator(mode="before")
    @classmethod
    def _highest(cls, data: Any) -> Any:
        """``max_level`` from the books where it is not given."""
        if isinstance(data, dict) and data.get("max_level") is None:
            highs = [one.high if isinstance(one, TalentBook) else one.get("high") for one in data.get("books") or []]
            known = [int(one) for one in highs if one is not None]
            data = {**data, "max_level": max(known) if known else None}
        return data

    def render(self) -> str:
        return f"{self.name}: {len(self.books)} books, up to level {self.max_level}"
