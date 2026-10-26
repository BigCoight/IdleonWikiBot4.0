"""Running one of the game's own rules over inputs a caller names.

A table the game derives by formula -- the Equinox bar's fill requirement, a
Divinity offering's cost -- is in no data section. The facts pass stores the
expression the game returns for it, as the bundle writes it
(:mod:`core.extract.rule_expressions`), and a repository runs that expression
here. **The formula is therefore never restated in Python**: a patch that
changes a constant or a term changes the stored text, which the patch report
shows, and the values follow.

**Every term the expression reads is named, and a name is what a caller
binds.** The minifier renames receivers and locals on every build -- the same
call is ``m._customBlock_Companions(162)`` in one and ``x._customBlock_Companions
(162)`` in the next -- so a term is named without them:

- ``a.engine.getGameAttribute("Dream")`` and ``a.engine.gameAttributes.h.Dream``
  are ``Dream``, and ``Dream[2]`` is element 2 of it;
- ``m._customBlock_Companions(162)`` is ``Companions(162)``, and a callable bound
  to ``Companions(...)`` answers every call of that block (a block and a game
  attribute can share a name: ``Divinity`` is both);
- ``u.getServerVarLoad("DivCostAfter3")`` is ``server.DivCostAfter3``;
- ``c.randomFloat()`` is ``random.randomFloat()``, and any other call on a
  module the minifier named, ``u.getTotalBoxesOpened()``, is
  ``engine.getTotalBoxesOpened()``;
- ``this._DN1`` stays ``this._DN1``;
- ``c.asNumber(x)``, ``h.string(x)`` and ``n.__cast(x, T)`` are named as ``x``.

**A term nobody bound is refused, never read as zero.** A rule that reads the
player's state has that state bound by the repository that runs it, with the
value it stands for said there; a term the caller did not foresee raises
:class:`RuleRefused`, which the repository records as a problem. The one
fallback is a save read -- a game attribute or a logic block -- that the
new-account table holds (:mod:`core.logic.new_account`): it reads as a fresh
account's value, and the term is recorded for the repository to report.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence
from functools import cache
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.evaluate_body import NO_RETURN
from idleonwikibot.core.extract.evaluate_values import js_truthy, parse_number, unescape
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic import new_account


class RuleRefused(ValueError):
    """A rule read a term nobody bound, or a construct the evaluator cannot run."""


#: What every reported refusal says, which the changelog's hold rule matches.
REFUSED = "refused a read"


def refused_problem(repository: str, what: str, error: Exception) -> str:
    """The problem line for a rule refused while ``repository`` built ``what`` (``row 6``, ``statue 3``)."""
    return f"{repository}: {what} {REFUSED}: {error}"


class ReadsSave(RuleRefused):
    """A refusal its repository means: the value is the player's own state.

    A screen's number that reads a station's fuel, or a fill that is text, has
    nothing a page can show; the row says so and no problem is reported. Every
    other :class:`RuleRefused` a repository catches is reported, naming the row.

    Args:
        message: Why the rule stops.
        shows: What the screen shows there instead, where the repository says
            (``the station's own count``); a page writes it in the row's note.
    """

    def __init__(self, message: str, shows: str | None = None) -> None:
        super().__init__(message)
        self.shows = shows


class PlayerState:
    """A term bound as the player's own state: reading or calling it raises :class:`ReadsSave`.

    A repository binds each save read its rows knowingly do not have (a
    readout of the player's stats, a count the station holds) to one, saying
    what it is; any other unbound read is reported.
    """

    def __init__(self, what: str) -> None:
        self.what = what

    def refuse(self, name: str) -> ReadsSave:
        return ReadsSave(f"`{name}` is {self.what}", shows=self.what)

    def __call__(self, *_: Any) -> Any:
        raise self.refuse("the call")


def player_state(what: str, *terms: str) -> dict[str, PlayerState]:
    """``terms`` bound as the player's own ``what``: a row reading one answers that it reads the save."""
    return dict.fromkeys(terms, PlayerState(what))


def player_states(whats: Mapping[str, str]) -> dict[str, PlayerState]:
    """Each term or block branch bound as the player's own state it names: ``{"FuelCap": "the station's fuel cap"}``."""
    return {term: PlayerState(what) for term, what in whats.items()}


def _round(value: float) -> float:
    """JavaScript's ``Math.round``: half up, ``-2.5`` to ``-2``."""
    return float(math.floor(value + 0.5))


def _pow(base: Any, exponent: Any) -> float:
    """``Math.pow``: an overflow is infinity, as JavaScript gives, not an error."""
    try:
        return float(float(base) ** float(exponent))
    except OverflowError:
        return math.inf


def _log(value: float) -> float:
    return math.log(value) if value > 0 else float("-inf")


#: The ``Math`` functions a rule may call, as JavaScript defines them: each takes
#: its arguments as numbers, so ``Math.round("46")`` is 46.
MATH: dict[str, Callable[..., float]] = {
    "pow": _pow,
    "floor": lambda value: float(math.floor(float(value))),
    "ceil": lambda value: float(math.ceil(float(value))),
    "round": lambda value: _round(float(value)),
    "max": lambda *values: max(float(one) for one in values),
    "min": lambda *values: min(float(one) for one in values),
    "log": _log,
    "sqrt": lambda value: math.sqrt(value),
    "abs": lambda value: abs(value),
    "cos": lambda radians: math.cos(radians),
    "sin": lambda radians: math.sin(radians),
}

#: Engine calls that convert their one argument and are otherwise transparent.
CONVERSIONS: dict[str, Callable[[Any], Any]] = {
    "asNumber": lambda value: float(value),
    "string": lambda value: value if isinstance(value, str) else _number_text(value),
}

#: Engine calls whose receiver is a game attribute's name.
ATTRIBUTE_CALLS = ("getGameAttribute",)

#: The engine call that reads a server variable.
SERVER_CALL = "getServerVarLoad"

#: The engine's random draws. Named ``random.<method>(<arguments>)`` whatever
#: the receiver, so a caller binds the draw a table is taken at.
RANDOM_CALLS = ("randomFloat", "randomInt", "randomFloatBetween")

#: The prefix of the game's logic blocks.
BLOCK = "_customBlock_"

#: What follows a block's name where one binding answers every call of it.
FAMILY = "(...)"

#: JavaScript's own key test, which the game writes for a keyed map:
#: ``Object.prototype.hasOwnProperty.call(map.h, "" + key)``. Run against the
#: map as bound, so the rule's own lookup decides, not a caller's restatement.
HAS_OWN = "Object.prototype.hasOwnProperty.call"

#: The engine's list test, ``D.contains(list, value)``, on a module the minifier names.
CONTAINS = "contains"

#: The longest name the minifier gives a module: a call on one is named
#: ``engine.<method>(...)``, whatever the module is called in this build.
MODULE_ALIAS = 2


def _number_text(value: Any) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _unquoted(node: Node) -> str | None:
    """The value of a string literal, or None."""
    if node.type != "string":
        return None
    return unescape(nodes.own_text(node)[1:-1])


def term_name(node: Node) -> str | None:
    """The minifier-proof name of the term ``node`` reads, or None.

    None where the node is not a term at all -- arithmetic, a literal -- or
    names something through a local the rule did not declare as an input.
    """
    if node.type == "parenthesized_expression" and node.named_children:
        return term_name(node.named_children[0])
    if node.type in {"identifier", "this"}:
        return nodes.own_text(node)
    if node.type == "member_expression":
        return _member_name(node)
    if node.type == "subscript_expression":
        target, index = node.child_by_field_name("object"), node.child_by_field_name("index")
        if target is None or index is None:
            return None
        owner = term_name(target)
        return f"{owner}[{_argument(index)}]" if owner is not None else None
    if node.type == "call_expression":
        return _call_name(node)
    return None


def _member_name(node: Node) -> str | None:
    target, prop = node.child_by_field_name("object"), node.child_by_field_name("property")
    if target is None or prop is None:
        return None
    name = nodes.own_text(prop)
    # `a.engine.gameAttributes.h.Dream` is the attribute `Dream`.
    if target.type == "member_expression" and nodes.own_text(target).endswith("gameAttributes.h"):
        return name
    if target.type == "this":
        return f"this.{name}"
    owner = term_name(target)
    return f"{owner}.{name}" if owner is not None else None


def _call_name(node: Node) -> str | None:
    callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        return None
    method = nodes.own_text(callee.child_by_field_name("property") or callee)
    args = arguments.named_children
    if method in CONVERSIONS or method == "__cast":
        return term_name(args[0]) if args else None
    if method in ATTRIBUTE_CALLS and len(args) == 1:
        return _unquoted(args[0])
    if method == SERVER_CALL and len(args) == 1:
        found = _unquoted(args[0])
        return f"server.{found}" if found is not None else None
    listed = ",".join(_argument(one) for one in args)
    if method in RANDOM_CALLS:
        return f"random.{method}({listed})"
    if method.startswith(BLOCK):
        return f"{method[len(BLOCK):]}({listed})"
    receiver = callee.child_by_field_name("object")
    if receiver is not None and receiver.type == "identifier" and len(nodes.own_text(receiver)) <= MODULE_ALIAS:
        # `u.getTotalBoxesOpened()`: a module the minifier named, renamed next build.
        return f"engine.{method}({listed})"
    owner = term_name(receiver) if receiver is not None else None
    return f"{owner}.{method}({listed})" if owner is not None else None


def _argument(node: Node) -> str:
    """One argument or index as a name writes it: literals as the game wrote them."""
    if node.type == "number":
        return _number_text(parse_number(nodes.own_text(node)))
    if node.type == "binary_expression" and nodes.own_text(node).startswith("0|"):
        right = node.child_by_field_name("right")
        if right is not None:
            return _argument(right)
    named = term_name(node)
    return named if named is not None else nodes.own_text(node)


class RuleRunner(Evaluator):
    """The data evaluator, with every term looked up in the caller's bindings.

    Args:
        bindings: Values by term name (see :func:`term_name`). A callable bound
            to ``<block>(...)`` (``Companions(...)``) answers every call of that
            block, with the call's arguments.
    """

    def __init__(self, bindings: Mapping[str, Any]) -> None:
        super().__init__(scope=dict(bindings))
        #: The bindings, and every local the expression assigns as it runs.
        self.bindings = self.scope
        #: The terms the caller bound, which a new account's value never overrides.
        self.given = frozenset(bindings)

    def _bound(self, node: Node) -> tuple[bool, Any]:
        name = term_name(node)
        if name is not None and name in self.bindings:
            found = self.bindings[name]
            if isinstance(found, PlayerState):
                raise found.refuse(name)
            return True, found
        return False, None

    def _new_account(self, name: str) -> Any:
        """A save read nothing binds, at a fresh account's value; refused if the table lacks it.

        The value is kept with the bindings, so a rule that pushes onto it sees its own push.
        """
        found, value = new_account.value(name)
        if not found:
            raise RuleRefused(f"`{name}` is not bound")
        new_account.note_filled(name)
        self.bindings[name] = value
        return value

    def _eval_binary_expression(self, node: Node) -> Any:
        """As the data evaluator, with ``&&`` and ``||`` short-circuiting.

        A rule guards an assignment with them --
        ``2<n&&(s=s*Math.pow(1.4,n-2))`` -- and evaluating the right side
        regardless applies the guarded step to every row.
        """
        operator = nodes.own_text(self._field(node, "operator"))
        if operator not in {"&&", "||"}:
            return super()._eval_binary_expression(node)
        left = self.evaluate(self._field(node, "left"))
        if js_truthy(left) == (operator == "||"):
            return left
        return self.evaluate(self._field(node, "right"))

    def _exec(self, node: Node) -> Any:
        """As the data evaluator, with ``if`` and blocks: a rule's statements set a
        scratch value only where a row asks for it."""
        if node.type == "statement_block":
            for statement in node.named_children:
                outcome = self._exec(statement)
                if outcome is not NO_RETURN:
                    return outcome
            return NO_RETURN
        if node.type == "if_statement":
            if js_truthy(self.evaluate(self._field(node, "condition"))):
                return self._exec(self._field(node, "consequence"))
            other = node.child_by_field_name("alternative")
            if other is None:
                return NO_RETURN
            return self._exec(other.named_children[-1] if other.type == "else_clause" else other)
        return super()._exec(node)

    def _eval_this(self, node: Node) -> Any:
        """The actor a rule is run on, bound as ``this``: its fields are read and set on it."""
        if "this" not in self.bindings:
            raise RuleRefused("`this` is not bound")
        found = self.bindings["this"]
        if isinstance(found, PlayerState):
            raise found.refuse("this")
        return found

    def _eval_identifier(self, node: Node) -> Any:
        found, value = self._bound(node)
        if found:
            return value
        raise RuleRefused(f"`{nodes.own_text(node)}` is not bound")

    def _eval_member_expression(self, node: Node) -> Any:
        found, value = self._bound(node)
        if found:
            return value
        prop = node.child_by_field_name("property")
        target = node.child_by_field_name("object")
        if prop is not None and target is not None and nodes.own_text(prop) == "length":
            return len(self.evaluate(target))
        if target is not None and target.type == "member_expression" and nodes.own_text(target).endswith("gameAttributes.h"):
            return self._new_account(term_name(node) or nodes.own_text(node))
        if target is not None and term_name(target) is not None:
            return super()._eval_member_expression(node)
        raise RuleRefused(f"`{nodes.own_text(node)[:80]}` is not bound")

    def _eval_subscript_expression(self, node: Node) -> Any:
        found, value = self._bound(node)
        if found:
            return value
        name = term_name(node)
        root = _save_root(node)
        if name is not None and root is not None and root not in self.given and new_account.value(name)[0]:
            return self._new_account(name)
        return super()._eval_subscript_expression(node)

    def _eval_call_expression(self, node: Node) -> Any:
        found, value = self._bound(node)
        if found:
            return value
        callee = self._field(node, "function")
        arguments = [self.evaluate(one) for one in self._field(node, "arguments").named_children]
        if callee.type != "member_expression":
            raise RuleRefused(f"`{nodes.own_text(node)[:80]}` calls no method")
        method = nodes.own_text(self._field(callee, "property"))
        receiver = nodes.own_text(self._field(callee, "object"))
        if method in ATTRIBUTE_CALLS and len(arguments) == 1 and isinstance(arguments[0], str):
            return self._new_account(arguments[0])
        if receiver == "Math" and method in MATH:
            return MATH[method](*arguments)
        if method in CONVERSIONS:
            return CONVERSIONS[method](arguments[0])
        if method == "__cast":
            return arguments[0]
        if method == "replace" and len(arguments) == 3:
            # The engine's `StringTools.replace(text, old, new)`: every occurrence.
            return str(arguments[0]).replace(str(arguments[1]), str(arguments[2]))
        if method == CONTAINS and len(arguments) == 2 and len(receiver) <= MODULE_ALIAS:
            # The engine's `Lambda.has(list, value)`: whether any entry equals it.
            if not isinstance(arguments[0], list):
                raise RuleRefused(f"`{nodes.own_text(node)[:80]}` tests something not bound as a list")
            return arguments[1] in arguments[0]
        if nodes.own_text(callee) == HAS_OWN and len(arguments) == 2:
            # A lookup in one of the game's keyed maps, bound as a mapping.
            if not isinstance(arguments[0], Mapping):
                raise RuleRefused(f"`{nodes.own_text(node)[:80]}` tests a key of something not bound as a map")
            return str(arguments[1]) in arguments[0]
        if method.startswith(BLOCK):
            name = f"{method[len(BLOCK):]}{FAMILY}"
            family = self.bindings.get(name)
            if not callable(family) and new_account.value(name)[0]:
                family = self._new_account(name)
            if isinstance(family, PlayerState):
                raise family.refuse(term_name(node) or name)
            if callable(family):
                return family(*arguments)
            raise RuleRefused(f"`{term_name(node)}` is not bound")
        target = self.evaluate(self._field(callee, "object"))
        if isinstance(target, list) and method == "indexOf" and len(arguments) == 1:
            # `Array.indexOf`: the first entry equal to it, or -1.
            return next((at for at, one in enumerate(target) if one == arguments[0]), -1)
        if isinstance(target, list) and method == "push":
            # A rule that builds a list pushes onto a temporary it emptied first.
            target.extend(arguments)
            return len(target)
        if isinstance(target, str):
            if method == "indexOf":
                return target.find(str(arguments[0]))
            if method == "substring":
                return target[int(arguments[0]) : int(arguments[1]) if len(arguments) > 1 else None]
            return self._invoke(node, target, method, arguments)
        raise RuleRefused(f"`{term_name(node) or nodes.own_text(node)[:80]}` is not bound")


def _save_root(node: Node) -> str | None:
    """The game attribute a chain of subscripts starts from, or None where it starts elsewhere.

    ``a.engine.getGameAttribute("Spelunk")[52]`` starts from ``Spelunk``; ``s[2]`` from a local.
    """
    while node.type in {"subscript_expression", "parenthesized_expression"}:
        inner = node.child_by_field_name("object") if node.type == "subscript_expression" else node.named_children[0]
        if inner is None:
            return None
        node = inner
    if node.type == "call_expression":
        callee = node.child_by_field_name("function")
        prop = callee.child_by_field_name("property") if callee is not None and callee.type == "member_expression" else None
        if prop is not None and nodes.own_text(prop) in ATTRIBUTE_CALLS:
            return term_name(node)
        return None
    if node.type == "member_expression":
        target = node.child_by_field_name("object")
        if target is not None and nodes.own_text(target).endswith("gameAttributes.h"):
            return term_name(node)
    return None


@cache
def _parsed(expression: str) -> tuple[Tree, Node]:
    """The expression's syntax node, kept with the tree that owns it."""
    tree = parse(f"({expression});".encode())
    statement = tree.root_node.named_children[0]
    return tree, statement.named_children[0]


@cache
def _parsed_statements(statements: tuple[str, ...]) -> tuple[Tree, Node]:
    """The statements as one block, kept with the tree that owns it."""
    tree = parse(("{" + "\n".join(statements) + "}").encode())
    return tree, tree.root_node.named_children[0]


def parsed_expression(expression: str) -> tuple[Tree, Node]:
    """A rule's return expression as a syntax node, with the tree that owns it."""
    return _parsed(expression)


def parsed_statements(statements: tuple[str, ...]) -> tuple[Tree, Node]:
    """A rule's statements as one block node, with the tree that owns it."""
    return _parsed_statements(statements)


def exact_levels(expression: str, level: str) -> set[int]:
    """Every whole number ``expression`` tests the term ``level`` equal to.

    ``101 == ArcadeUpg[t] ? 2 : 100 == ArcadeUpg[t] ? 5 : ...`` tests
    ``ArcadeUpg[t]`` against 100 and 101: the levels a rule prices or treats on
    their own. Only ``==`` and ``!=`` against a number literal count.
    """
    _tree, node = _parsed(expression)
    found: set[int] = set()
    stack = [node]
    while stack:
        one = stack.pop()
        stack.extend(one.named_children)
        if one.type != "binary_expression":
            continue
        operator = one.child_by_field_name("operator")
        if operator is None or nodes.own_text(operator) not in {"==", "===", "!=", "!=="}:
            continue
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        for side, other in ((left, right), (right, left)):
            if side is not None and other is not None and other.type == "number" and term_name(side) == level:
                value = parse_number(nodes.own_text(other))
                if float(value).is_integer():
                    found.add(int(value))
    return found


def run_rule(
    expression: str,
    inputs: Sequence[str] = (),
    arguments: Sequence[Any] = (),
    bindings: Mapping[str, Any] | None = None,
    statements: Sequence[str] = (),
) -> Any:
    """What ``expression`` returns, with its inputs and terms bound.

    Args:
        expression: A rule's return expression, as the facts pass stored it.
        inputs: The rule's parameter names, as the facts pass stored them.
        arguments: A value per input, in order. Fewer arguments than inputs
            leaves the rest unbound, so a rule that reads one refuses.
        bindings: Every other term the rule reads, by :func:`term_name`.
        statements: Declarations and assignments to run first, as the facts
            pass stored them -- where the return reads a local they declare.

    Raises:
        RuleRefused: If the rule reads a term with no binding, or uses a
            construct the evaluator does not run.
    """
    scope: dict[str, Any] = dict(bindings or {})
    scope.update(zip(inputs, arguments, strict=False))
    _tree, node = _parsed(expression)
    try:
        runner = RuleRunner(scope)
        if statements:
            _block_tree, block = _parsed_statements(tuple(statements))
            runner.run_body(block)
        return runner.evaluate(node)
    except (ExtractionError, KeyError, IndexError, TypeError, ZeroDivisionError) as error:
        raise RuleRefused(f"{type(error).__name__}: {error}") from error
