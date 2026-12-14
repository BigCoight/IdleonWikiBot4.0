"""Terms of the game's formulas that are not bonuses, and how a key is compared.

A `working` entry of ``overrides/names/bonus_terms.toml`` names one kind of term
that is arithmetic, the player's own state or a progress count, so the bonus
report can tell "not a source" from "no source written down".
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass

from idleonwikibot.core.bonuses.terms import Argument, Term
from idleonwikibot.core.extract.game_values import JsonLike, is_entry

_NUMBER = re.compile(r"^-?\d+(\.0+)?$")


def as_key(value: Argument) -> str:
    """A key as text, a whole number without its decimals: a save read's index ``2.0`` is ``"2"``."""
    text = str(value)
    return str(int(float(text))) if _NUMBER.match(text) else text


def dispatches(dispatch: str, args: tuple[Argument, ...]) -> bool:
    """Whether a term's leading arguments are ``dispatch``: one value per argument,
    joined with ``,``, each a choice joined with ``|``, compared as keys.
    ``"BasketUpgQTY,1|99"`` is ``FarmingStuffs("BasketUpgQTY", 99, i)``, the market's second page."""
    wanted = dispatch.split(",")
    return len(args) >= len(wanted) and all(
        as_key(arg) in {as_key(one) for one in choice.split("|")} for arg, choice in zip(args, wanted, strict=False))


def field_values(row: JsonLike, path: str) -> list[tuple[JsonLike, int | None]]:
    """The values at ``path`` in a row, each with its list index if it is in one.
    Paths joined with ``:`` are one value, theirs joined (``group:position`` is ``"2:5"``)."""
    if ":" in path:
        parts = [field_values(row, one) for one in path.split(":")]
        return [(":".join(as_key(str(found[0][0])) for found in parts), None)] if all(parts) else []
    if path == "":
        return [(row, None)]
    head, _, rest = path.partition(".")
    if not is_entry(row):
        return []
    if head.endswith("[]"):
        items = row.get(head[:-2])
        listed = items if isinstance(items, Sequence) and not isinstance(items, str) else ()
        found: list[tuple[JsonLike, int | None]] = []
        for index, item in enumerate(listed):
            found.extend((value, index) for value, _ in field_values(item, rest))
        return found
    return field_values(row[head], rest) if head in row else []


@dataclass(frozen=True, slots=True)
class Working:
    """A kind of term that is not a bonus: arithmetic, a state, a progress count."""

    call: str = ""
    table: str = ""
    save: str = ""
    dispatch: str = ""
    #: The second index, where only one slot of the list is the state (``Menagerie[0][2]``).
    key: str = ""
    reason: str = ""
    #: The one rule whose reads this describes (``<block>.<branch>``); "" in every rule.
    rule: str = ""

    def reads(self, term: Term, rule: str = "") -> bool:
        """Whether ``term``, read in ``rule``, is this kind of term."""
        if self.rule and self.rule != rule:
            return False
        name = {"call": self.call, "table": self.table, "save": self.save}[term.kind]
        if not name or term.name != name:
            return False
        if self.dispatch and not dispatches(self.dispatch, term.args):
            return False
        return not self.key or (len(term.args) > 1 and as_key(term.args[1]) == as_key(self.key))
