"""A game rule's price as a cost formula: the rule's own text, written over ``L``.

A rules fact holds the expression the game returns for the price of a level
(:mod:`facts.rules`). This module writes that expression in the calculator
gadget's language (:mod:`core.wiki.cost_formula`) for one row:

- the **level term** the caller names (``ArcadeUpg[t]``) is ``L``;
- every part that does not read the level is worked out from the caller's
  bindings and the row's arguments, as :mod:`core.logic.run_rule` runs it: a
  row lookup, a bonus held at what the caller binds, a branch the row decides;
- a branch the rule takes **on one exact level** (``100 == ArcadeUpg[t] ? 5``),
  tested before any other on the level, is a **flat step**: a price the rule
  names for that level alone, often in another currency, and kept out of the
  formula, so the gadget never sums two currencies;
- any other test on the level is the gadget's ``ifless`` or ``ifequal``.

The formula is the rule's own arithmetic in the rule's order, so the gadget's
sum and the game's agree. **A term nobody bound, or a construct the gadget
cannot write, raises** :class:`RuleRefused`: a page reads that through
``needs`` and is refused, never priced from a guess.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluate import js_truthy
from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.logic.run_rule import (
    RuleRefused,
    RuleRunner,
    parsed_expression,
    parsed_statements,
    term_name,
)
from idleonwikibot.core.wiki.cost_formula import at, check, folded, number, total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing, needs
from idleonwikibot.facts.rules import GameRule, Rules

__all__ = ["CostRead", "RuleCost", "RuleRefused", "reads", "rule_cost", "table_row"]

#: ``Math`` functions and the gadget function each is written as.
_MATH = {"pow": "pow", "floor": "floor", "ceil": "ceil", "max": "max", "min": "min", "round": "jsround", "log": "log"}

#: Engine calls that pass their one argument through.
_PASSING = {"asNumber", "__cast"}

#: The arithmetic the gadget writes as the rule does.
_ARITHMETIC = {"+", "-", "*", "/", "%"}

#: A test on the level, as ``(swap sides, swap branches)`` of ``ifless(a, b, ...)``.
_LESS = {"<": (False, False), ">": (True, False), ">=": (False, True), "<=": (True, True)}


@dataclass(frozen=True, slots=True)
class RuleCost:
    """One row's price by level, from its rule."""

    #: The price of the next level at level ``L``, over every level no step names.
    formula: str
    #: The flat price the rule names for one exact level, by that level.
    steps: dict[int, float] = field(default_factory=dict)
    #: The row's level term with its indices worked out (``ArcadeUpg[39]``):
    #: the rule may name it so where it tests one row.
    level_name: str = ""

    def at(self, level: int) -> float:
        """The price of the next level at ``level``: its step, else the formula."""
        return self.steps[level] if level in self.steps else at(self.formula, level)

    def total(self, start: int, stop: int) -> float:
        """The formula summed from ``start`` to ``stop - 1``, as the gadget sums it.

        Raises:
            ValueError: A step falls in the range: it is priced on its own.
        """
        if any(start <= level < stop for level in self.steps):
            raise ValueError(f"a flat step falls in levels {start}-{stop - 1}")
        return total(self.formula, start, stop)

    @property
    def first_step(self) -> int | None:
        """The lowest level from 0 a step names: where the formula's levels end.

        A step below 0 (``-1 == Spelunk[5][t]``) is a state the game marks, not a level.
        """
        return min((level for level in self.steps if level >= 0), default=None)


#: How many levels from 0 a drawn price is checked against the game's rule, and every step.
CHECKED_LEVELS = 100

#: The game's scratch map, which a rule's statements write to and read back: empty when a rule starts.
SCRATCH = "DNSM"

#: Every rule a page prices from, as each :class:`CostRead` declares it.
_READS: list[CostRead] = []


@dataclass(frozen=True, slots=True)
class CostRead:
    """A page's price, read from one branch of a cost rule.

    Declared once at a subject's module level, so ``update-checklist`` knows
    every rule a page reads (:func:`reads`).
    """

    fact: Fact[Rules]
    key: str
    #: The term the rule reads the row's level from (:func:`rule_cost`).
    level: str

    def __post_init__(self) -> None:
        _READS.append(self)

    @property
    def name(self) -> str:
        """``<fact>:<branch>``, as :class:`repos.misc.cost_rule_repo.CostRuleRepo` keys it."""
        return f"{self.fact.name}:{self.key}"

    def cost(
        self,
        rule: GameRule | None,
        arguments: Sequence[Any],
        bindings: Mapping[str, Any] | None = None,
        most: int | None = None,
    ) -> RuleCost:
        """One row's price, checked against the rule run at each level up to
        :data:`CHECKED_LEVELS`, the row's top ``most`` or its first step, and at each step.

        Raises:
            FactMissing: The build holds no such rule, the gadget cannot write
                it, or the written price differs from the rule's: the page is
                refused, never priced from a guess.
        """
        rule = needs(rule, f"the {self.fact.name} code fact")
        try:
            found = rule_cost(rule, arguments, self.level, bindings)
        except RuleRefused as error:
            raise FactMissing(f"{self.name}: the price cannot be written: {error}") from error
        stop = min(found.first_step or CHECKED_LEVELS, CHECKED_LEVELS, CHECKED_LEVELS if most is None else most)
        for level in (*range(max(stop, 0)), *found.steps):
            try:
                held = {SCRATCH: {"h": {}}, **(bindings or {}), self.level: level, found.level_name: level}
                game = rule.run(*arguments, bindings=held, with_statements=bool(rule.statements))
            except RuleRefused as error:
                raise FactMissing(f"{self.name}: the rule does not run at level {level}: {error}") from error
            drawn = found.at(level)
            if not (math.isclose(drawn, game, rel_tol=1e-9) or (math.isnan(drawn) and math.isnan(game))):
                raise FactMissing(f"{self.name}: the drawn price is {drawn} at level {level}, the game's {game}")
        return found

    def price(
        self,
        source: Source,
        arguments: Sequence[Any],
        bindings: Mapping[str, Any] | None = None,
        most: int | None = None,
    ) -> RuleCost:
        """:meth:`cost` with the rule read from the build ``source`` holds."""
        from idleonwikibot.repos.misc.cost_rule_repo import CostRuleRepo

        return self.cost(source.repo(CostRuleRepo).rule(self.fact, self.key), arguments, bindings, most)


def table_row(rule: GameRule, table: str, arguments: Sequence[Any]) -> int:
    """The row of ``table`` (``CustomLists.h.Owlz``) the rule reads for these arguments.

    ``Owlz[t + 9 | 0]`` is row 9 for ``t = 0``: where one rule's rows start in a
    table several rules share.

    Raises:
        RuleRefused: The rule reads no row of ``table``, or its index does not run.
    """
    scope = dict(zip(rule.inputs, arguments, strict=False))
    _tree, node = parsed_expression(rule.expression)
    for one in _subtree(node):
        target, index = one.child_by_field_name("object"), one.child_by_field_name("index")
        if one.type == "subscript_expression" and target is not None and index is not None \
                and term_name(target) == table:
            try:
                found = RuleRunner(scope).evaluate(index)
            except (ExtractionError, KeyError, IndexError, TypeError, ValueError) as error:
                raise RuleRefused(f"{rule.name}: the row of {table} does not run: {error}") from error
            return int(found)
    raise RuleRefused(f"{rule.name} reads no row of {table}")


def reads() -> tuple[CostRead, ...]:
    """Every cost rule a subject declared it prices from."""
    return tuple(_READS)


def rule_cost(
    rule: GameRule,
    arguments: Sequence[Any],
    level: str,
    bindings: Mapping[str, Any] | None = None,
) -> RuleCost:
    """``rule``'s price for one row, with ``level`` as ``L``.

    Args:
        rule: The rule, as a rules fact holds it.
        arguments: A value per rule input, the row's index first.
        level: The term the rule reads the row's level from, by
            :func:`core.logic.run_rule.term_name` (``ArcadeUpg[t]``).
        bindings: Every other term the rule reads, at the value the page
            prices at: a bonus at none, a save value the price is shown for.

    Raises:
        RuleRefused: A term with no binding, or a part the gadget cannot write.
    """
    writer = _Writer(rule, arguments, level, bindings or {})
    try:
        return writer.cost()
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError, ValueError) as error:
        if isinstance(error, RuleRefused):
            raise
        raise RuleRefused(f"{rule.name}: {type(error).__name__}: {error}") from error


def _text(node: Node) -> str:
    raw = node.text
    return raw.decode("utf-8", "replace") if raw is not None else ""


def _subtree(node: Node) -> list[Node]:
    found, stack = [], [node]
    while stack:
        one = stack.pop()
        found.append(one)
        stack.extend(one.named_children)
    return found


def _bare(node: Node) -> Node:
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    return node


class _Writer:
    """One row's rule, written part by part."""

    def __init__(self, rule: GameRule, arguments: Sequence[Any], level: str, bindings: Mapping[str, Any]) -> None:
        scope = dict(bindings)
        scope.update(zip(rule.inputs, arguments, strict=False))
        self.rule = rule
        self.runner = RuleRunner(scope)
        #: Locals the rule computes from the level, as formula text, by name.
        self.symbols: dict[str, str] = {}
        #: Locals that stand for a game attribute (``e`` for ``DNSM``), by local.
        self.aliases: dict[str, str] = {}
        self.steps: dict[int, float] = {}
        #: Each index worked out for this row, by where it sits in its text.
        self._indices: dict[tuple[int, int, str], str | None] = {}
        self._level_tree, level_node = parsed_expression(level)
        found = self.name(level_node)
        if found is None:
            raise RuleRefused(f"{rule.name}: the level term {level!r} names nothing")
        #: The row's level, its indices worked out: ``ArcadeUpg[39]``.
        self.level = found

    def refuse(self, node: Node, why: str) -> RuleRefused:
        return RuleRefused(f"{self.rule.name}: {why}: `{_text(node)[:120]}`")

    # -- names ---------------------------------------------------------

    def name(self, node: Node) -> str | None:
        """``node``'s term name for this row: each index worked out where it can be
        (``OptionsListAccount[254 + t | 0]`` is ``OptionsListAccount[254]`` on row 0),
        and a local standing for an attribute read as the attribute."""
        node = _bare(node)
        if node.type == "subscript_expression":
            target, index = node.child_by_field_name("object"), node.child_by_field_name("index")
            owner = self.name(target) if target is not None else None
            found = term_name(node)
            if target is None or owner is None or index is None or found is None:
                return None
            worked = self.index(index)
            return f"{owner}[{worked}]" if worked is not None else owner + found[len(term_name(target) or ""):]
        found = term_name(node)
        if found is None:
            return None
        head = found.split(".", 1)[0].split("[", 1)[0]
        if head in self.aliases:
            return self.aliases[head] + found[len(head):]
        return found

    def index(self, node: Node) -> str | None:
        """An index's value for this row, as a name writes it; None where it reads the level or cannot run."""
        key = (node.start_byte, node.end_byte, _text(node))
        if key not in self._indices:
            worked: str | None = None
            if not any(self.name(one) in self.symbols for one in _subtree(node)):
                try:
                    value = self.runner.evaluate(node)
                except (RuleRefused, ExtractionError, KeyError, IndexError, TypeError, ValueError):
                    # Probe: an index that cannot be run is written as the formula's term.
                    value = None
                if isinstance(value, str):
                    worked = value
                elif isinstance(value, int | float) and not isinstance(value, bool) and float(value).is_integer():
                    worked = str(int(value))
            self._indices[key] = worked
        return self._indices[key]

    def depends(self, node: Node) -> bool:
        """Whether ``node`` reads the level, or a local computed from it."""
        found = self.name(node)
        if found is not None and (found == self.level or found in self.symbols):
            return True
        if node.type == "identifier" and _text(node) in self.aliases:
            return True
        return any(self.depends(child) for child in node.named_children)

    # -- the rule ------------------------------------------------------

    def cost(self) -> RuleCost:
        if self.rule.statements:
            _tree, block = parsed_statements(self.rule.statements)
            for statement in block.named_children:
                self.statement(statement)
        _tree, node = parsed_expression(self.rule.expression)
        text = self.head(node)
        return RuleCost(formula=check(folded(text)), steps=dict(sorted(self.steps.items())), level_name=self.level)

    def statement(self, node: Node) -> None:
        if node.type in {"variable_declaration", "lexical_declaration"}:
            for declarator in node.named_children:
                value = declarator.child_by_field_name("value")
                target = declarator.child_by_field_name("name")
                if target is not None and value is not None:
                    self.assign(target, value)
            return
        if node.type == "expression_statement":
            self.effect(node.named_children[0])
            return
        if node.type == "statement_block":
            for one in node.named_children:
                self.statement(one)
            return
        if node.type == "if_statement":
            condition = node.child_by_field_name("condition")
            then, other = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
            assert condition is not None and then is not None
            test = _bare(condition)
            if test.type == "sequence_expression":
                *effects, test = test.named_children
                for one in effects:
                    self.effect(one)
            if self.depends(test):
                raise self.refuse(node, "a statement guarded by the level")
            if self.truthy(test):
                self.statement(then)
            elif other is not None:
                self.statement(other.named_children[-1] if other.type == "else_clause" else other)
            return
        if node.type in {"empty_statement", "comment"}:
            return
        raise self.refuse(node, "a statement the gadget cannot write")

    def head(self, node: Node) -> str:
        """The rule's outermost chain: flat steps first, then the formula."""
        node = _bare(node)
        if node.type == "sequence_expression":
            *effects, last = node.named_children
            for one in effects:
                self.effect(one)
            return self.head(last)
        if node.type == "ternary_expression":
            condition = node.child_by_field_name("condition")
            then, other = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
            if condition is None or then is None or other is None:
                raise self.refuse(node, "a test without both branches")
            if not self.depends(condition):
                return self.head(then if self.truthy(condition) else other)
            exact = self.exact_level(condition)
            if exact is not None:
                level, is_equal = exact
                step, rest = (then, other) if is_equal else (other, then)
                if level not in self.steps:
                    self.steps[level] = at(folded(self.write(step)), level)
                return self.head(rest)
            test = self.condition(condition)
            if isinstance(test, bool):
                return self.head(then if test else other)
        return self.write(node)

    def condition(self, node: Node) -> bool | tuple[str, Node, Node]:
        """A test as this row decides it: a boolean, or one comparison on the level.

        ``&&`` and ``||`` drop the parts this row decides; two comparisons on the
        level in one test are refused.
        """
        node = _bare(node)
        if not self.depends(node):
            return self.truthy(node)
        if node.type != "binary_expression":
            raise self.refuse(node, "a level test the gadget cannot write")
        operator = _text(node.child_by_field_name("operator") or node)
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        assert left is not None and right is not None
        if operator in {"&&", "||"}:
            a, b = self.condition(left), self.condition(right)
            settles = operator == "||"
            if a is settles or b is settles:
                return settles
            if isinstance(a, bool):
                return b
            if isinstance(b, bool):
                return a
            raise self.refuse(node, "two level tests in one")
        return operator, left, right

    def exact_level(self, condition: Node) -> tuple[int, bool] | None:
        """``(level, is ==)`` where ``condition`` tests the level against one whole number."""
        condition = _bare(condition)
        if condition.type != "binary_expression":
            return None
        operator = _text(condition.child_by_field_name("operator") or condition)
        if operator not in {"==", "===", "!=", "!=="}:
            return None
        left, right = condition.child_by_field_name("left"), condition.child_by_field_name("right")
        if left is None or right is None:
            return None
        for side, other in ((left, right), (right, left)):
            if self.name(_bare(side)) == self.level and not self.depends(other):
                value = self.value(other)
                if float(value).is_integer():
                    return int(value), operator in {"==", "==="}
        return None

    # -- values --------------------------------------------------------

    def value(self, node: Node) -> float:
        found = self.runner.evaluate(node)
        if isinstance(found, bool) or not isinstance(found, int | float):
            raise self.refuse(node, f"worked out to {found!r}, not a number")
        return float(found)

    def truthy(self, node: Node) -> bool:
        return bool(js_truthy(self.runner.evaluate(node)))

    def write(self, node: Node) -> str:
        """``node`` as gadget text: worked out where it does not read the level."""
        if not self.depends(node):
            return number(self.value(node))
        found = self.name(node)
        if found == self.level:
            return "L"
        if found is not None and found in self.symbols:
            return f"({self.symbols[found]})"
        kind = node.type
        if kind == "parenthesized_expression":
            return self.write(node.named_children[0])
        if kind == "binary_expression":
            operator = _text(node.child_by_field_name("operator") or node)
            if operator not in _ARITHMETIC:
                raise self.refuse(node, f"a level test `{operator}` outside a branch")
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            assert left is not None and right is not None
            return f"({self.write(left)} {operator} {self.write(right)})"
        if kind == "unary_expression":
            operator = _text(node.child_by_field_name("operator") or node)
            argument = node.child_by_field_name("argument")
            assert argument is not None
            if operator == "-":
                return f"(0 - {self.write(argument)})"
            if operator == "+":
                return self.write(argument)
        if kind == "call_expression":
            return self.call(node)
        if kind == "ternary_expression":
            return self.branch(node)
        if kind == "sequence_expression":
            *effects, last = node.named_children
            for one in effects:
                self.effect(one)
            return self.write(last)
        raise self.refuse(node, f"a {kind} the gadget cannot write")

    def call(self, node: Node) -> str:
        callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
        if callee is None or arguments is None or callee.type != "member_expression":
            raise self.refuse(node, "a call the gadget cannot write")
        method = _text(callee.child_by_field_name("property") or callee)
        receiver = _text(callee.child_by_field_name("object") or callee)
        args = arguments.named_children
        if method in _PASSING and args:
            return self.write(args[0])
        if receiver == "Math" and method in _MATH:
            return f"{_MATH[method]}({', '.join(self.write(one) for one in args)})"
        raise self.refuse(node, "a call on the level the gadget has no function for")

    def branch(self, node: Node) -> str:
        condition = node.child_by_field_name("condition")
        then, other = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
        assert condition is not None and then is not None and other is not None
        test = self.condition(condition)
        if isinstance(test, bool):
            return self.write(then if test else other)
        operator, left, right = test
        a, b, yes, no = self.write(left), self.write(right), self.write(then), self.write(other)
        if operator in {"==", "==="}:
            return f"ifequal({a}, {b}, {yes}, {no})"
        if operator in {"!=", "!=="}:
            return f"ifequal({a}, {b}, {no}, {yes})"
        if operator in _LESS:
            sides, branches = _LESS[operator]
            a, b = (b, a) if sides else (a, b)
            yes, no = (no, yes) if branches else (yes, no)
            return f"ifless({a}, {b}, {yes}, {no})"
        raise self.refuse(node, f"a level test `{operator}` the gadget cannot write")

    # -- effects -------------------------------------------------------

    def effect(self, node: Node) -> None:
        """An expression run for what it assigns."""
        node = _bare(node)
        if node.type == "sequence_expression":
            for one in node.named_children:
                self.effect(one)
            return
        if node.type == "assignment_expression":
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            assert left is not None and right is not None
            self.assign(left, right)
            return
        if node.type == "ternary_expression":
            condition = node.child_by_field_name("condition")
            then, other = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
            assert condition is not None and then is not None and other is not None
            if self.depends(condition):
                raise self.refuse(node, "a step guarded by the level")
            self.effect(then if self.truthy(condition) else other)
            return
        if node.type == "binary_expression":
            operator = _text(node.child_by_field_name("operator") or node)
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            if operator in {"&&", "||"} and left is not None and right is not None:
                if self.depends(left):
                    raise self.refuse(node, "a step guarded by the level")
                if self.truthy(left) == (operator == "&&"):
                    self.effect(right)
                return
        if not self.depends(node):
            self.runner.evaluate(node)
            return
        raise self.refuse(node, "an effect the gadget cannot write")

    def assign(self, target: Node, value: Node) -> None:
        """``target = value``: run where it reads no level, else kept as formula text."""
        local = _text(target) if target.type == "identifier" else None
        named = self.name(value)
        if local is not None and named is not None and named.isidentifier() \
                and _bare(value).type == "call_expression" and named not in self.runner.bindings:
            # `e = getGameAttribute("DNSM")`: the local stands for the attribute.
            self.aliases[local] = named
            return
        if local is None:
            # A scratch value on a game map (`DNSM.h.Cost = ...`): kept as text, read back by name.
            key = self.name(target)
            if key is None:
                raise self.refuse(target, "an assignment to something unnamed")
            if self.depends(value):
                self.symbols[key] = self.write(value)
            else:
                self.symbols.pop(key, None)
                held = self.value(value)
                self.runner.bindings[key] = held
                plain = term_name(target)
                if plain is not None:
                    self.runner.bindings[plain] = held
            return
        if self.depends(value) or local in self.symbols:
            self.symbols[local] = self.write(value)
            return
        self.runner.bindings[local] = self.runner.evaluate(value)
