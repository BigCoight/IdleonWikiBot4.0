"""Which rules a skill's EXP is worked out by, followed from the code that grants it."""

from __future__ import annotations

from collections.abc import Iterable

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.terms import code_terms


def named_rules(formulas: Formulas, codes: Iterable[str]) -> set[str]:
    """The stored rules the codes call (``giveEXP``'s arguments, for one skill)."""
    return {rule for code in codes for term in code_terms(code) if (rule := formulas.reference(term)) is not None}


def rules_followed(formulas: Formulas, rules: Iterable[str]) -> set[str]:
    """The rules, every rule they call, and theirs. One the build does not hold is left out."""
    todo, followed = list(rules), set[str]()
    while todo:
        rule = todo.pop()
        if rule in followed or rule not in formulas.rules:
            continue
        followed.add(rule)
        todo += [called for term in formulas.terms(rule) if (called := formulas.reference(term)) is not None]
    return followed
