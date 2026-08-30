"""One piece of ninja equipment."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText

#: How wide a row is when the game omits its last column. Hats and the two
#: hand-slot kinds ship five columns; charms, gemstones and symbols ship six.
SHORT_ROW = 5


class NinjaItem(Model):
    """A row of ``NjEQ``, which is every kind of ninja gear in one table.

    **The key is the picture's filename.** All 87 keys -- ``NjItem0``,
    ``NjTrP4``, ``NjGem2`` -- are the stem of a file the game ships, so the
    picture for a row needs no binding and no family: the game has already said
    which image belongs to which row.

    **Four of the six columns are not named, and are not guessed at.** The
    columns do not mean the same thing from one kind to the next: column 3 is a
    sentence on a hat and a number on a charm, and column 5 is a number on a
    gemstone and the bonus text on a pristine charm. What the bundle actually
    does with each is recorded on the field. Column 4 is the game's own
    ``filler`` on every hat.
    """

    #: The key, which is also the stem of this row's picture.
    internal_name: str

    #: The item's kind. The game tests this directly -- ``1 == NjEQ[key][0]``
    #: selects the hand-slot kinds -- and it partitions the table exactly along
    #: the six filename prefixes.
    kind: Count = column(0)

    #: Read two ways in the bundle: as the hat's picture number, in
    #: ``"NjHat" + NjEQ[key][1]``, and as a test that separates a glove from a
    #: weapon, in ``0 == NjEQ[key][1]``. One name cannot be true of both.
    x1: str = column(1)

    name: DisplayText = column(2)

    #: A sentence on a hat; a number on everything else. Part of the gemstone
    #: bonus, which the game computes as ``NjEQ[key][3] + NjEQ[key][5] * ...``.
    x2: str = column(3)

    #: ``filler`` on every hat; a number on a glove or weapon; a sentence on a
    #: charm, gemstone or symbol.
    x3: str = column(4)

    #: Absent on the five-wide rows, where it reads ``None`` rather than the row
    #: being refused -- refusing would drop 28 of the 87. The other half of the
    #: gemstone bonus above, and the bonus text on a pristine charm.
    x4: str | None = column(5)

    class Meta:
        match_on = "internal_name"

    def render(self) -> str:
        return f"{self.internal_name}: {self.name}"
