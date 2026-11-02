"""The stored stat formulas by ``<block>.<key>``, with their terms, and the leaves a stat reaches through them."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from pydantic import BaseModel

from idleonwikibot.core.bonuses.terms import Term, code_percent, code_terms, rule_code
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import rule_of


@dataclass(frozen=True, slots=True)
class Leaf:
    """A term reached from a stat, through the stats it was found in."""

    term: Term
    #: The stats between the one asked about and the term, nearest first.
    via: tuple[str, ...] = ()


@dataclass
class Formulas:
    """The stored stat formulas, by ``<block>.<key>``, with their terms.

    Built from the ``stat_formulas`` fact's record.
    """

    rules: dict[str, Mapping[str, Any]]
    refused: dict[str, str] = field(default_factory=dict)
    #: Each block that hands a key it has no branch for on to another block (``Holes`` to ``Holes2``).
    hands_on: dict[str, str] = field(default_factory=dict)
    _terms: dict[str, list[Term]] = field(default_factory=dict, repr=False)

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> Formulas:
        rules: dict[str, Mapping[str, Any]] = {}
        for block, branches in record["blocks"].items():
            for key, rule in branches.items():
                rules[f"{block}.{key}"] = rule
        return cls(rules=rules, refused=dict(record.get("refused", {})), hands_on=dict(record.get("hands_on", {})))

    @classmethod
    def read(cls, *records: BaseModel | None) -> Formulas:
        """The formulas of a formulas fact's records (`STAT_FORMULAS`, `SCREEN_FORMULAS`), joined in order;
        a build without one reads the rest."""
        return cls.joined(*(cls.from_record(one.model_dump()) for one in records if one is not None))

    @classmethod
    def joined(cls, *parts: Formulas) -> Formulas:
        """Several records' formulas as one, a later part's block replacing an earlier one's of its name:
        the stats a screen or an event computes inline, read like the stat blocks' own."""
        out = cls(rules={})
        for one in parts:
            blocks = {rule.partition(".")[0] for rule in one.rules}
            out.rules = {rule: code for rule, code in out.rules.items() if rule.partition(".")[0] not in blocks} | one.rules
            out.refused |= one.refused
            out.hands_on |= one.hands_on
        return out

    def rule_of(self, block: str, key: str) -> str | None:
        """The stored rule a call of ``block`` with ``key`` runs (``Holes.GambitBonuses`` is
        ``Holes2.GambitBonuses``, `hands_on`), or None."""
        return rule_of(self.rules, self.hands_on, block, key)

    def block(self, name: str) -> list[str]:
        """The rules of the block ``name`` (``TotalStats.STR``, ... for ``TotalStats``)."""
        return [rule for rule in self.rules if rule.partition(".")[0] == name]

    def code(self, rule: str) -> str:
        """The rule's code, as one function body (`rule_code`)."""
        return rule_code(self.rules[rule])

    def percent(self, stat: str) -> frozenset[Term]:
        """The stat's terms that only multiply it by a percentage."""
        return code_percent(self.code(stat))

    def terms(self, stat: str) -> list[Term]:
        """The stat's own terms, other stats included as calls."""
        if stat not in self._terms:
            self._terms[stat] = code_terms(self.code(stat))
        return self._terms[stat]

    def reference(self, term: Term) -> str | None:
        """The stat a call term asks for, or None if it is not a stat.

        ``SkillStats("AllEfficiencies")`` is the rule ``SkillStats.AllEfficiencies``;
        a block with no dispatch is its own rule, ``CritChance()`` is
        ``CritChance.CritChance``. A call whose first argument names no stored
        rule is a term (``Summoning("VotingBonusz", 7, 0)``, where Summoning has
        no ``VotingBonusz`` stat, is a row lookup).
        """
        if term.kind != "call":
            return None
        if term.args and isinstance(term.args[0], str):
            key = self.rule_of(term.name, term.args[0])
            if key is not None:
                return key
        if term.args and isinstance(term.args[0], int | float) and not isinstance(term.args[0], bool):
            # A block chosen by a number: ExpMulti(5) is the rule ExpMulti.5.
            key = f"{term.name}.{term.args[0]:g}"
            if key in self.rules:
                return key
        whole = f"{term.name}.{term.name}"
        return whole if whole in self.rules else None

    def leaves(self, stat: str, stop: Callable[[Term], bool] | None = None) -> list[Leaf]:
        """Every term the stat reaches, following other stats; each term once,
        through the shortest chain. A stat that reaches itself is not followed
        again.

        Args:
            stop: Says a call is a row lookup and not a stat, whatever rule
                its first argument names (``Holes("B_UPG", 49)`` is building
                49). Such a call is a leaf.
        """
        found: dict[Term, Leaf] = {}
        queue: list[tuple[str, tuple[str, ...]]] = [(stat, ())]
        visited = {stat}
        while queue:
            current, via = queue.pop(0)
            for term in self.terms(current):
                target = None if stop is not None and stop(term) else self.reference(term)
                if target is not None:
                    if target not in visited:
                        visited.add(target)
                        queue.append((target, (*via, target)))
                    continue
                if term not in found:
                    found[term] = Leaf(term, via)
        return list(found.values())
