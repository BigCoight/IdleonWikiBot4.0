"""The rules shape: a fact whose record is game rules, each read where it is written.

A rule is ``{"inputs", "statements", "expression"}``, as the subjects run it
(:class:`~facts._core.rules.RuleBranch`). It is written in one of three places:

- a branch of a dispatch function (:class:`BranchRule`), as
  :func:`~core.extract.rule_expressions.branch_rule` reads it;
- a whole function returning one value (:class:`FunctionRule`);
- one expression inside other code, named by what it reads
  (:class:`ExpressionRule`, :func:`sub_expression`), or by the term a pattern
  finds in it (:class:`SiteRule`, :func:`enclosing`).

:class:`RuleSet` declares a fact's rules by name: ``{"block", "rules"}``. A rule
that is not found refuses the whole fact, or with ``alone`` only itself: the
record is then ``{"blocks": {block: rules}, "refused": {"<block>.<name>": why}}``.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    Run,
    behaviour_prototypes,
    branch_value,
    find_written,
    function_body,
    matches,
    text_of,
    written,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record, exactly_one
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.core.extract.rule_readers import calls_of, readers
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Anchor, Screen, canonical_of, one_screen
from idleonwikibot.facts.shapes.holes import HoleType, Text
from idleonwikibot.facts.shapes.inside import Around, read_hole
from idleonwikibot.facts.shapes.pattern import pattern
from idleonwikibot.facts.shapes.pieces import candidates, scopes_of
from idleonwikibot.facts.shapes.values import dug


def function_rule(body: Node, source: bytes) -> dict[str, Json]:
    """``{"inputs", "statements", "expression"}`` for a function that returns one value.

    Raises:
        FactNotFound: If the function's last statement is not a ``return`` of a value.
    """
    function = body.parent
    parameters = function.child_by_field_name("parameters") if function else None
    parts = body.named_children
    last = parts[-1] if parts else None
    if parameters is None or last is None or last.type != "return_statement" or not last.named_children:
        raise FactNotFound("the function does not end in a return of a value")
    return {
        "inputs": [text_of(one, source) for one in parameters.named_children],
        "statements": [text_of(one, source) for one in parts[:-1]],
        "expression": text_of(last.named_children[0], source),
    }


def sub_expression(
    root: Node, source: bytes, what: str, *runs: Run, kind: str = "call_expression", anchored: bool = True
) -> str:
    """The one ``kind`` of expression under ``root`` written with ``runs`` of
    leaves (see :func:`core.extract.code_literals.written`), the first starting
    it unless not ``anchored`` -- the runs name the term by what it reads.
    Nested matches keep the innermost: the term, not the formula around it.

    Raises:
        FactNotFound: If no expression matches, or two different ones do.
    """
    found = {text_of(one, source) for one in find_written(root, source, (kind,), *runs, anchored=anchored)}
    innermost = {one for one in found if not any(other != one and other in one for other in found)}
    if len(innermost) != 1:
        raise FactNotFound(f"{what}: {len(innermost)} expressions match, not one")
    return innermost.pop()


def _parameters(body: Node, source: bytes) -> list[str]:
    """The parameters of the function whose body is ``body``.

    Raises:
        FactNotFound: If ``body`` is not a function's body.
    """
    parameters = body.parent.child_by_field_name("parameters") if body.parent is not None else None
    if parameters is None:
        raise FactNotFound("the rule's block is not a function")
    return [text_of(one, source) for one in parameters.named_children]


@dataclass(frozen=True, eq=False)
class Parameters:
    """A reader: ``{into: [...]}``, the parameters of the function the fact is
    pointed at (a ``Block``), past its first ``skip``: a dispatch's inputs
    after its key.

    Raises:
        FactNotFound: If the fact is not pointed at a function's body.
    """

    skip: int = 0
    into: str = "inputs"

    def __call__(self, node: Node, source: bytes) -> dict[str, Json]:
        return {self.into: [*_parameters(node, source)[self.skip:]]}


@dataclass(frozen=True, slots=True)
class BranchRule:
    """The branch ``key`` of ``_customBlock_<block>``."""

    block: str
    key: str

    def read(self, root: Node, source: bytes) -> dict[str, Json]:
        return branch_rule(function_body(root, source, self.block), source, self.key)

    def __call__(self, root: Node, source: bytes) -> dict[str, Json]:
        """The rule, as a part of a :class:`~facts.shapes.join.Join`."""
        return self.read(root, source)


@dataclass(frozen=True, slots=True)
class FunctionRule:
    """The whole function ``_customBlock_<block>``, returning one value."""

    block: str

    def read(self, root: Node, source: bytes) -> dict[str, Json]:
        return function_rule(function_body(root, source, self.block), source)


@dataclass(frozen=True, slots=True)
class ExpressionRule:
    """One expression written with ``runs`` (:func:`sub_expression`), searched
    in the behaviour ``within`` names, or the node the fact is pointed at. Its
    inputs are none, or with ``parameters`` the parameters of the function the
    fact is pointed at (a ``Block``)."""

    what: str
    runs: tuple[Run, ...]
    kind: str = "call_expression"
    within: Screen | None = None
    parameters: bool = False

    def read(self, root: Node, source: bytes) -> dict[str, Json]:
        scope = one_screen(root, source, self.within) if self.within is not None else root
        expression = sub_expression(scope, source, self.what, *self.runs, kind=self.kind)
        inputs: list[Json] = [*_parameters(root, source)] if self.parameters else []
        return {"inputs": inputs, "statements": [], "expression": expression}


#: Calls that only wrap a value; a term inside one belongs to the expression around it.
WRAPPERS = frozenset({"asNumber", "round", "min", "max", "floor", "ceil", "pow"})

#: What a rule climbs out through.
CLIMBED = frozenset({
    "binary_expression", "unary_expression", "ternary_expression", "parenthesized_expression",
    "member_expression", "subscript_expression",
})


def _wrapper(call: Node, source: bytes) -> bool:
    called = call.child_by_field_name("function")
    return called is not None and text_of(called, source).rsplit(".", 1)[-1] in WRAPPERS


def enclosing(site: Node, source: bytes, sequence: bool = False) -> Node:
    """The expression a rule's site sits in: out through operators, brackets and
    value wrappers, up to a comma sequence, an assignment or another call; with
    ``sequence``, out through the comma sequence too."""
    node = site
    while node.parent is not None:
        parent = node.parent
        if parent.type in CLIMBED or (sequence and parent.type == "sequence_expression"):
            node = parent
        elif parent.type == "arguments" and parent.parent is not None and _wrapper(parent.parent, source):
            node = parent.parent
        elif parent.type == "call_expression" and node == parent.child_by_field_name("function"):
            node = parent
        else:
            break
    return node


@dataclass(frozen=True, slots=True)
class SiteRule:
    """The expression around the one match of ``wanted`` in the scopes of
    ``anchor`` (:func:`enclosing`); with ``sequence``, the comma sequence the
    match is a step of. With ``alike``, several matches are one rule when every
    one is the same code but for its locals' names (the game writing a rule out
    again where it uses it)."""

    anchor: Anchor
    wanted: str
    sequence: bool = False
    alike: bool = False

    def read(self, root: Node, source: bytes) -> dict[str, Json]:
        return {"inputs": [], "statements": [], "expression": text_of(self.node(root, source), source).strip()}

    def node(self, root: Node, source: bytes) -> Node:
        """The rule's expression in the tree.

        Raises:
            FactNotFound: If ``wanted`` matches no site, or more than one.
        """
        found, _refused = candidates(pattern(self.wanted), {}, scopes_of(root, source, self.anchor), source)
        spans = sorted({(one.node.start, one.node.end) for one in found})
        sites = [node for start, end in spans if (node := root.descendant_for_byte_range(start, end)) is not None]
        if self.alike and len({_unnamed(canonical_of(enclosing(one, source, self.sequence))) for one in sites}) == 1:
            sites = sites[:1]
        if len(sites) != 1:
            raise FactNotFound(f"{self.wanted} occurs {len(sites)} times")
        return enclosing(sites[0], source, self.sequence)


def _unnamed(node: Canon) -> tuple[tuple[str, str], ...]:
    """``node``'s code with every bare name blanked: two sites that differ only in their locals agree."""
    return tuple((one.kind, "" if one.kind == "name" else one.label) for one in node.walk())


#: ``<test> <op> <then>``: any binary expression, its two sides named.
GUARDED = "((binary_expression left: (_) @test right: (_) @then))"


@dataclass(frozen=True, slots=True)
class GuardedRule:
    """The code a guard runs: the right side of the one ``guard && code`` in
    the behaviour ``within`` names whose guard is written with ``guard`` and
    whose code with ``code`` (:func:`core.extract.code_literals.written`)."""

    what: str
    guard: Run
    code: Run
    within: Screen

    def read(self, root: Node, source: bytes) -> dict[str, Json]:
        found = [
            text_of(one["then"], source)
            for one in matches(one_screen(root, source, self.within), GUARDED)
            if written(one["test"], source, self.guard) and written(one["then"], source, self.code)
        ]
        return {"inputs": [], "statements": [], "expression": exactly_one(found, self.what)}


@dataclass(frozen=True, slots=True)
class ArgumentRule:
    """One argument of the one call a test written with ``runs`` makes
    (``1 == randomInt(low, high)``): rules that are one draw's arguments."""

    what: str
    runs: tuple[Run, ...]
    argument: int

    def read(self, root: Node, source: bytes) -> dict[str, Json]:
        found = {
            tuple(text_of(one, source) for one in arguments.named_children)
            for test in find_written(root, source, ("binary_expression",), *self.runs, anchored=True)
            if (called := test.child_by_field_name("right")) is not None and called.type == "call_expression"
            and (arguments := called.child_by_field_name("arguments")) is not None
        }
        given = exactly_one(found, self.what)
        if len(given) <= self.argument:
            raise FactNotFound(f"{self.what} is called with {len(given)} arguments, not {self.argument + 1}")
        return {"inputs": [], "statements": [], "expression": given[self.argument]}


#: Where one rule is written.
type RulePart = BranchRule | FunctionRule | ExpressionRule | SiteRule | GuardedRule | ArgumentRule


@dataclass(frozen=True, eq=False)
class RuleSet:
    """A fact's rules by name: ``{"block": block, "rules": {name: rule}}``.
    Compared and hashed as itself, as a reader function is."""

    rules: Mapping[str, RulePart]
    #: The dispatch function the rules belong to; empty for whole functions,
    #: None for a record of the rules alone (``{"rules": ...}``).
    block: str | None = ""
    #: Each rule refuses alone, and the fact only when none is found.
    alone: bool = False

    def __call__(self, node: Node, source: bytes) -> Record:
        read: dict[str, Json] = {}
        refused: dict[str, Json] = {}
        for name, part in self.rules.items():
            try:
                read[name] = part.read(node, source)
            except FactNotFound as error:
                if not self.alone:
                    raise FactNotFound(f"{name}: {error}") from error
                refused[f"{self.block or ''}.{name}"] = str(error)
        if not self.alone:
            return {"rules": read} if self.block is None else {"block": self.block, "rules": read}
        if not read:
            raise FactNotFound(f"none of the {self.block} rules is in this build")
        blocks: dict[str, Json] = {self.block or "": read}
        return {"blocks": blocks, "refused": refused}


@dataclass(frozen=True, slots=True)
class Returned(Around):
    """What the branch of ``_customBlock_<block>`` keyed by this string returns,
    read by ``hole``: ``Thingies("W7sumfightsunlocked", 0, 0)``'s key reads 18
    where the block holds ``if ("W7sumfightsunlocked" == e) return 18``."""

    block: str
    hole: HoleType

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        key = Text().read(node)
        return read_hole(self.hole, canonical_of(branch_value(function_body(root, source, self.block), source, dug(key, str))), source, root)

    def describe(self) -> str:
        return f"what {self.block} returns for the key"


@dataclass(frozen=True, eq=False)
class BranchReaders:
    """Every function reading the branch ``key`` of
    ``_customBlock_<block>`` outside the behaviour ``outside`` names (the screen
    that prints it), with the term around each call, as
    :func:`core.extract.rule_readers.readers` reads them. Compared and hashed as
    itself."""

    block: str
    key: str
    outside: Screen

    def __call__(self, root: Node, source: bytes) -> Json:
        screen = one_screen(root, source, self.outside)
        return [*readers(calls_of(root, self.block, self.key), screen, behaviour_prototypes(root, source), source)]
