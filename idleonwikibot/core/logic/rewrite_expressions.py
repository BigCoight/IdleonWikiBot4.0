"""Render an expression node: literals, operators, member access, calls.

One class per node category rather than one of 729 lines, so a reader opens the
file for the kind of node they are chasing. The handlers are found by name --
:meth:`NodeRenderer._node` looks up
``_n_<node type>`` on ``self`` -- so which module a handler lives in is invisible
at the call site, and the grouping is free to follow what a person would look for.

This one inherits :class:`~logic.rewrite_idioms.Idioms` rather than the bare
renderer because the operator handlers ask it questions: a `==` may be a
membership test, and only the idiom recognisers know.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.logic.engine_names import SCRIPT
from idleonwikibot.core.logic.rewrite_base import (
    CACHE_CONTAINERS,
    CACHE_NAME,
    CACHE_PREFIX,
    DATA_CONTAINERS,
    ENGINE_CALLS,
    FLIPPED,
    INDEX_TESTS,
    MATH_FUNCTIONS,
    STATE_ACCESSORS,
    STATE_PREFIX,
    TRANSPARENT_CALLS,
    WORD_OPERATORS,
    _is_atomic,
    _is_num_literal,
    _span,
    _unwrap,
    plain_number,
)
from idleonwikibot.core.logic.rewrite_idioms import Idioms

#: Stencyl's collection helpers, two of which have a settled reading. Named
#: here rather than in `engine_names` because this is about how a call is
#: *printed*, and that module is about what a letter *is*.
UTILS = "Utils"


#: How many equality tests an `||` chain needs before it is folded into a
#: membership test. Two reads perfectly well as `a == 1 or a == 2`; the corpus
#: reaches 30, which does not.
_MEMBERS = 4


class Expressions(Idioms):
    """How each kind of expression node is printed."""

    # -- literals ------------------------------------------------------

    def _n_number(self, node: Node) -> str:
        return plain_number(self.text(node))

    def _n_string(self, node: Node) -> str:
        return self.text(node)

    def _n_identifier(self, node: Node) -> str:
        name = self.text(node)
        substituted = self._substituted(node)
        if substituted is not None:
            return substituted
        # An input's name is per-rule and beats the global table: `t` means one
        # thing in this branch and another in the next, which is exactly what a
        # global rename could not express.
        if name in self.inputs:
            return self.inputs[name]
        return self.names.get(name, name)

    def _n_true(self, node: Node) -> str:
        return "true"

    def _n_false(self, node: Node) -> str:
        return "false"

    def _n_null(self, node: Node) -> str:
        return "null"

    def _n_undefined(self, node: Node) -> str:
        return "undefined"

    # -- structure -----------------------------------------------------

    def _n_parenthesized_expression(self, node: Node) -> str:
        rendered = self._node(node.named_children[0])
        # Judge by what came out, not what went in: `(0 | x)` rewrites to
        # `floor(x)`, which needs no parentheses even though the original did.
        return rendered if _is_atomic(rendered) else f"({rendered})"
    def _n_augmented_assignment_expression(self, node: Node) -> str:
        """`x += v` where its value is used, bracketed like any assignment."""
        left = self._field(node, "left")
        right = self._field(node, "right")
        op = self._field(node, "operator")
        if left is None or right is None or op is None:
            return " ".join(self.text(node).split())
        return f"({self._node(left)} {self.text(op)} {self._node(right)})"

    def _n_function_expression(self, node: Node) -> str:
        """A function used as a value, where no statement can hold it as a block.

        One line: its parameters, then its statements joined by `;`. Printed
        raw it was the compiler's JavaScript.
        """
        parameters = self._field(node, "parameters")
        body = self._field(node, "body")
        names = (
            ", ".join(self.text(one) for one in parameters.named_children)
            if parameters is not None
            else ""
        )
        if body is None:
            return f"function({names})"
        rendered = self._node(body) if body.type == "statement_block" else self._node(body)
        joined = "; ".join(line.strip() for line in rendered.split("\n") if line.strip())
        return f"function({names}): {joined}" if joined else f"function({names})"

    def _n_arrow_function(self, node: Node) -> str:
        return self._n_function_expression(node)

    def _n_update_expression(self, node: Node) -> str:
        return " ".join(self.text(node).split())

    def _n_new_expression(self, node: Node) -> str:
        constructor = self._field(node, "constructor")
        arguments = self._field(node, "arguments")
        args = (
            ", ".join(self._node(a) for a in arguments.named_children)
            if arguments is not None
            else ""
        )
        engine = self._receiver(constructor)
        if engine:
            # `new l()` is a `haxe.ds.StringMap` because the bundle registers it
            # as one, so this is a reading rather than a guess.
            return f"new {engine}({args})"
        name = self._node(constructor) if constructor is not None else "?"
        return f"new {name}({args})"

    def _membership(self, node: Node) -> str | None:
        """An `||` chain of equality tests on one name, as `x in (a, b, c)`.

        Only when **every** arm tests the same subject against a literal. One
        arm asking something else makes the chain a different question, and
        folding the rest of it would hide that arm inside a list where a reader
        would never look for it. Nine rules qualify; the longest asks 30 times.

        The subject is compared as rendered text rather than by node, because
        `save.X[0]` written twice is two nodes and one subject.
        """
        arms = _or_arms(node)
        if len(arms) < _MEMBERS:
            return None
        subject: str | None = None
        values: list[str] = []
        for arm in arms:
            left = self._field(arm, "left")
            right = self._field(arm, "right")
            operator = self._field(arm, "operator")
            if left is None or right is None or operator is None:
                return None
            if self.text(operator) != "==":
                return None
            # Either side may hold the literal; the de-yoda below has not run.
            if _is_num_literal(right) and not _is_num_literal(left):
                name, value = self._node(left), self._node(right)
            elif _is_num_literal(left) and not _is_num_literal(right):
                name, value = self._node(right), self._node(left)
            else:
                return None
            if subject is None:
                subject = name
            elif name != subject:
                return None
            values.append(value)
        if subject is None:
            return None
        return f"{subject} in ({', '.join(values)})"

    def _n_binary_expression(self, node: Node) -> str:
        left = self._field(node, "left")
        right = self._field(node, "right")
        op = self._field(node, "operator")
        if left is None or right is None or op is None:
            return " ".join(self.text(node).split())
        operator = self.text(op)

        # `x | 0` and `0 | x` are the compiler's integer cast.
        if operator == "|":
            for a, b in ((left, right), (right, left)):
                if b.type == "number" and self.text(b) == "0":
                    return f"floor({self._node(a)})"

        # `"" + x` is the compiler coercing a value to a string, which is what
        # `str(x)` says.
        if operator == "+":
            coerced = self._string_coercion(left, right)
            if coerced is not None:
                return coerced

        # `x * 1` and `x + 0` say nothing, so they go.
        identity = self._identity(left, right, operator)
        if identity is not None:
            return identity

        # `-1 != x.indexOf(y)` is a membership test the compiler spelled with an
        # index. `y in x` is what it means, and reads as what a person would ask.
        if operator in INDEX_TESTS:
            index_test = self._index_test(left, right, operator)
            if index_test is not None:
                return index_test

        # `t == 32 || t == 1 || t == 6 || ...` asks one question, and asks it
        # once per value. `Summoning.VaultUpgBonus` spells it 30 times in a row
        # -- including `t == 999` twice, which is the game's own duplicate and
        # is kept, because dropping it would be editing the game rather than
        # reading it. The order is the game's too.
        if operator == "||":
            members = self._membership(node)
            if members is not None:
                return members

        # De-yoda: a literal on the left of a comparison reads backwards -- `9 > i`
        # is the game asking `i < 9`. The operator flips with the operands so the
        # claim is unchanged; the `<=`/`>=` swaps are the ones easy to get wrong
        # under a hurried edit, so they are pinned by tests.
        if operator in FLIPPED and _is_num_literal(left) and not _is_num_literal(right):
            return f"{self._node(right)} {FLIPPED[operator]} {self._node(left)}"

        return f"{self._node(left)} {WORD_OPERATORS.get(operator, operator)} {self._node(right)}"

    def _n_unary_expression(self, node: Node) -> str:
        op = self._field(node, "operator")
        arg = self._field(node, "argument")
        if op is None or arg is None:
            return " ".join(self.text(node).split())
        operator = self.text(op)
        rendered = self._node(arg)
        if operator == "!" and arg.type == "number":
            # `!0` is true, `!1` is false.
            return "false" if rendered == "1" else "true"
        if operator == "!":
            negated = self._negated_membership(arg)
            if negated is not None:
                # `!Utils.contains(x, y)` is `y not in x`. Printed here rather
                # than as `!y in x`, which is a different claim: `!` binds to
                # the left operand and the sentence comes out saying the wrong
                # thing. The same shape `.indexOf` already has in
                # `rewrite_idioms._index_test`, one call along.
                return negated
        if operator == "!":
            # `not` is the word the page uses everywhere else -- `not in`,
            # `is not set`, `if not c then` -- and `!` is the compiler's. Four
            # sites kept the compiler's, and a reader who met one had to know
            # two negations. Bracketed unless the operand needs no brackets,
            # because `not a == b` reads as `not (a == b)` and the JavaScript
            # it stands for is `(!a) == b`.
            inside = rendered if _is_atomic(rendered) else f"({rendered})"
            return f"not {inside}"
        return f"{operator}{rendered}"

    def _n_ternary_expression(self, node: Node) -> str:
        condition = self._field(node, "condition")
        consequence = self._field(node, "consequence")
        alternative = self._field(node, "alternative")
        if condition is None or consequence is None or alternative is None:
            return " ".join(self.text(node).split())
        return (
            f"if {self._node(condition)} "
            f"then {self._node(consequence)} "
            f"else {self._node(alternative)}"
        )

    def _n_assignment_expression(self, node: Node) -> str:
        """An assignment where its value is used: bracketed, or its target.

        **Value position only.** A statement reaches
        :meth:`_assignment_text` instead. Here the assignment's value is read by
        whatever holds it, and printed bare it gave `if null == r = temp = e = 0:`
        -- a comparison against `r` followed by three assignments, which is not
        what the game does and not anything at all. Bracketed it is
        `null == (r = temp = e = 0)`. One already printed on its own line
        above the statement is its target.
        """
        lifted = self._lifted.get(_span(node))
        if lifted is not None:
            return lifted
        return f"({self._assignment_text(node)})"

    def _target(self, node: Node) -> str:
        """Render the left of an assignment: a place, never a value."""
        if node.type == "identifier":
            name = self.text(node)
            if self._substituted(node) is not None:
                return self.inputs.get(name, self.names.get(name, name))
        return self._node(node)

    def _n_subscript_expression(self, node: Node) -> str:
        obj = self._field(node, "object")
        index = self._field(node, "index")
        if obj is None or index is None:
            return " ".join(self.text(node).split())
        return f"{self._node(obj)}[{self._node(index)}]"

    def _n_array(self, node: Node) -> str:
        return "[" + ", ".join(self._node(c) for c in node.named_children) + "]"

    # -- the interesting cases -----------------------------------------

    def _n_member_expression(self, node: Node) -> str:
        obj = self._field(node, "object")
        prop = self._field(node, "property")
        if obj is None or prop is None:
            return " ".join(self.text(node).split())
        name = self.text(prop)
        if name != "h" and _is_attribute_table(obj):
            # `e.gameAttributes.h.DummyNumber4` with `e = Engine.engine` is the
            # same attribute `getGameAttribute("DummyNumber4")` reads. Only the
            # engine carries `gameAttributes`, so the receiver is not consulted.
            return self._game_attribute(name)
        # `.h.` is the Haxe map's backing object; it carries no meaning.
        #
        # **Except where the key is itself called `h`.** `x.h.h` is the
        # accessor and then a key the game really stores under that name, and
        # dropping both left `HourlyKillRate.SurvivabilityPCT` subtracting the
        # whole map instead of one number. No drop check sees that: the
        # attribute the read starts from is still there and only the key went.
        if name == "h" and not _accesses_a_map(obj):
            return self._node(obj)
        engine = self._receiver(obj)
        if engine is not None:
            # `y.replace` is `StringTools.replace`, and the bundle says so. A
            # bare member of the script helper keeps a qualifier even though a
            # *call* on it drops one, because an unqualified `mpx` would read as
            # a variable the formula had set.
            return f"{engine or SCRIPT.rsplit('.', 1)[-1]}.{name}"
        if name == "length":
            # `Object.keys(x).length` asks how many keys `x` has, which is
            # `len(x)`. The intermediate list of keys is JavaScript's way of
            # counting them, not part of the question.
            keys = self._object_keys(obj)
            return f"len({self._node(obj) if keys is None else keys})"
        rendered = self._node(obj)
        if not rendered:
            return name
        return f"{rendered}.{name}"

    def _n_call_expression(self, node: Node) -> str:
        callee = self._field(node, "function")
        arguments = self._field(node, "arguments")
        if callee is None or arguments is None:
            return " ".join(self.text(node).split())

        args = [
            _HOLE if _span(a) in self._block_arguments else self._node(a)
            for a in arguments.named_children
        ]
        name = self._callee_name(callee)

        # Compiler-inserted conversions: keep only the value.
        if name in TRANSPARENT_CALLS and len(args) == 1:
            return args[0]

        # `js.Boot.__cast(x, Pa)` is `x`. The cast is the Haxe compiler proving
        # a type to itself; the second argument is a minified class name that is
        # reshuffled every build, which is why `diff.canonical` has always had to
        # mask it. 414 sites on 1.20b, and none of them says anything about the
        # game -- it is 38 characters of every read of an actor's behaviour.
        if name == "__cast" and len(args) == 2:
            return args[0]

        # `x.behaviors.getBehavior("ActorEvents_713")` is one thing, so it reads
        # as one: `x.ActorEvents_713`. Measured on 1.20b, **18 behaviours and 18
        # `PixelHelperActor` slots pair one to one** -- no behaviour is fetched
        # off two actors and no actor holds two -- so nothing is lost by putting
        # the name where the field it owns can be seen next to it.
        if name == "getBehavior" and len(args) == 1 and callee.type == "member_expression":
            owner = self._field(callee, "object")
            behaviour = args[0].strip('"')
            if owner is not None and behaviour.isidentifier():
                return f"{self._behaviour_owner(owner)}.{behaviour}"

        # Reading a named piece of game state reads better as the name itself.
        if name in STATE_ACCESSORS and args:
            return self._game_attribute(args[0].strip('"'))

        if name.startswith("_customBlock_"):
            plain = name.removeprefix("_customBlock_")
            plain = self.rename.get(plain, plain)
            self.calls.add(plain)
            return f"{plain}({', '.join(args)})"

        if callee.type == "member_expression":
            owner = self._field(callee, "object")
            if owner is not None and self.text(owner) == "Math" and name in MATH_FUNCTIONS:
                return f"{name}({', '.join(args)})"

        keys = self._object_keys(node)
        if keys is not None:
            return f"keys({keys})"

        # Last, so that every handler which already understands the call has
        # had its turn. `Math` and each scene's `ActorEvents_579` are registered
        # classes too, and `floor(x)` and `ResearchStuff(...)` are what those
        # should read as -- naming the receiver first would have undone both.
        if callee.type == "member_expression":
            engine = self._receiver(self._field(callee, "object"))
            if engine is not None:
                return self._engine_call(engine, name, args)

        # Anything still here is named by the game, so it is worth recording as
        # something this rule uses -- unless it is JavaScript's own machinery,
        # which was being listed as game logic in the Uses line of 74 rules.
        if name not in ENGINE_CALLS:
            self.calls.add(name)
        return f"{self._node(callee)}({', '.join(args)})"

    def _game_attribute(self, attribute: str) -> str:
        """One of the engine's game attributes, by the container it is in."""
        self.state.add(attribute)
        shown = self.names.get(attribute, attribute)
        if attribute in DATA_CONTAINERS:
            return shown
        if attribute in CACHE_CONTAINERS:
            return f"{CACHE_PREFIX}{CACHE_NAME}"
        return f"{STATE_PREFIX}{shown}"

    def _negated_membership(self, node: Node) -> str | None:
        """``y not in x`` when ``node`` is a ``Utils.contains(x, y)`` call."""
        inner = _unwrap(node)
        if inner.type != "call_expression":
            return None
        callee = self._field(inner, "function")
        arguments = self._field(inner, "arguments")
        if callee is None or arguments is None or callee.type != "member_expression":
            return None
        if self._receiver(self._field(callee, "object")) != UTILS:
            return None
        if self._callee_name(callee) != "contains":
            return None
        args = [self._node(a) for a in arguments.named_children]
        if len(args) != 2:
            return None
        return f"{args[1]} not in {args[0]}"

    def _behaviour_owner(self, owner: Node) -> str:
        """The actor a behaviour is fetched off, without its `.behaviors`.

        `save.PixelHelperActor[26].behaviors` is the actor's behaviour bag, and
        naming the bag as well as the behaviour says the same thing twice.
        """
        shown = self._node(owner)
        return shown.removesuffix(".behaviors")

    def _engine_call(self, owner: str, name: str, args: list[str]) -> str:
        """A call on a class the bundle names, printed as what it is.

        Two of Stencyl's utilities have a settled reading and are given it, on
        the same proof `.indexOf` is given one: the bundle's own
        ``Utils.contains`` is a loop comparing each element and returning a
        boolean, and ``Utils.mapCount`` counts ``Object.keys(x.h)``. Read in the
        bundle rather than guessed from the name.

        None of these goes into :attr:`calls`. They are the engine's own
        machinery, and listing `randomInt` in a rule's Uses line as though it
        were a piece of Idleon is the mistake `call` and `keys` were excluded
        for.
        """
        if owner == UTILS:
            if name == "contains" and len(args) == 2:
                return f"{args[1]} in {args[0]}"
            if name == "mapCount" and len(args) == 1:
                return f"len({args[0]})"
        joined = ", ".join(args)
        return f"{name}({joined})" if not owner else f"{owner}.{name}({joined})"

    def _callee_name(self, callee: Node) -> str:
        if callee.type == "member_expression":
            prop = self._field(callee, "property")
            return self.text(prop) if prop is not None else ""
        if callee.type == "identifier":
            return self.text(callee)
        return ""


def _or_arms(node: Node) -> list[Node]:
    """Every operand of one `||` chain, left to right.

    The chain nests to the left -- `((a || b) || c)` -- so this walks down the
    left spine. An arm that is itself a bracketed `||` is *not* flattened: the
    game wrote the bracket, and a chain it groups may not be the same question.
    """
    arms: list[Node] = []
    current: Node | None = node
    while (
        current is not None
        and current.type == "binary_expression"
        and current.child_by_field_name("operator") is not None
        and current.child_by_field_name("operator").text == b"||"  # type: ignore[union-attr]
    ):
        right = current.child_by_field_name("right")
        if right is None:
            return []
        arms.append(right)
        current = current.child_by_field_name("left")
    if current is None:
        return []
    arms.append(current)
    return list(reversed(arms))


def _accesses_a_map(obj: Node) -> bool:
    """Whether this object is already a map's backing object -- ``x.h``."""
    if obj.type != "member_expression":
        return False
    prop = obj.child_by_field_name("property")
    return prop is not None and prop.text == b"h"


def _is_attribute_table(node: Node) -> bool:
    """Whether this is the engine's attribute map: `x.gameAttributes` or its `.h`."""
    if node.type != "member_expression":
        return False
    prop = node.child_by_field_name("property")
    if prop is None or prop.text is None:
        return False
    if prop.text == b"h":
        inner = node.child_by_field_name("object")
        return inner is not None and _is_attribute_table(inner)
    return prop.text == b"gameAttributes"


#: Where a function handed to a call stood, when the call's statement prints it
#: as a block beneath the call. Taken out of the argument list afterwards.
_HOLE = "\x00"
