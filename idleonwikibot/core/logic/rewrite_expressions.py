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
    MATH_FUNCTIONS,
    STATE_ACCESSORS,
    STATE_PREFIX,
    TRANSPARENT_CALLS,
    _is_atomic,
    _span,
    _unwrap,
)
from idleonwikibot.core.logic.rewrite_operators import Operators

#: Stencyl's collection helpers, two of which have a settled reading. Named
#: here rather than in `engine_names` because this is about how a call is
#: *printed*, and that module is about what a letter *is*.
UTILS = "Utils"


class Expressions(Operators):
    """How each kind of expression node is printed."""

    # -- literals ------------------------------------------------------


    # -- structure -----------------------------------------------------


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

        read = self._call_reading(callee, name, args)
        if read is not None:
            return read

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

    def _call_reading(self, callee: Node, name: str, args: list[str]) -> str | None:
        """A call that reads as a value or a name rather than as a call, or None."""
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
        return None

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
