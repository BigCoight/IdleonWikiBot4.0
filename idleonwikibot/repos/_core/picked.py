"""A rule that picks one of the game's named choices, run on each row of another repository."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.models._core.rule_price import RulePick
from idleonwikibot.repos._core.bound_rules import bound
from idleonwikibot.repos._core.declared import Declared


@dataclass(frozen=True, slots=True)
class Picked:
    """A rule that picks one of the game's named choices, run on each row of ``over``.

    The rule's arms are calls of ``method`` naming the choice (``setAnimation("green")``); each is
    bound to the name it passes. ``terms`` binds each game term the rule reads to a field of the
    row (``("CurrentMap", "map")``); a row with any of them empty has no choice and no row.
    """

    fact: Fact[Rules]
    rule: str
    over: type
    terms: tuple[tuple[str, str], ...]
    method: str


class PickedRepo(Declared[RulePick]):
    """A rule's choice on each row of another repository (:class:`Picked`)."""

    picked: ClassVar[Picked]

    def __init_subclass__(cls) -> None:
        super().__init_subclass__()
        Declared.wire(cls, cls.picked.over)

    def build(self) -> None:
        declared = self.picked
        rule = self.rule(declared.fact, declared.rule)
        if rule is None:
            return
        for key, row in self.over.items():
            terms = bound(row, declared.terms)
            if terms is None:
                continue
            try:
                picked = rule.pick(declared.method, terms)
            except RuleRefused as error:
                self.refused(f"row {key}", error)
                continue
            self.add(key, RulePick(fact=declared.fact.name, rule=declared.rule, row=key, picked=picked))
