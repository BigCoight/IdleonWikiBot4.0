"""Terms of the game's formulas that are not bonuses, and how a key is compared.

A `working` entry of ``overrides/names/bonus_terms.toml`` names one kind of term
that is arithmetic, the player's own state or a progress count, so the bonus
report can tell "not a source" from "no source written down".
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from idleonwikibot.core.bonuses.terms import Argument, Term

_NUMBER = re.compile(r"^-?\d+(\.0+)?$")


def as_key(value: Argument) -> str:
    """A key as text, a whole number without its decimals: a save read's index ``2.0`` is ``"2"``."""
    text = str(value)
    return str(int(float(text))) if _NUMBER.match(text) else text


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
        # Compared as text: a save read's indexes are numbers.
        if self.dispatch and not (term.args and as_key(term.args[0]) == as_key(self.dispatch)):
            return False
        return not self.key or (len(term.args) > 1 and as_key(term.args[1]) == as_key(self.key))
