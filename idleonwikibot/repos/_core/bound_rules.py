"""The repository kinds of a :class:`Rule` whose game terms are bound to a row's fields, run on a fresh account:
``Mode.HOLDS``, a yes or no on each row, and ``Mode.VALUED``, a number on each row or once.

The kind's ``build`` is written once, here; :func:`bound` binds a row's fields for these kinds and for a
picked choice (:mod:`repos._core.picked`).
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.models._core.rule_price import RuleTest, RuleValue
from idleonwikibot.repos._core.declared import Declared
from idleonwikibot.repos._core.rule_declaration import Mode
from idleonwikibot.repos._core.rule_runs import environment


def bound(row: Model, terms: tuple[tuple[str, str], ...]) -> dict[str, GameValue] | None:
    """Each game term bound to its field of ``row`` (``(term, field)`` pairs); None where any field is empty."""
    found: dict[str, GameValue] = {}
    for term, name in terms:
        value = field_value(row, name)
        if isinstance(value, (int, float, str)):
            found[term] = value
    return found if len(found) == len(terms) else None


class HoldsRepo(Declared[RuleTest]):
    """A yes-or-no rule's answer on each row of another repository (a :class:`Rule`, ``Mode.HOLDS``)."""

    mode = Mode.HOLDS

    def build(self) -> None:
        declared = self.declared
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self)
        for key, row in self.over.items():
            terms = bound(row, declared.terms)
            if terms is None:
                continue
            try:
                holds = rule.holds(built, terms)
            except RuleRefused as error:
                self.refused(f"row {key}", error)
                continue
            self.add(key, RuleTest(fact=declared.fact.name, rule=declared.rule, row=key, holds=holds))


class ValuedRepo(Declared[RuleValue]):
    """A rule's number on each row of another repository, or once with no ``over`` (a :class:`Rule`,
    ``Mode.VALUED``), keyed by the row or by the rule's name; run with the save slots :meth:`given` sets,
    none by default (a case a page shows, such as an item owned)."""

    mode = Mode.VALUED

    def build(self) -> None:
        declared = self.declared
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        built = environment(self).with_slots(self.given())
        none: dict[str, GameValue] = {}
        rows = [(declared.rule, none)] if declared.over is None else [
            (key, terms) for key, row in self.over.items() if (terms := bound(row, declared.terms)) is not None]
        for key, terms in rows:
            try:
                value = rule.number(built, terms)
            except RuleRefused as error:
                self.refused(f"row {key}", error)
                continue
            self.add(key, RuleValue(fact=declared.fact.name, rule=declared.rule, row=key, value=value))

    def given(self) -> Mapping[tuple[str, tuple[int | str, ...]], GameValue]:
        return {}
