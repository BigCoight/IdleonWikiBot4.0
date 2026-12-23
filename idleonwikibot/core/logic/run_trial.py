"""A rule run on a trial account: every term nothing answers taken for one number, and named.

A repository's rule refuses a term the build does not hold (:mod:`core.logic.rule_environment`). A
trial asks another question: what does the rule give when one input moves and everything else stays
where it is? A total an event works out (``DNSM.AlchBubbles.Y12``), an actor's field or a random draw
then stands at :attr:`Trial.rest`, or at what the trial sets, and the run lists it in
:attr:`Trial.assumed`: **a result says what it took for granted**.

:class:`TrialRunner` runs the rest of what the game's stat rules write past the environment's runner:
``break``, ``i += x``, ``delete m[k]``, a map made and filled as the rule runs, ``Object.keys`` and
``charAt``. A name of the build's own data that it does not hold is refused, as everywhere.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field, replace

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.arithmetic import number, whole
from idleonwikibot.core.extract.evaluate_body import NO_RETURN, Unreturned
from idleonwikibot.core.logic.environment_values import Fresh, GameValue, Path
from idleonwikibot.core.logic.rule_environment import (
    Branch,
    Environment,
    EnvironmentRunner,
    run_branch,
)
from idleonwikibot.core.logic.run_rule import CONTAINS, RuleRefused
from idleonwikibot.core.logic.term_names import RANDOM_CALLS
from idleonwikibot.core.logic.trial_account import (
    ENTRIES,
    LOCAL,
    Engine,
    FilledMap,
    Trial,
    Unfilled,
    UnfilledNumber,
    written_slot,
)
from idleonwikibot.overrides.constants import bot_parameter

#: The engine's draws, by how the engine names them, as a trial names one.
DRAW = "random draw"


#: The most rules one run may call before it is refused.
MOST_CALLS = bot_parameter(20_000, why="several times what the damage formula, the longest, calls")
#: How much of a list's code names it where a rule reads past its end.
LISTED = bot_parameter(40, why="enough of the code to find the list")
#: The first parameter of every block, the key it is asked for, which the minifier always names so.
KEY = "e"


class _Break(Exception):
    """A ``break``: leaves the innermost loop."""


@dataclass(frozen=True, slots=True)
class TrialEnvironment(Environment):
    """An environment whose rules run on a trial account."""

    trial: Trial = field(default_factory=Trial)

    def profile(self, term: str) -> tuple[bool, GameValue]:
        """The fresh account's value, one copy a run: its rules share what one of them pushes onto it."""
        if term not in self.trial.profile:
            self.trial.profile[term] = Environment.profile(self, term)
        return self.trial.profile[term]

    def value(self, slot: Fresh) -> GameValue:
        """A slot's value: what the trial sets, else the fresh account's; a 0, or an entry nothing fills, is the trial's rest."""
        if (slot.attribute, slot.path) in self.trial.written:
            return self.trial.written[slot.attribute, slot.path]
        found: GameValue = Environment.value(self, slot)
        if found is not None and (isinstance(found, bool) or found != 0):
            return found
        self.trial.read.add((slot.attribute, slot.path))
        if any(name == slot.attribute and path[:len(slot.path)] == slot.path for name, path in self.slots):
            return UnfilledNumber.of(self.trial.rest, Unfilled(slot.attribute, slot.path))  # a map the trial set an entry of
        if self.trial.rest or isinstance(slot, Unfilled):
            self.trial.assumed[written_slot(slot.attribute, slot.path)] = None
        return UnfilledNumber.of(self.trial.rest, Unfilled(slot.attribute, slot.path))

    def runner(self, scope: Mapping[str, GameValue], scratch: dict[str, GameValue] | None,
               inputs: Mapping[str, GameValue] | None, passed: Mapping[str, GameValue] | None) -> EnvironmentRunner:
        return TrialRunner(scope, self, scratch, inputs, passed)


def trial_environment(environment: Environment, trial: Trial) -> TrialEnvironment:
    """``environment`` as a trial account reads it."""
    return TrialEnvironment(environment.build, environment.calls, environment.slots, environment.states,
                            environment.passes, environment.fresh, trial)


#: The steps from the engine to its attributes: ``a.engine.gameAttributes.h.Lv0``.
ENGINE, ATTRIBUTES = "engine", "gameAttributes"


class TrialRunner(EnvironmentRunner):
    """The environment's runner on a trial account."""

    environment: TrialEnvironment

    def attribute(self, name: str, node: Node) -> GameValue:
        if name in self.environment.build.scratch:
            return self.scratch.setdefault(name, {ENTRIES: FilledMap(Unfilled(name))})
        if name in self.scratch:
            return self.scratch[name]
        return super().attribute(name, node)

    def _eval_member_expression(self, node: Node) -> GameValue:
        if nodes.own_text(self._field(node, "property")) == ENGINE and self._field(node, "object").type == "identifier":
            return Engine()
        return super()._eval_member_expression(node)

    def _member(self, node: Node, target: GameValue, key: GameValue) -> GameValue:
        if isinstance(target, Engine):
            return target if key in (ATTRIBUTES, ENTRIES) else self.attribute(str(key), node)
        if isinstance(target, UnfilledNumber):
            return self._ended(target.slot.at(key), node) if key != "length" else 0
        if key == "length" and isinstance(target, int | float):
            return 0
        if isinstance(target, FilledMap) and str(key) not in target:
            return self._ended(target.at.at(key), node)
        if isinstance(target, list) and isinstance(key, int | float) and not 0 <= key < len(target):
            # The game reads past the end as nothing, which it counts as 0.
            return self._ended(Unfilled(nodes.own_text(self._field(node, "object"))[-LISTED:]).at(key), node)
        return super()._member(node, target, key)

    def _eval_new_expression(self, node: Node) -> GameValue:
        made: GameValue = super()._eval_new_expression(node)
        assert made is not None
        return {ENTRIES: FilledMap(Unfilled(LOCAL))}

    def _assign(self, target: Node, value: GameValue) -> None:
        holder = target.child_by_field_name("object")
        if holder is not None and target.type == "member_expression" and isinstance(self._engine_of(holder), Engine):
            self.scratch[nodes.own_text(self._field(target, "property"))] = value
            return
        slot = self._unwritten(holder) if holder is not None else None
        if slot is not None:
            at = slot.at(self._key_of(target))
            self.environment.trial.written[at.attribute, at.path] = value
            return
        super()._assign(target, value)
        entries = next((held for key, held in value.items() if key == ENTRIES), None) if isinstance(value, Mapping) else None
        if holder is None or not isinstance(entries, FilledMap) or entries.at.attribute != LOCAL:
            return
        held = self.evaluate(holder)
        if isinstance(held, FilledMap):
            entries.at = held.at.at(self._key_of(target))

    def _unwritten(self, holder: Node) -> Unfilled | None:
        """The slot ``holder`` is, where nothing the run holds is there to write into."""
        held = self.evaluate(holder)
        if isinstance(held, UnfilledNumber):
            return held.slot
        return Unfilled(held.attribute, held.path) if isinstance(held, Fresh) else None

    def _key_of(self, target: Node) -> GameValue:
        """What ``target`` names in what holds it: its index, or its property."""
        index = target.child_by_field_name("index")
        return self.evaluate(index) if index is not None else nodes.own_text(self._field(target, "property"))

    def _engine_of(self, holder: Node) -> GameValue:
        """The engine where ``holder`` is its attributes, else nothing."""
        text = nodes.own_text(holder)
        return self.evaluate(holder) if text.endswith(f"{ATTRIBUTES}.{ENTRIES}") else None

    def _exec(self, node: Node) -> GameValue | Unreturned:
        if node.type == "break_statement":
            raise _Break
        if node.type != "for_statement":
            return super()._exec(node)
        try:
            return super()._exec(node)
        except _Break:
            return NO_RETURN

    def _eval_augmented_assignment_expression(self, node: Node) -> GameValue:
        """``i += x``, and the same for ``-``, ``*`` and ``/``."""
        target = self._field(node, "left")
        old, by = self.evaluate(target), self.evaluate(self._field(node, "right"))
        symbol = nodes.own_text(self._field(node, "operator"))
        if symbol == "+=" and (isinstance(old, str) or isinstance(by, str)):
            new: GameValue = f"{old}{by}"
        else:
            new = _changed(old, symbol, by)
            if new is None:
                raise self._unsupported(node)
        self._assign(target, new)
        return new

    def _eval_unary_expression(self, node: Node) -> GameValue:
        if nodes.own_text(self._field(node, "operator")) != "delete":
            return super()._eval_unary_expression(node)
        target = self._field(node, "argument")
        held = self.evaluate(self._field(target, "object"))
        if isinstance(held, FilledMap):
            held.pop(str(self._key_of(target)), None)
        return True

    def _eval_call_expression(self, node: Node) -> GameValue:
        callee = self._field(node, "function")
        if callee.type == "member_expression" and not self._bound(node)[0]:
            method = nodes.own_text(self._field(callee, "property"))
            answered, value = self._answered(method, self._field(callee, "object"),
                                             self._field(node, "arguments").named_children)
            if answered:
                return value
        return super()._eval_call_expression(node)

    def _answered(self, method: str, receiver: Node, arguments: Sequence[Node]) -> tuple[bool, GameValue]:
        """Whether a trial answers this call itself, and with what."""
        if method in RANDOM_CALLS:
            return True, self._draw(method, arguments)
        if method == "call" and nodes.own_text(receiver).endswith("hasOwnProperty"):
            return self._held_slot(self.evaluate(arguments[0]), self.evaluate(arguments[1]))
        if method == "__cast":
            return True, self.evaluate(arguments[0])
        if nodes.own_text(receiver) == "Object" and method == "keys":
            held = self.evaluate(arguments[0])
            return True, [*held] if isinstance(held, Mapping) else []
        if method == CONTAINS and len(arguments) == 2 and self._empty(arguments[0]):
            return True, False
        if method == "getBehavior":
            actor = self.evaluate(receiver)
            actor = actor.slot if isinstance(actor, UnfilledNumber) else actor
            if isinstance(actor, Fresh):
                return True, Unfilled(actor.attribute, (*actor.path, str(self.evaluate(arguments[0]))))
        if method == "indexOf" and self._empty(receiver):
            return True, -1
        if method == "charAt":
            text = self.evaluate(receiver)
            if isinstance(text, str):
                at = whole(self.evaluate(arguments[0]))
                return True, text[at:at + 1] if at >= 0 else ""
        return False, None

    def _held_slot(self, held: GameValue, key: GameValue) -> tuple[bool, GameValue]:
        """Whether a map nothing filled holds ``key``: where the trial sets a slot under it."""
        at = held.at if isinstance(held, FilledMap) and str(key) not in held else held.slot if isinstance(held, UnfilledNumber) else held
        if not isinstance(at, Fresh):
            return False, None
        slot = at.at(key)
        return True, any(attribute == slot.attribute and path[:len(slot.path)] == slot.path for attribute, path in self.environment.slots)

    def _empty(self, node: Node) -> bool:
        """Whether ``node`` is a list no save has written."""
        held = self.evaluate(node)
        return isinstance(held, Fresh) or held is None or isinstance(held, int | float)

    def _draw(self, method: str, arguments: Sequence[Node]) -> float:
        """The draw at the trial's place in its range."""
        trial = self.environment.trial
        trial.assumed[DRAW] = None
        if not arguments:
            return trial.draw
        low, high = (number(self.evaluate(one), method) for one in arguments)
        if method == "randomInt":
            return low + min(int(trial.draw * (high - low + 1)), int(high - low))
        return low + trial.draw * (high - low)

    def _engine(self, node: Node) -> GameValue:
        try:
            return super()._engine(node)
        except RuleRefused:
            name = self.notes.name(node)
            if name is None:
                raise
            self.environment.trial.assumed[name] = None
            return self.environment.trial.rest

    def _run_call(self, node: Node, block: str) -> GameValue:
        """Another rule by its key, or a block that is one rule and takes its key as its first argument."""
        self.environment.trial.called += 1
        if self.environment.trial.called > MOST_CALLS:
            raise RuleRefused(f"the run called more than {MOST_CALLS} rules")
        arguments = [self.evaluate(one) for one in self._field(node, "arguments").named_children]
        first = arguments[0] if arguments else None
        named = f"{block}.{first}"
        given = next((one.answer for one in self.environment.trial.calls if one.answers(block, arguments)), None)
        if given is not None:
            return given
        if block in self.environment.passes or not isinstance(first, str) or named in self.environment.states:
            return self._taken(node, block, arguments)
        if named in self.environment.calls:
            return run_branch(keyed(self.environment.calls[named], first), [first, *arguments[1:]], self.environment, self.scratch, self.inputs)
        if block in self.environment.calls:
            return run_branch(self.environment.calls[block], arguments, self.environment, self.scratch, self.inputs)
        return self._taken(node, block, arguments)

    def _taken(self, node: Node, block: str, arguments: Sequence[GameValue]) -> GameValue:
        """A call as the environment answers it, else at the trial's rest."""
        if block in self.environment.passes or block in self.environment.calls:
            return super()._run_call(node, block)
        trial = self.environment.trial
        trial.assumed[f"{block}({', '.join(repr(one) for one in arguments)})"] = None
        return trial.rest


@dataclass(frozen=True, slots=True)
class _Keyed:
    """A block's branch that also takes the key it was asked for, first."""

    inputs: Sequence[str]
    statements: Sequence[str]
    expression: str


def keyed(rule: Branch, key: str) -> Branch:
    """``rule`` taking its key first, by the name its block's shared statements read it under."""
    return _Keyed([KEY if KEY not in rule.inputs else f"{KEY} {key}", *rule.inputs], rule.statements, rule.expression)


def _changed(old: GameValue, symbol: str, by: GameValue) -> float | None:
    """``old`` after ``symbol`` with ``by``; None for a symbol no rule writes."""
    if symbol == "|=":
        return whole(old) | whole(by)
    first, second = number(old, symbol), number(by, symbol)
    match symbol:
        case "+=":
            return first + second
        case "-=":
            return first - second
        case "*=":
            return first * second
        case "/=":
            return first / second if second else float("inf")
        case _:
            return None


def run_trial(rule: Branch, key: str, arguments: Sequence[GameValue], environment: Environment, trial: Trial,
              slots: Mapping[tuple[str, Path], GameValue]) -> float:
    """What the branch ``rule`` of a block, asked for by ``key``, gives for ``arguments`` on a trial account with ``slots`` set.

    Raises:
        RuleRefused: If the rule runs something no runner does, or gives no number.
    """
    account = replace(trial_environment(environment, replace(trial, written={}, profile={}, called=0)), slots={**environment.slots, **slots})
    try:
        value = run_branch(keyed(rule, key), [key, *arguments], account)
    except (OverflowError, ValueError) as error:
        raise error if isinstance(error, RuleRefused) else RuleRefused(f"{type(error).__name__}: {error}") from error
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise RuleRefused(f"the rule gives {value!r}, not a number")
    return float(value)
