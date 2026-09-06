"""Orion and Poppy upgrades, and how one is read out of an ``Owlz`` row."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, MaybeNumeric, Numeric

#: The game writes an absent unlock requirement as a word, and uses the same
#: word in the bonus column for an upgrade whose effect is only described in
#: prose.
NO_UNLOCK = "Nah"


class OwlUpgrade(Model):
    """One upgrade from the Owlz table.

    Orion's are rows 0-8 and Poppy's the rest, but the row shape is identical, so
    one model serves both. The name column packs two parts with a ``|``.

    Three of the seven need work before they are usable -- the name is split on
    its pipe, and an absent unlock and an absent bonus are both the word ``Nah``
    rather than a value -- so :func:`upgrade_from_row` overrides those three and
    lets the row supply the other four. They still declare their column, because
    which column a field came from is worth stating whoever does the reading.

    :attr:`bonus` is the short form and :attr:`description` the sentence:
    ``+{% Class XP`` against *Gain a permanent bonus in the real game*. Ten of
    the 29 rows say ``Nah`` in the short column and are described in prose only,
    which is why an empty bonus is ordinary here rather than a gap.
    """

    name: DisplayText = column(0)
    #: The developer's notes: `COST`.
    cost: Numeric = column(1)
    #: The developer's notes: `COST EXPONENT`.
    cost_exponent: Numeric = column(2)
    unlock: MaybeNumeric = column(3)
    bonus: DisplayText = column(4)
    description: DisplayText = column(5)
    x2: Numeric = column(6)

    class Meta:
        match_on = "name"
        # Keyed by the upgrade's number, and the game gives it a name.
        title = "name"

    def render(self) -> str:
        return self.name


def upgrade_from_row(row: list[str]) -> OwlUpgrade:
    """One upgrade from one ``Owlz`` row.

    Every value here is a string straight out of the row, and the model's
    validators are what turn them into numbers. The two that need work first are
    passed in; the rest come from the columns the model declares.

    Raises:
        ValueError, IndexError: If the row is short or a column will not coerce.
    """
    return OwlUpgrade.from_row(
        row,
        # The name column joins two parts with a pipe.
        name=row[0].replace("|", " "),
        unlock=0 if row[3] == NO_UNLOCK else row[3],
        # An upgrade with no short bonus carries the game's own word for it.
        # Publishing `Nah` would put it on a page as though it were the bonus.
        bonus="" if row[4] == NO_UNLOCK else row[4],
    )
