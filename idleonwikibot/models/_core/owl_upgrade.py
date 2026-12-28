"""Orion and Poppy upgrades, and how one is read out of an ``Owlz`` row."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import DisplayText, MaybeNumeric, Numeric

#: The game writes an absent unlock requirement as a word.
NO_UNLOCK = "Nah"


class OwlUpgrade(Model):
    """One upgrade from the Owlz table.

    Orion's are rows 0-8 and Poppy's the rest, but the row shape is identical, so
    one model serves both. The name column packs two parts with a ``|``.

    Two of the columns need work before they are usable -- the name is split on
    its pipe, and an absent unlock is the word ``Nah`` rather than a value -- so
    :func:`upgrade_from_row` overrides those two and lets the row supply the
    rest. They still declare their column, because which column a field came
    from is worth stating whoever does the reading.

    **Column 4 is not the upgrade's.** Orion's and Poppy's side panels read it
    down the rows as a list of their own -- the feather or fish rate, then each
    shop's bonuses -- so ``+{% Class XP`` beside ``Bonuses of Orion`` is Orion's
    first bonus and not what that upgrade does. ``OrionBonusRepo`` and
    ``PoppyBonusRepo`` read it; this model does not.
    """

    name: DisplayText = column(0)
    #: The developer's notes: `COST`.
    cost: Numeric = column(1)
    #: The developer's notes: `COST EXPONENT`.
    cost_exponent: Numeric = column(2)
    unlock: MaybeNumeric = column(3)
    description: DisplayText = column(5)
    #: What each level adds: Poppy's panel writes `level * this` where the description
    #: has `{`. Orion's rows hold `0`.
    bonus_per_level: Numeric | None = column(6, late=True, default=None)

    class Meta:
        match_on = "name"
        # Keyed by the upgrade's number, and the game gives it a name.
        title = "name"

    def render(self) -> str:
        return self.name


class OrionUpgrade(OwlUpgrade):
    """One of Orion's upgrades, with the number its text is filled with.

    Orion's rows hold `0` in the per-level column; what fills an upgrade's `}`
    is kept in the game's code, and `OrionFillsFacts` reads it (`perLevel`, one
    per upgrade in row order). Joined here onto the upgrade it fills.
    """

    #: What one level adds where the description has `}`, from the game's code.
    #: `None` on a build extracted before that code fact existed.
    fill_per_level: Numeric | None = None

    class Meta(OwlUpgrade.Meta):
        #: The first upgrade costs its level's times over, and two cut every price, their own too.
        costs = (Cost(
            formula="{cost} * ifequal({place}, 0, L, 1) / (1 + ifequal({place}, 3, 10, ifequal({place}, 7, 20, 0)) * L / 100) "
                    "* pow({cost_exponent}, L)",
            currency="Feathers",
        ),)


class PoppyUpgrade(OwlUpgrade):
    """One of Poppy's upgrades: the pond's twelve, then the tar pit's."""

    class Meta(OwlUpgrade.Meta):
        #: The pond's first upgrade costs more by its level, and its fifth cuts every pond price, its own too.
        costs = (Cost(
            formula="ifless({place}, 12, {cost} * ifequal({place}, 0, 1 + L, 1) / (1 + ifequal({place}, 4, 10, 0) * L / 100) "
                    "* pow({cost_exponent}, L), L + {cost} * pow({cost_exponent}, L))",
        ),)


def upgrade_from_row(row: list[str]) -> PoppyUpgrade:
    """One of Poppy's upgrades from one ``Owlz`` row.

    Every value here is a string straight out of the row, and the model's
    validators are what turn them into numbers. The two that need work first are
    passed in by :func:`reworked`; the rest come from the columns the model
    declares.

    Raises:
        ValueError, IndexError: If the row is short or a column will not coerce.
    """
    return PoppyUpgrade.from_row(row, **reworked(row))


def reworked(row: list[str]) -> dict[str, object]:
    """The two columns of an ``Owlz`` row that need work before a model reads them.

    Raises:
        IndexError: If the row is too short to hold them.
    """
    return {
        # The name column joins two parts with a pipe.
        "name": row[0].replace("|", " "),
        "unlock": 0 if row[3] == NO_UNLOCK else row[3],
    }
