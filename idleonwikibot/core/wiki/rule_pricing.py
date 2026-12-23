"""A rule written as a calculator formula in its environment (:mod:`core.logic.rule_environment`).

Every term the rule reads is worked out from the build, the fresh-account profile and the rules it
calls, as the runner reads it; the page's input the fact declares (``L``, ``gambitPoints``) is
written by its name. A rule the formula calls with the input is written out as its own text
(``Log2(points)`` is ``log(max(points, 1)) / 0.6931471805599453``), so the gadget needs no function
of the game's; so is a rule whose own code, or a rule it calls, reads the input (``TomePTS`` calls
``TomePCT``, which reads the line's quantity). Nothing is bound by the caller.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.rule_reads import rule_reads
from idleonwikibot.core.logic.page_inputs import held_inputs, own_terms, passed_on
from idleonwikibot.core.logic.rule_environment import (
    SERVER,
    Environment,
    EnvironmentRunner,
    GameValue,
)
from idleonwikibot.core.logic.run_rule import (
    RuleRefused,
    parsed_expression,
    parsed_statements,
)
from idleonwikibot.core.logic.term_names import BLOCK
from idleonwikibot.core.wiki.cost_formula import at, folded
from idleonwikibot.core.wiki.fact_missing import FactMissing, needs
from idleonwikibot.core.wiki.rule_formula import RuleCost, RuleWriter
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.plumbing.rules.rule_calls import every_rules_fact
from idleonwikibot.models._core.rule_price import RuleFormula, RulePrice
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared import RuleReader
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.rule_text import level_formula

#: The page input a price by level is written in.
LEVEL = "L"

#: The levels a written price is checked against its rule at.
CHECKED_LEVELS = bot_parameter((0, 1, 10, 50), why="a few levels to compare the formula and the rule at")

#: How close the formula and the rule must be: their arithmetic orders may differ in the last bits.
SAME = bot_parameter(1e-9, why="the formula's and the rule's rounding may differ in the last bits")


class PricedWriter(RuleWriter):
    """One row's rule, written with the page's input as ``variable``."""

    def __init__(self, rule: GameRule, arguments: Sequence[GameValue], environment: Environment, variable: str = "L",
                 named: str | None = None, page: Mapping[str, float] | None = None) -> None:
        if unknown := sorted({variable, *(page or {})} - set(rule.page_inputs)):
            raise RuleRefused(f"{rule.name} declares no page input {', '.join(unknown)}")
        super().__init__(rule, arguments, as_code(rule.page_inputs[variable]), {})
        self.environment = environment
        #: The rule's other page inputs, by the term each sets, passed on to the rules it calls.
        own: dict[str, GameValue] = {rule.page_inputs[name]: value for name, value in (page or {}).items()}
        self.inputs: dict[str, GameValue] = passed_on(own, rule.expression, rule.statements, rule.inputs)
        self.runner = EnvironmentRunner(dict(zip(rule.inputs, arguments, strict=False)), self.environment, own, self.inputs)
        #: The game's scratch maps, shared with the rules this one calls.
        self.scratch: dict[str, GameValue] = self.runner.scratch
        held_inputs(self.scratch, {rule.page_inputs[variable]: None}, environment.build.scratch)
        self.variable = named or variable
        #: The input's term where only the rules it calls read it (empty where it reads it itself), and the stored
        #: rules found to read it.
        self.term = "" if rule.page_inputs[variable] in own_terms(rule.expression, rule.statements, rule.inputs) else rule.page_inputs[variable]
        self.reaching: dict[str, bool] = {}

    def depends(self, node: Node) -> bool:
        return super().depends(node) or (node.type == "call_expression" and self._reaches(self._called(node)))

    def _called(self, node: Node) -> str:
        """The stored rule a block call names (``Summoning.TomePCT``), or empty for any other call."""
        callee = node.child_by_field_name("function")
        if callee is None or callee.type != "member_expression":
            return ""
        method = nodes.own_text(callee.child_by_field_name("property") or callee)
        arguments = node.child_by_field_name("arguments")
        first = arguments.named_children[0] if arguments is not None and arguments.named_children else None
        if not method.startswith(BLOCK):
            return ""
        key = nodes.own_text(first)[1:-1] if first is not None and first.type == "string" else None
        return method[len(BLOCK):] if key is None else f"{method[len(BLOCK):]}.{key}"

    def _reaches(self, name: str) -> bool:
        """Whether the stored rule ``name``, or one it calls, reads the page's input term."""
        if name not in self.reaching:
            self.reaching[name] = False
            branch = self.environment.calls.get(name)
            if branch is not None:
                _tree, code = parsed_expression(branch.expression)
                prelude: tuple[Node, ...] = (parsed_statements(tuple(branch.statements))[1],) if branch.statements else ()
                reads = rule_reads(code, tuple(branch.inputs), prelude)
                self.reaching[name] = self.term in reads.terms or any(self._reaches(call) for call in reads.calls)
        return self.reaching[name]

    def call(self, node: Node) -> str:
        callee = self._field(node, "function")
        method = nodes.own_text(callee.child_by_field_name("property") or callee) if callee.type == "member_expression" else ""
        if not method.startswith(BLOCK):
            return super().call(node)
        arguments = self._field(node, "arguments").named_children
        key = nodes.own_text(arguments[0])[1:-1] if arguments and arguments[0].type == "string" else None
        name = self._called(node)
        branch = self.environment.calls.get(name)
        if branch is None:
            raise self.refuse(node, "a call on the page's input to a rule the fact does not store")
        passed = arguments if key is None else arguments[1:]
        return f"({self._inner(name, branch.inputs, branch.statements, branch.expression, passed)})"

    def _inner(self, name: str, inputs: Sequence[str], statements: Sequence[str], expression: str, passed: Sequence[Node]) -> str:
        """A called rule written out: each argument that reads the input as its text, the rest worked out."""
        inner = PricedWriter.__new__(PricedWriter)
        inner.rule = GameRule(name=name, inputs=tuple(inputs), statements=tuple(statements), expression=expression)
        scope = {one: self.runner.evaluate(argument) for one, argument in zip(inputs, passed, strict=False) if not self.depends(argument)}
        inner.runner = EnvironmentRunner(scope, self.environment, self.scratch, self.inputs)
        inner.scratch = self.scratch
        inner.environment, inner.variable, inner.level = self.environment, self.variable, self.level
        inner.term, inner.reaching, inner.inputs = self.term, self.reaching, self.inputs
        inner.symbols = {one: self.write(argument) for one, argument in zip(inputs, passed, strict=False) if self.depends(argument)}
        inner.aliases, inner.steps, inner._indices = {}, {}, {}
        if statements:
            _tree, block = parsed_statements(tuple(statements))
            for statement in block.named_children:
                inner.statement(statement)
        _tree, node = parsed_expression(expression)
        return inner.head(node)

    def _field(self, node: Node, name: str) -> Node:
        found = node.child_by_field_name(name)
        if found is None:
            raise self.refuse(node, f"no {name}")
        return found


def written(price: RulePrice, source: Source) -> str:
    """A priced row as the page writes it: its rule's formula in the page's input, run in the build's
    environment, checked against the rule at :data:`CHECKED_LEVELS` where the input is the level.

    Raises:
        FactMissing: The build lacks the fact or the branch, the gadget cannot write it, or the
            formula and the rule disagree.
    """
    fact = needs(next((one for one in every_rules_fact() if one.name == price.fact), None), f"the {price.fact} code fact")
    reader = source.repo(RuleReader)
    rule = needs(reader.rule(fact, price.rule), f"the {price.fact} {price.rule} rule")
    built = environment(reader)
    try:
        cost = priced(rule, price.arguments, built, price.input, price.named, price.page)
        wrong = [level for level in CHECKED_LEVELS if (price.named or price.input) == LEVEL and level not in cost.steps
                 and not math.isclose(at(cost.formula, level), rule.at(built, *price.arguments, **{price.input: level}, **price.page),
                                      rel_tol=SAME)]
    except RuleRefused as error:
        raise FactMissing(f"{price.fact} {price.rule}{tuple(price.arguments)}: {error}") from error
    if wrong:
        raise FactMissing(f"{price.fact} {price.rule}{tuple(price.arguments)}: the formula differs from the rule at levels {wrong}")
    return cost.formula


def as_code(term: str) -> str:
    """A term name as code that names it again: a block call ``Holes("GambitPts",777,0)`` gains the
    block prefix the runner's names drop; any other term is its own code."""
    head = term.split("(", 1)[0]
    return f"m.{BLOCK}{term}" if "(" in term and head.isidentifier() else term


def priced(rule: GameRule, arguments: Sequence[GameValue], environment: Environment, variable: str = "L",
           named: str | None = None, page: Mapping[str, float] | None = None) -> RuleCost:
    """``rule``'s formula for one row in ``environment``, its page input ``variable`` written by name (``named``
    where it differs), its other page inputs at ``page``'s values.

    Raises:
        RuleRefused: A term no kind answers, or a part the gadget cannot write.
    """
    try:
        return PricedWriter(rule, arguments, environment, variable, named, page).cost()
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError, ValueError) as error:
        if isinstance(error, RuleRefused):
            raise
        raise RuleRefused(f"{rule.name}: {type(error).__name__}: {error}") from error


#: The value every page input starts from where a written formula is checked against its rule;
#: each input is offset by its place, so two inputs swapped do not agree by chance.
CHECKED_INPUTS = bot_parameter((0.0, 1.0, 7.0, 30.0), why="a few settings of a rule's page inputs to compare the formula and the rule at")


def named_formula(
    rule: GameRule, arguments: Sequence[GameValue], environment: Environment, bound: Mapping[str, float] | None = None
) -> str:
    """``rule`` as a calculator formula over its page inputs by name, each server value at the build's;
    a page input ``bound`` names is its number there, and the choices it decides are taken. A choice
    no page input reaches (the scene, the character the page stands for) is taken as the build's
    environment runs it.

    Raises:
        RuleRefused: A term neither a page input nor a server value the build recorded, a part the
            gadget cannot write, or a formula that differs from the rule.
    """
    held = environment.build.server
    server: dict[str, str | float] = {}
    for term in rule.reads.engine:
        # A page input the engine holds (a draw, a screen's own list) is the page's, by its name.
        set_by_page = any(one == term or one.startswith((f"{term}.", f"{term}[")) for one in rule.page_inputs.values())
        if set_by_page or (not term.startswith(SERVER) and environment.profile(term)[0]):
            continue
        value = held.get(term.removeprefix(SERVER)) if term.startswith(SERVER) else None
        if not isinstance(value, int | float):
            raise RuleRefused(f"{rule.name} reads {term}, which the build's server did not record as a number")
        server[term] = float(value)
    fixed = bound or {}
    if unknown := sorted(set(fixed) - set(rule.page_inputs)):
        raise RuleRefused(f"{rule.name} declares no page input {', '.join(unknown)}")
    names: dict[str, str | float] = {term: fixed.get(name, name) for name, term in rule.page_inputs.items()}
    runner = EnvironmentRunner(dict(zip(rule.inputs, arguments, strict=False)), environment)
    formula = folded(level_formula(rule.expression, {**names, **server}, rule.inputs, arguments,
                                   decide=lambda test: bool(runner.evaluate(parsed_expression(test)[1]))))
    for start in CHECKED_INPUTS:
        page = {name: fixed.get(name, start + place) for place, name in enumerate(sorted(rule.page_inputs))}
        # A rule whose page input is the level (`L`) reads it as the level, as `atlevel` binds it.
        drawn = at(formula, page.get("L", 0), {name: value for name, value in page.items() if name not in fixed})
        game = rule.at(environment, *arguments, **page)
        if not math.isclose(drawn, game, rel_tol=SAME):
            raise RuleRefused(f"{rule.name}: the formula gives {drawn} where the rule gives {game} at {page}")
    return formula


def written_formula(formula: RuleFormula, source: Source, bound: Mapping[str, float] | None = None) -> str:
    """A `RuleFormula` row's rule as the calculator gadget's formula: :func:`named_formula` in the
    build's environment, each page input by its name, those the row or ``bound`` names at their numbers.

    Raises:
        FactMissing: The build lacks the fact or the branch, or the formula cannot be written or
            differs from the rule.
    """
    fact = needs(next((one for one in every_rules_fact() if one.name == formula.fact), None), f"the {formula.fact} code fact")
    reader = source.repo(RuleReader)
    rule = needs(reader.rule(fact, formula.rule), f"the {formula.fact} {formula.rule} rule")
    try:
        return named_formula(rule, formula.arguments, environment(reader), {**formula.bound, **(bound or {})})
    except RuleRefused as error:
        raise FactMissing(f"{formula.fact} {formula.rule}{tuple(formula.arguments)}: {error}") from error
