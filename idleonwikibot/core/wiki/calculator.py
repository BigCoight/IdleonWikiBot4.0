"""A page calculator's parts as a data page carries them, for ``T.calculator`` to draw.

Each is a row made whole by its `Shown` row, never from a source row. A `Shown` row lists its calculator's inputs and outputs here; each output's formula is the bot's,
written from the game's rule (`core.wiki.rule_pricing`), and reads the inputs and earlier outputs by name.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.row import Row
from idleonwikibot.models._core.rule_price import RuleFormula


class CalculatorInput(Row):
    """A box the reader fills (``least`` up), or a tick box worth ``checked`` while ticked."""

    name: str
    label: str
    least: int = 0
    checked: float | None = None


class CalculatorOutput(Row):
    """A value worked out from the inputs: its ``id`` (a later formula reads it by that name), its
    label, its formula, and the formula in the page's words."""

    id: str
    label: str
    formula: str
    words: str


class RuleOutput(Row):
    """An output that is one rule: its formula written from the game's rule when the row is
    published (``core.wiki.rule_pricing.written_formula``), in the rule's page inputs, which boxes of the
    same names set."""

    id: str
    label: str
    formula: RuleFormula


def one_in_at(odds: str, rate: str) -> str:
    """One in how many tries a roll passes whose chance is the output ``odds``'s one-in figure
    multiplied by the box ``rate`` (the game's ``rand < rate * (1 / odds)``), never better than one
    in one, as the gadget's formula reading both by name."""
    return f"max(1, {odds} / {rate})"
