"""Orion and Poppy upgrades, and how one is read out of an ``Owlz`` row."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import DisplayText, MaybeNumeric, Numeric

#: The game writes an absent unlock requirement as a word.
NO_UNLOCK = "Nah"


class OwlUpgrade(Model):
    """One upgrade from the Owlz table.

    Orion's are rows 0-8 and Poppy's the rest, but the row shape is identical, so
    one model serves both. The name column packs two parts with a ``|``.
    """

    name: DisplayText
    x0: Numeric
    x1: Numeric
    unlock: MaybeNumeric
    description: DisplayText
    x2: Numeric

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name


def upgrade_from_row(row: list[str]) -> OwlUpgrade:
    """One upgrade from one ``Owlz`` row.

    Validated from a dict rather than constructed: every value here is a string
    straight out of the row, and the model's validators are what turn them into
    numbers.

    Raises:
        ValueError, IndexError: If the row is short or a column will not coerce.
    """
    return OwlUpgrade.model_validate(
        {
            # The name column joins two parts with a pipe.
            "name": row[0].replace("|", " "),
            "x0": row[1],
            "x1": row[2],
            "unlock": 0 if row[3] == NO_UNLOCK else row[3],
            "description": row[5],
            "x2": row[6],
        }
    )
