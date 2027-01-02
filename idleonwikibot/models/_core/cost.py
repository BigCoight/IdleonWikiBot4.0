"""What a level of a row costs: the rule over the row's own fields, declared once on its model's ``Meta``."""

from __future__ import annotations

from collections.abc import Mapping
from string import Formatter

from pydantic import BaseModel, ConfigDict

#: The name a formula reads the row's place in its table by, from 0: the ``t`` the game's own rule takes.
PLACE = "place"


class Cost(BaseModel):
    """A row's cost, before any discount: what is paid, and how much at level ``L``.

    Reads:
        The model's own fields, by name; an unknown one is refused when the class is made. And ``{place}``,
        the row's place in its table from 0, for a rule that prices by it: its repository keeps every row.
    Gives:
        The row's formula, its total to the most levels, and the cost drawn whole.
    Use when:
        A row holds its cost in several columns (a base and a growth, a material).
    Not when:
        The cost needs another row or the player's state.
    Example:
        ``Cost(formula="floor({base_cost} * pow({cost_inc}, L))", paid_in="item", levels="max_level")``.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    #: In the calculator gadget's language, a field of the row in braces; one with no ``L`` is a price paid once.
    #: Where the game rounds a price down only below a limit, it is written rounded down: past the limit no
    #: figure shown holds the difference.
    formula: str = ""
    #: In place of a formula, the field holding the row's own: one its repository reads from each build's code.
    held: str | None = None
    #: The field holding the item paid; else ``currency`` names what every row is paid in, and is left empty
    #: where the row does not say.
    paid_in: str | None = None
    #: The id of the item ``paid_in`` numbers: ``Bone{}``.
    item: str = ""
    #: A field in braces where the row names its own.
    currency: str = ""
    #: The fields that only say the cost again (its first level's amount), drawn no more once the cost is.
    repeats: tuple[str, ...] = ()
    #: The field holding the most levels; ``None`` where the row has no end.
    levels: str | None = None
    label: str = "Cost per level"
    #: What the formula cannot hold (a value the server sets), said beneath it.
    note: str = ""

    @property
    def parts(self) -> tuple[str, ...]:
        """The fields the cost is made of, what is paid first."""
        named = [self.paid_in, *(name for _, name, _, _ in Formatter().parse(self.formula))]
        return tuple(dict.fromkeys((name for name in named if name and name != PLACE), True))

    @property
    def columns(self) -> tuple[str, ...]:
        """Every field the drawn cost says: its parts, its currency, and those that repeat it."""
        named = [name for _, name, _, _ in Formatter().parse(self.currency)]
        every = (*self.parts, self.held, *named, *self.repeats)
        return tuple(dict.fromkeys((name for name in every if name), True))

    @property
    def placed(self) -> bool:
        """Whether the cost follows the row's place in its table."""
        return f"{{{PLACE}}}" in self.formula

    def written(self, values: Mapping[str, str], formula: str = "") -> str:
        """The formula (or an earlier ``formula``) with each field's value in its place."""
        return (formula or self.formula).format_map(values)


def refuse_unknown(model: str, costs: tuple[Cost, ...], fields: frozenset[str]) -> None:
    """Refuses a cost naming a field ``model`` does not hold.

    Raises:
        TypeError: Naming the model, the cost and the fields.
    """
    for one in costs:
        unknown = [name for name in (*one.columns, one.levels) if name is not None and name not in fields]
        if unknown:
            raise TypeError(f"{model}.Meta: {one.label!r} names no field of the row: {unknown}")
