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
- **engine**: the profile's value (the scene a finished tutorial leaves the player in); the seeded generator,
  ``makeRandom(seed)`` then ``getRandom()``, runs with the build's own constants (:attr:`Build.rng`);
- **input**: a term the fact declares a page input reads the value the page passes, in the rule and in every
  rule it calls; a term under a scratch map (``DNSM.h.TomeQTY[t]``) is an entry that map holds.

Anything else is refused by name (:class:`RuleRefused`).
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from typing import Protocol

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluate_body import NO_RETURN, Unreturned
from idleonwikibot.core.extract.evaluate_values import js_truthy
from idleonwikibot.core.extract.evaluated import Evaluated, HostValue
from idleonwikibot.core.logic import new_account, page_inputs
from idleonwikibot.core.logic.run_rule import (
    CONTAINS,
    KEPT,
    PlayerState,
    RuleRefused,
    RuleRunner,
    parsed_expression,
    parsed_statements,
)
from idleonwikibot.core.logic.seeded_random import RandConstants, SeededRandom
from idleonwikibot.core.logic.term_names import (
    ATTRIBUTE_CALLS,
    BLOCK,
    MODULE_ALIAS,
    term_name,
)
from idleonwikibot.overrides.constants import bot_parameter

#: The engine's helpers run on their arguments (`Lambda.has`, `StringTools.replace`), not read as its state.
RUN_ON_ARGUMENTS = frozenset({CONTAINS, "replace"})
#: The game attribute whose ``h`` map holds the build's sections.
LISTS = "CustomLists"

#: A slot path: the literal indices after the attribute, outermost first.
Path = tuple[int | str, ...]

#: A value a rule reads or works out: what JSON holds, a save slot not yet read, or a block's answer.
type GameValue = Evaluated

#: A logic block answering every call of it (``MenagerieStuff(...)``), as the new-account table holds one.

#: The most steps a rule's loop may run before the runner refuses it.
LOOP_LIMIT = bot_parameter(100_000, why="a guard against a loop that never ends; no rule walks a table this long")

#: The characters of a rule's code a refusal quotes.
QUOTED = bot_parameter(80, why="enough of the code to find it, short enough for a problem line")

#: The engine's seeded generator: the call that seeds it and the call that draws from it.
SEED, DRAW = "makeRandom", "getRandom"

#: What the rule runner puts before a server variable's name (``server.Dungeon_CredMulti``).
SERVER = "server."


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
    section: Callable[[str], GameValue]
    #: The attributes the game recomputes rather than saves (the save-container verdict ``cache``).
    scratch: frozenset[str] = frozenset()
    #: The fresh-account values this build holds, by term (``DoOnceREAL`` after the one-time
    #: updates, the scene a finished tutorial leaves): before the profile's own table.
    profile: Mapping[str, GameValue] = field(default_factory=dict)
    #: The seeded generator's constants (the ``seeded_random`` fact); None refuses a seeded draw.
    rng: RandConstants | None = None
    #: The server's variables by name as the build's server pass recorded them; a name it did not record refuses.
    server: Mapping[str, GameValue] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Fresh(HostValue):
    """A save attribute, or a slot path into one, not yet read: the profile answers it where it ends."""

    attribute: str
    path: Path = ()

    def at(self, key: GameValue) -> Fresh:
        step = int(key) if isinstance(key, int | float) and float(key).is_integer() else str(key)
        return Fresh(self.attribute, (*self.path, step))


@dataclass(frozen=True, slots=True)
class Environment:
    """One build, the fresh-account profile, and the branches a rule calls."""

    build: Build
    #: The rules a rule calls, by the name each call uses (``Holes2.Cglunko_upgBon``, ``Log2``): the
    #: build's ``rule_calls`` fact.
    calls: Mapping[str, Branch] = field(default_factory=dict)
    #: Save slots a page sets, by attribute and path; a path names every slot under it.
    slots: Mapping[tuple[str, Path], GameValue] = field(default_factory=dict)
    #: The player's own state, with what the screen shows there: a call by the name it uses, a save slot
    #: by its attribute and path (past the slots a page sets; a path names every slot under it), or
    #: ``this``. Reading one raises ``ReadsSave``.
    states: Mapping[str | tuple[str, Path], PlayerState] = field(default_factory=dict)
    #: Blocks that hand their first argument back: the screen's number formatting around a value.
    passes: frozenset[str] = frozenset()
    #: Calls answered at a new account's value (the new-account table's block), not by their stored
    #: branch, by the name each call uses: a state a new account has not reached, whose stored rule reads
    #: the player's actors (``RunCodeOfTypeXforThingY.CardLv``: no card held, every level 0).
    fresh: frozenset[str] = frozenset()

    def with_states(self, states: Mapping[str | tuple[str, Path], PlayerState]) -> Environment:
        """This environment with ``states`` declared as the player's own."""
        return replace(self, states={**self.states, **states})

    def with_passes(self, blocks: frozenset[str]) -> Environment:
        """This environment with ``blocks`` handing their first argument back (``CommaNotation``)."""
        return replace(self, passes=self.passes | blocks)

    def with_fresh(self, calls: frozenset[str]) -> Environment:
        """This environment with ``calls`` answered at a new account's value (:attr:`fresh`)."""
        return replace(self, fresh=self.fresh | calls)

    def with_calls(self, calls: Mapping[str, Branch]) -> Environment:
        """This environment with ``calls`` answerable as well (the branches of a rules fact a screen calls)."""
        return replace(self, calls={**self.calls, **calls})

    def with_slots(self, slots: Mapping[tuple[str, Path], GameValue]) -> Environment:
        """This environment with ``slots`` set as well (a page's step, a row's own level)."""
        return replace(self, slots={**self.slots, **slots})

    def profile(self, term: str) -> tuple[bool, GameValue]:
        """Whether the fresh-account profile holds ``term``, and its value: the build's, else the table's."""
        if term in self.build.profile:
            return True, self.build.profile[term]
        return new_account.value(term)

    def value(self, slot: Fresh) -> GameValue:
        """A save slot's value: the page's, else the profile's, else 0."""
        for (attribute, path), value in self.slots.items():
            if attribute == slot.attribute and slot.path[: len(path)] == path:
                return value
        for (attribute, path), state in ((key, one) for key, one in self.states.items() if isinstance(key, tuple)):
            if attribute == slot.attribute and slot.path[: len(path)] == path:
                raise state.refuse(f"{slot.attribute}{list(slot.path)}")
        found, held = self.profile(slot.attribute)
        if not found:
            return 0
        for step in slot.path:
            if isinstance(held, list) and 0 <= int(step) < len(held):
                held = held[int(step)]
            elif isinstance(held, Mapping):
                held = _keyed(held, step)
            else:
                return 0
        return held


class EnvironmentRunner(RuleRunner):
    """The rule runner reading its terms from an :class:`Environment`."""

    def __init__(self, scope: Mapping[str, GameValue], environment: Environment, scratch: dict[str, GameValue] | None = None,
                 inputs: Mapping[str, GameValue] | None = None, passed: Mapping[str, GameValue] | None = None) -> None:
        super().__init__({**(inputs or {}), **scope}, KEPT)
        self.environment = environment
        #: The page's inputs by term this run passes on to the rules it calls (`page_inputs.passed_on`).
        self.inputs = dict(inputs or {} if passed is None else passed)
        #: The game's scratch maps, shared with every rule this run calls.
        self.scratch = scratch if scratch is not None else {}
        page_inputs.held_inputs(self.scratch, self.inputs, environment.build.scratch)
        #: The generator ``makeRandom`` seeded in this run.
        self.rng: SeededRandom | None = None

    def _exec(self, node: Node) -> GameValue | Unreturned:
        """As the rule runner, with ``for`` loops: a rule that sums a table walks it."""
        if node.type != "for_statement":
            done: GameValue | Unreturned = super()._exec(node)
            return done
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

    def _eval_update_expression(self, node: Node) -> GameValue:
        """``i++`` and ``--i``: the target moved by one, the old value or the new as the code writes it."""
        target = self._field(node, "argument")
        old: GameValue = self.evaluate(target)
        if isinstance(old, bool) or not isinstance(old, int | float):
            raise RuleRefused(f"`{nodes.own_text(node)[:QUOTED]}` moves {old!r}, not a number")
        new = old + (1 if "++" in nodes.own_text(self._field(node, "operator")) else -1)
        self._assign(target, new)
        return new if nodes.own_text(node).startswith(("++", "--")) else old

    def _step(self, node: Node) -> None:
        if node.type in {"variable_declaration", "lexical_declaration", "expression_statement", "empty_statement"}:
            self._exec(node)
        else:
            self._exec_expression(node)

    def _eval_this(self, node: Node) -> Evaluated:
        """``this``, the screen's actor: its declared state where the environment holds one."""
        if "this" in self.environment.states:
            raise self.environment.states["this"].refuse("this")
        return super()._eval_this(node)

    def attribute(self, name: str, node: Node) -> GameValue:
        """A game attribute as the build and the profile give it."""
        if name == LISTS:
            return {"h": _Sections(self.environment.build.section)}
        if name in self.environment.build.scratch:
            return self.scratch.setdefault(name, {"h": {}})
        return self._ended(Fresh(name), node)

    def _ended(self, value: GameValue, node: Node) -> GameValue:
        """``value``, answered by the profile where ``node`` is not read further."""
        return value if nodes.read_into(node) or not isinstance(value, Fresh) else self.environment.value(value)

    def _member(self, node: Node, target: GameValue, key: GameValue) -> GameValue:
        if isinstance(target, Fresh):
            if key == "length":
                return len(self._as_list(target))
            return self._ended(target.at(key), node)
        found: GameValue = super()._member(node, target, key)
        return found

    def _as_list(self, slot: Fresh) -> list[GameValue]:
        value = self.environment.value(slot)
        return value if isinstance(value, list) else []

    def _eval_member_expression(self, node: Node) -> GameValue:
        found, value = self._bound(node)
        if found:
            return _held(value)
        target = self._field(node, "object")
        prop = nodes.own_text(self._field(node, "property"))
        if nodes.own_text(target).endswith("gameAttributes.h"):
            return self.attribute(prop, node)
        return self._member(node, self.evaluate(target), prop)

    def _eval_subscript_expression(self, node: Node) -> GameValue:
        found, value = self._bound(node)
        if found:
            return _held(value)
        target = self.evaluate(self._field(node, "object"))
        return self._member(node, target, self.evaluate(self._field(node, "index")))

    def _eval_call_expression(self, node: Node) -> GameValue:
        found, value = self._bound(node)
        if found:
            return _held(value)
        callee = self._field(node, "function")
        if callee.type == "member_expression":
            method = nodes.own_text(self._field(callee, "property"))
            receiver = self._field(callee, "object")
            if method in ATTRIBUTE_CALLS:
                return self.attribute(self._attribute_name(node), node)
            if method.startswith(BLOCK):
                return self._run_call(node, method[len(BLOCK):])
            if receiver.type == "identifier" and len(nodes.own_text(receiver)) <= MODULE_ALIAS and method in {SEED, DRAW}:
                return self._seeded(method, node)
            if receiver.type == "identifier" and len(nodes.own_text(receiver)) <= MODULE_ALIAS and receiver.parent == callee:
                engine = self._engine(node)
                if engine is not None:
                    return engine
        called: GameValue = super()._eval_call_expression(node)
        return called

    def _seeded(self, method: str, node: Node) -> GameValue:
        """``makeRandom(seed)`` seeds this run's generator; ``getRandom()`` is its next draw."""
        constants = self.environment.build.rng
        if constants is None:
            raise RuleRefused(f"`{nodes.own_text(node)[:QUOTED]}` draws from a generator this build's facts lack")
        if method == SEED:
            seed = self.evaluate(self._field(node, "arguments").named_children[0])
            if not isinstance(seed, int | float):
                raise RuleRefused(f"`{nodes.own_text(node)[:QUOTED]}` seeds with {seed!r}, not a number")
            self.rng = SeededRandom(constants, int(seed))
            return None
        if self.rng is None:
            raise RuleRefused(f"`{nodes.own_text(node)[:QUOTED]}` draws before any `{SEED}`")
        return self.rng.rand()

    def _attribute_name(self, node: Node) -> str:
        arguments = self._field(node, "arguments").named_children
        name = self.evaluate(arguments[0]) if len(arguments) == 1 else None
        if not isinstance(name, str):
            raise RuleRefused(f"`{nodes.own_text(node)[:QUOTED]}` names no attribute")
        return name

    def _engine(self, node: Node) -> GameValue:
        """The engine's own state a call reads, from the profile; None for a call the evaluator runs."""
        name = self.notes.name(node)
        if name is not None and name.startswith(SERVER):
            held = self.environment.build.server
            if name.removeprefix(SERVER) not in held:
                raise RuleRefused(f"`{name}` is a server variable the build's server pass did not record")
            return _held(held[name.removeprefix(SERVER)])
        if name is None or not name.startswith("engine.") or name[len("engine."):].split("(")[0] in RUN_ON_ARGUMENTS:
            return None
        found, value = self.environment.profile(name)
        if not found:
            raise RuleRefused(f"`{name}` is the engine's state, which the profile does not hold")
        return _held(value)

    def _run_call(self, node: Node, block: str) -> GameValue:
        """Another rule: its stored branch, run with the call's arguments."""
        arguments = [self.evaluate(one) for one in self._field(node, "arguments").named_children]
        keyed = bool(arguments) and isinstance(arguments[0], str)
        name = f"{block}.{arguments[0]}" if keyed else block
        if block in self.environment.passes and arguments:
            passed: GameValue = arguments[0]
            return passed
        if name in self.environment.states:
            raise self.environment.states[name].refuse(term_name(node) or name)
        branch = None if name in self.environment.fresh else self.environment.calls.get(name)
        if branch is None:
            found, family = new_account.value(f"{block}(...)")
            if found and callable(family):
                answer: GameValue = family(*arguments)
                return answer
            raise RuleRefused(f"`{term_name(node) or name}` calls a rule the fact does not store")
        return run_branch(branch, arguments[1:] if keyed else arguments, self.environment, self.scratch, self.inputs)


def _keyed(held: Mapping[str, GameValue] | Mapping[int, GameValue], step: int | str) -> GameValue:
    """A save map's entry ``step``, keyed as text or as a number; 0 where it holds none."""
    for key, value in held.items():
        if str(key) == str(step):
            return value
    return 0


def _held(value: GameValue) -> GameValue:
    """A bound term's value, as the caller bound it: the binding's own type."""
    return value


def _expression(node: Node) -> Node:
    """A loop's test, without the statement a parser may wrap it in."""
    return node.named_children[0] if node.type == "expression_statement" and node.named_children else node


class _Sections(dict[str, GameValue]):
    """The build's sections as ``CustomLists.h`` holds them, each read when a rule first reads it."""

    def __init__(self, section: Callable[[str], GameValue]) -> None:
        super().__init__()
        self._section = section

    def __missing__(self, name: str) -> GameValue:
        value = self._section(name)
        self[name] = value
        return value

    def __contains__(self, name: object) -> bool:
        return True


def run_branch(
    branch: Branch,
    arguments: Sequence[GameValue],
    environment: Environment,
    scratch: dict[str, GameValue] | None = None,
    inputs: Mapping[str, GameValue] | None = None,
) -> GameValue:
    """What ``branch`` returns for ``arguments`` in ``environment``.

    Args:
        scratch: The game's scratch maps, where a calling rule shares its own.
        inputs: The page's inputs, by the term each sets (``{"Holes[31][t][i]": 3}``).

    Raises:
        RuleRefused: If the rule reads a term no kind answers, or a construct the evaluator does not run.
    """
    scope = dict(zip(branch.inputs, arguments, strict=False))
    try:
        passed = page_inputs.passed_on(inputs or {}, branch.expression, branch.statements, branch.inputs)
        runner = EnvironmentRunner(scope, environment, scratch, inputs, passed)
        if branch.statements:
            _tree, block = parsed_statements(tuple(branch.statements))
            runner.run_body(block)
        _tree, node = parsed_expression(branch.expression)
        value: GameValue = runner.evaluate(node)
        return value
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
        raise RuleRefused(f"{type(error).__name__}: {error}") from error

