"""A rule run against a build: every term it reads comes from the build, the fresh-account profile or
another rule, and only the page's own inputs are passed in.

The rules fact says where each term comes from (:mod:`core.extract.rule_reads`) and stores the
branches the rule calls. :class:`Environment` answers each kind:

- **data**: ``CustomLists.h.<section>`` is the build's section, as the game ships it;
- **save**: a game attribute reads the fresh-account profile (:mod:`core.logic.new_account`): a slot
  a page names (:attr:`Environment.slots`), else the profile's value, else 0, the value of a slot the
  game never wrote;
- **scratch**: an attribute the game recomputes (``DNSM``) is a map each run starts empty, shared with
  the rules it calls, as the game shares it;
- **call**: another rule runs its stored branch with the call's arguments;
- **engine**: the profile's value (the scene a finished tutorial leaves the player in);
- **input**: a term the fact declares a page input reads the value the page passes.

Anything else is refused by name (:class:`RuleRefused`).
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from typing import Protocol

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluate_body import NO_RETURN
from idleonwikibot.core.extract.evaluate_values import js_truthy
from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.run_rule import (
    ATTRIBUTE_CALLS,
    BLOCK,
    MODULE_ALIAS,
    RuleRefused,
    RuleRunner,
    parsed_expression,
    parsed_statements,
    term_name,
)
from idleonwikibot.overrides.constants import bot_parameter

#: The game attribute whose ``h`` map holds the build's sections.
LISTS = "CustomLists"

#: A slot path: the literal indices after the attribute, outermost first.
Path = tuple[int | str, ...]

#: The attribute the one-time save updates count in; a load runs every update.
AFTER_LOAD = "DoOnceREAL"

#: The most steps a rule's loop may run before the runner refuses it.
LOOP_LIMIT = bot_parameter(100_000, why="a guard against a loop that never ends; no rule walks a table this long")

#: The characters of a rule's code a refusal quotes.
QUOTED = bot_parameter(80, why="enough of the code to find it, short enough for a problem line")

#: The engine's current scene, as a rule names it.
SCENE = "engine.getCurrentSceneName()"

#: What a tutorial scene's name holds; the profile's account has finished it.
TUTORIAL = "Tutorial"


def build_profile(after_load: float | None, scenes: Sequence[str]) -> dict[str, object]:
    """The fresh-account values a build holds: ``DoOnceREAL`` once a load has run every one-time
    update (the ``one_time_updates`` fact), and the build's first scene outside the tutorial."""
    profile: dict[str, object] = {} if after_load is None else {AFTER_LOAD: after_load}
    played = [scene for scene in scenes if TUTORIAL not in scene]
    if played:
        profile[SCENE] = played[0]
    return profile


class Branch(Protocol):
    """A stored rule: its inputs, the statements before its return, and the return."""

    @property
    def inputs(self) -> Sequence[str]: ...

    @property
    def statements(self) -> Sequence[str]: ...

    @property
    def expression(self) -> str: ...


@dataclass(frozen=True, slots=True)
class Build:
    """What a rule reads from one build."""

    #: A section of the build by name, as the game ships it.
    section: Callable[[str], object]
    #: The attributes the game recomputes rather than saves (the save-container verdict ``cache``).
    scratch: frozenset[str] = frozenset()
    #: The fresh-account values this build holds, by term (``DoOnceREAL`` after the one-time
    #: updates, the scene a finished tutorial leaves): before the profile's own table.
    profile: Mapping[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Fresh:
    """A save attribute, or a slot path into one, not yet read: the profile answers it where it ends."""

    attribute: str
    path: Path = ()

    def at(self, key: object) -> Fresh:
        step = int(key) if isinstance(key, int | float) and float(key).is_integer() else str(key)
        return Fresh(self.attribute, (*self.path, step))


@dataclass(frozen=True, slots=True)
class Environment:
    """One build, the fresh-account profile, and the branches a rule calls."""

    build: Build
    #: The rules a rule calls, by the name each call uses (``Holes2.Cglunko_upgBon``, ``Log2``).
    calls: Mapping[str, Branch] = field(default_factory=dict)
    #: Save slots a page sets, by attribute and path; a path names every slot under it.
    slots: Mapping[tuple[str, Path], object] = field(default_factory=dict)

    def with_calls(self, calls: Mapping[str, Branch]) -> Environment:
        """This environment running ``calls`` for the rules a rule calls."""
        return replace(self, calls=calls)

    def with_slots(self, slots: Mapping[tuple[str, Path], object]) -> Environment:
        """This environment with ``slots`` set as well (a page's step, a row's own level)."""
        return replace(self, slots={**self.slots, **slots})

    def profile(self, term: str) -> tuple[bool, object]:
        """Whether the fresh-account profile holds ``term``, and its value: the build's, else the table's."""
        if term in self.build.profile:
            return True, self.build.profile[term]
        return new_account.value(term)

    def value(self, slot: Fresh) -> object:
        """A save slot's value: the page's, else the profile's, else 0."""
        for (attribute, path), value in self.slots.items():
            if attribute == slot.attribute and slot.path[: len(path)] == path:
                return value
        found, held = self.profile(slot.attribute)
        if not found:
            return 0
        for step in slot.path:
            if not isinstance(held, list | dict) or (isinstance(held, list) and not 0 <= int(step) < len(held)):
                return 0
            held = held[int(step)] if isinstance(held, list) else held.get(step, 0)
        return held


class EnvironmentRunner(RuleRunner):
    """The rule runner reading its terms from an :class:`Environment`."""

    def __init__(self, scope: Mapping[str, object], environment: Environment, scratch: dict[str, object] | None = None) -> None:
        super().__init__(scope)
        self.environment = environment
        #: The game's scratch maps, shared with every rule this run calls.
        self.scratch = scratch if scratch is not None else {}

    def _exec(self, node: Node) -> object:
        """As the rule runner, with ``for`` loops: a rule that sums a table walks it."""
        if node.type != "for_statement":
            return super()._exec(node)
        start, test = node.child_by_field_name("initializer"), node.child_by_field_name("condition")
        step, body = node.child_by_field_name("increment"), self._field(node, "body")
        if start is not None:
            self._step(start)
        for _ in range(LOOP_LIMIT):
            if test is not None and test.type != "empty_statement" and not js_truthy(self.evaluate(_expression(test))):
                return NO_RETURN
            outcome = self._exec(body)
            if outcome is not NO_RETURN:
                return outcome
            if step is not None:
                self._exec_expression(step)
        raise RuleRefused(f"a loop ran past {LOOP_LIMIT} steps: `{nodes.own_text(node)[:QUOTED]}`")

    def _eval_update_expression(self, node: Node) -> object:
        """``i++`` and ``--i``: the target moved by one, the old value or the new as the code writes it."""
        target = self._field(node, "argument")
        old = self.evaluate(target)
        new = old + (1 if "++" in nodes.own_text(self._field(node, "operator")) else -1)
        self._assign(target, new)
        return new if nodes.own_text(node).startswith(("++", "--")) else old

    def _step(self, node: Node) -> None:
        if node.type in {"variable_declaration", "lexical_declaration", "expression_statement", "empty_statement"}:
            self._exec(node)
        else:
            self._exec_expression(node)

    def attribute(self, name: str, node: Node) -> object:
        """A game attribute as the build and the profile give it."""
        if name == LISTS:
            return {"h": _Sections(self.environment.build.section)}
        if name in self.environment.build.scratch:
            return self.scratch.setdefault(name, {"h": {}})
        return self._ended(Fresh(name), node)

    def _ended(self, value: object, node: Node) -> object:
        """``value``, answered by the profile where ``node`` is not read further."""
        holder = node.parent
        while holder is not None and holder.type == "parenthesized_expression":
            node, holder = holder, holder.parent
        read_further = holder is not None and holder.type in {"subscript_expression", "member_expression"} and holder.child_by_field_name("object") == node
        return value if read_further or not isinstance(value, Fresh) else self.environment.value(value)

    def _member(self, node: Node, target: object, key: object) -> object:
        if isinstance(target, Fresh):
            if key == "length":
                return len(self._as_list(target))
            return self._ended(target.at(key), node)
        return super()._member(node, target, key)

    def _as_list(self, slot: Fresh) -> list[object]:
        value = self.environment.value(slot)
        return value if isinstance(value, list) else []

    def _eval_member_expression(self, node: Node) -> object:
        found, value = self._bound(node)
        if found:
            return value
        target = self._field(node, "object")
        prop = nodes.own_text(self._field(node, "property"))
        if nodes.own_text(target).endswith("gameAttributes.h"):
            return self.attribute(prop, node)
        return self._member(node, self.evaluate(target), prop)

    def _eval_subscript_expression(self, node: Node) -> object:
        found, value = self._bound(node)
        if found:
            return value
        target = self.evaluate(self._field(node, "object"))
        return self._member(node, target, self.evaluate(self._field(node, "index")))

    def _eval_call_expression(self, node: Node) -> object:
        found, value = self._bound(node)
        if found:
            return value
        callee = self._field(node, "function")
        if callee.type == "member_expression":
            method = nodes.own_text(self._field(callee, "property"))
            receiver = self._field(callee, "object")
            if method in ATTRIBUTE_CALLS:
                return self.attribute(self._attribute_name(node), node)
            if method.startswith(BLOCK):
                return self._run_call(node, method[len(BLOCK):])
            if receiver.type == "identifier" and len(nodes.own_text(receiver)) <= MODULE_ALIAS and receiver.parent == callee:
                engine = self._engine(node)
                if engine is not None:
                    return engine
        return super()._eval_call_expression(node)

    def _attribute_name(self, node: Node) -> str:
        arguments = self._field(node, "arguments").named_children
        name = self.evaluate(arguments[0]) if len(arguments) == 1 else None
        if not isinstance(name, str):
            raise RuleRefused(f"`{nodes.own_text(node)[:QUOTED]}` names no attribute")
        return name

    def _engine(self, node: Node) -> object:
        """The engine's own state a call reads, from the profile; None for a call the evaluator runs."""
        name = term_name(node)
        if name is None or not name.startswith("engine."):
            return None
        found, value = self.environment.profile(name)
        if not found:
            raise RuleRefused(f"`{name}` is the engine's state, which the profile does not hold")
        return value

    def _run_call(self, node: Node, block: str) -> object:
        """Another rule: its stored branch, run with the call's arguments."""
        arguments = [self.evaluate(one) for one in self._field(node, "arguments").named_children]
        keyed = bool(arguments) and isinstance(arguments[0], str)
        name = f"{block}.{arguments[0]}" if keyed else block
        branch = self.environment.calls.get(name)
        if branch is None:
            family = new_account.value(f"{block}(...)")
            if family[0]:
                return family[1](*arguments)
            raise RuleRefused(f"`{term_name(node) or name}` calls a rule the fact does not store")
        return run_branch(branch, arguments[1:] if keyed else arguments, self.environment, self.scratch)


def _expression(node: Node) -> Node:
    """A loop's test, without the statement a parser may wrap it in."""
    return node.named_children[0] if node.type == "expression_statement" and node.named_children else node


class _Sections(dict[str, object]):
    """The build's sections as ``CustomLists.h`` holds them, each read when a rule first reads it."""

    def __init__(self, section: Callable[[str], object]) -> None:
        super().__init__()
        self._section = section

    def __missing__(self, name: str) -> object:
        value = self._section(name)
        self[name] = value
        return value

    def __contains__(self, name: object) -> bool:
        return True


def run_branch(
    branch: Branch,
    arguments: Sequence[object],
    environment: Environment,
    scratch: dict[str, object] | None = None,
    inputs: Mapping[str, object] | None = None,
) -> object:
    """What ``branch`` returns for ``arguments`` in ``environment``.

    Args:
        scratch: The game's scratch maps, where a calling rule shares its own.
        inputs: The page's inputs, by the term each sets (``{"Holes[31][t][i]": 3}``).

    Raises:
        RuleRefused: If the rule reads a term no kind answers, or a construct the evaluator does not run.
    """
    scope: dict[str, object] = dict(inputs or {})
    scope.update(zip(branch.inputs, arguments, strict=False))
    try:
        runner = EnvironmentRunner(scope, environment, scratch)
        if branch.statements:
            _tree, block = parsed_statements(tuple(branch.statements))
            runner.run_body(block)
        _tree, node = parsed_expression(branch.expression)
        return runner.evaluate(node)
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
        raise RuleRefused(f"{type(error).__name__}: {error}") from error
