"""The talent books the Weekly Battles shop sells, by the shop row that sells them.

The purchase gives each row its own branch; a book's is a ``TalentBook1`` whose
quantity is the packed book code (:mod:`core.extract.packed_codes`)::

    this._DN2 == 2 ? DummyText2 = "" + GiveItem("TalentBook1", round("3655" + random.randomInt(1, 25) * 4))

``"3655"`` is the width of the slot's number (3), the slot (655), and the
level, drawn as ``4 * randomInt(1, 25)``: 4 to 100. **The slot is not the talent**:
the game reads the talent as ``TalentOrder[slot]`` (slot 657 is talent 615), so
this records the slot and the repository looks it up.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A row's branch when it gives a talent book.
BOOK = ('this._DN2 == $row ? DummyText2 = "" + GiveItem("TalentBook1", round($code'
        " + random.randomInt($low, $high) * $step)) : $_")


class WeeklyShopBook(Model):
    """One of ``WeeklyShopBooksRecord.books``: the item row it is, the book's slot, its level range."""

    #: The row's place among the shop's items (``WeeklySHOP[1][row]``).
    row: int
    #: The book's tab slot; the talent is ``TalentOrder[slot]``.
    slot: int
    least_level: int
    most_level: int


class WeeklyShopBooksRecord(Model):
    """The ``weekly_shop_books`` record."""

    books: list[WeeklyShopBook]


def _book(found: dict[str, Json]) -> Json:
    """One branch's book, its code unpacked: the width digit, then the slot.

    Raises:
        FactNotFound: If the code is not a width digit and that many digits.
    """
    code, step = dug(found["code"], str), dug(found["step"], int)
    width = int(code[0]) if code[:1].isdigit() else 0
    if width == 0 or len(code) != 1 + width or not code[1:].isdigit():
        raise FactNotFound(f"the shop's book code {code!r} is not a width digit and a slot number")
    return {"row": found["row"], "slot": int(code[1:]),
            "leastLevel": step * dug(found["low"], int), "mostLevel": step * dug(found["high"], int)}


def _record(holes: dict[str, Json]) -> Record:
    return {"books": [_book(table(one)) for one in entries(holes, "books")]}


WEEKLY_SHOP_BOOKS = Fact(
    name="weekly_shop_books",
    at=WHOLE_FILE,
    about="the talent books the Weekly Battles shop sells: each row's book slot and level range",
    read=Pieces(
        anchor=Screen((Name("WeeklySHOP"), Name("DummyNumber2"))),
        pieces=(Each(BOOK, into="books"),),
        holes={"row": Int(), "code": Text(), "low": Int(), "high": Int(), "step": Int()},
        record=_record,
    ),
    gives=WeeklyShopBooksRecord,
    place=Place("Weekly Battles"),
)
