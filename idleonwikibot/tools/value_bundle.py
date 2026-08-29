"""Turn the bundle's own parse tree into the same shape the page parses to.

The other half of the value check. This is deliberately a **second, dumber
implementation** of the handful of engine conventions the rewriter also knows:
if it shared the rewriter's code it would agree with a mistake as readily as
with a fact, and the comparison would prove nothing.

It knows only what it must to give a read the same name the page gives it:
the engine's casts wrap a value and are not part of it, `getGameAttribute("X")`
is the save's `X`, `.h` is the engine's own map and is not a field, and
`_customBlock_F` is the game's bonus function `F`.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.tools.value_page import Unsupported

#: Wrappers that carry no value of their own: the argument is the value.
_WRAPPERS = frozenset(
    {"asNumber", "asInt", "asBool", "string", "parseNum", "toString", "__cast"}
)

#: `Math.floor` and friends, under the names the page writes them with.
_MATHS = {
    "floor": "floor",
    "ceil": "ceil",
    "round": "round",
    "abs": "abs",
    "pow": "pow",
    "max": "max",
    "min": "min",
    "sqrt": "sqrt",
}

#: The attribute the page calls `cache.DNSM` rather than a save read.
_CACHE = frozenset({"DNSM", "DummyNumbersStatManager"})

#: Shipped tables the page writes as their own root.
_OWN_ROOT = frozenset({"CustomLists", "CustomMaps"})

#: How the compiler asks whether a map holds a key. The page writes `is set`.
_HAS_OWN = "Object.prototype.hasOwnProperty."


def _text(node: Node, source: bytes) -> str:
    return source[node.start_byte : node.end_byte].decode("utf-8", "replace")


def _field(node: Node, name: str) -> Node | None:
    return node.child_by_field_name(name)


def convert(node: Node, source: bytes, renames: dict[str, str]) -> Any:
    """One JavaScript expression as the tree :mod:`tools.value_eval` evaluates."""
    kind = node.type
    if kind == "parenthesized_expression":
        if not node.named_children:
            raise Unsupported("empty brackets")
        return convert(node.named_children[0], source, renames)
    if kind == "number":
        return ("number", float(_text(node, source)))
    if kind == "string":
        return ("text", _text(node, source)[1:-1])
    if kind in ("true", "false"):
        return ("number", 1.0 if kind == "true" else 0.0)
    if kind in ("null", "undefined"):
        return ("name", kind)
    if kind == "identifier":
        return ("name", _text(node, source))
    if kind == "unary_expression":
        return _unary(node, source, renames)
    if kind == "binary_expression":
        return _binary(node, source, renames)
    if kind == "ternary_expression":
        return (
            "if",
            convert(_require(node, "condition"), source, renames),
            convert(_require(node, "consequence"), source, renames),
            convert(_require(node, "alternative"), source, renames),
        )
    if kind == "member_expression":
        return _member(node, source, renames)
    if kind == "subscript_expression":
        return (
            "index",
            convert(_require(node, "object"), source, renames),
            convert(_require(node, "index"), source, renames),
        )
    if kind == "call_expression":
        return _call(node, source, renames)
    if kind == "sequence_expression":
        if not node.named_children:
            raise Unsupported("empty sequence")
        return convert(node.named_children[-1], source, renames)
    if kind == "array":
        return ("list", [convert(one, source, renames) for one in node.named_children])
    raise Unsupported(f"node {kind}")


def _require(node: Node, name: str) -> Node:
    found = _field(node, name)
    if found is None:
        raise Unsupported(f"missing {name}")
    return found


def _unary(node: Node, source: bytes, renames: dict[str, str]) -> Any:
    operator = _text(_require(node, "operator"), source)
    inner = convert(_require(node, "argument"), source, renames)
    if operator == "-":
        return ("negate", inner)
    if operator == "!":
        return ("not", inner)
    if operator == "+":
        return inner
    raise Unsupported(f"unary {operator}")


def _binary(node: Node, source: bytes, renames: dict[str, str]) -> Any:
    operator = _text(_require(node, "operator"), source)
    left, right = _require(node, "left"), _require(node, "right")
    # `x | 0` and `0 | x` are the compiler's integer cast, which truncates.
    if operator == "|":
        for a, b in ((left, right), (right, left)):
            if b.type == "number" and _text(b, source) == "0":
                return ("call", ("name", "floor"), [convert(a, source, renames)])
        raise Unsupported("bitwise or")
    # `"" + x` is how the compiler spells a cast to text, and the page writes
    # that back as `str(x)` (`logic.rewrite_idioms`). Left as a concatenation
    # this side computes a string where the page draws a value for a read it
    # calls `str(x)`, and the two never line up.
    if operator == "+":
        for empty, value in ((left, right), (right, left)):
            if _is_empty_string(empty, source):
                return ("call", ("name", "str"), [convert(value, source, renames)])
    converted = (convert(left, source, renames), convert(right, source, renames))
    membership = _membership(operator, *converted)
    if membership is not None:
        return membership
    if operator in ("&&", "||"):
        return ("and" if operator == "&&" else "or", *converted)
    if operator in ("==", "===",):
        return ("compare", "==", *converted)
    if operator in ("!=", "!=="):
        return ("compare", "!=", *converted)
    if operator in ("<", "<=", ">", ">="):
        return ("compare", operator, *converted)
    if operator in ("+", "-", "*", "/", "%"):
        return ("arith", operator, *converted)
    raise Unsupported(f"operator {operator}")


def _is_empty_string(node: Node, source: bytes) -> bool:
    """Whether a node is the empty string literal the compiler coerces with."""
    return node.type == "string" and _text(node, source) in ('""', "''")


#: A comparison read the other way round, so an `.indexOf` sentinel test is
#: recognised whichever side the compiler put the literal on.
_FLIPPED = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!="}


def _membership(operator: str, left: Any, right: Any) -> Any:
    """An `.indexOf` against a sentinel as the question it asks, or ``None``.

    The compiler has no `in`, so it spells one as an index compared with `-1`
    or `0`, and the page reads it back (`logic.rewrite_idioms`). Both spellings
    have to be recognised here or the page's `y in x` and this side's
    `x.indexOf(y) != -1` draw two different values for one read.

    Deliberately no wider than the page's own recogniser: an `.indexOf` compared
    with anything else is asking *where*, not *whether*, and is left as it was.
    """
    for call, literal, sense in (
        (left, right, operator),
        (right, left, _FLIPPED.get(operator, operator)),
    ):
        found = _index_of(call)
        if found is None:
            continue
        obj, argument = found
        if literal == ("negate", ("number", 1.0)):
            if sense == "!=":
                return ("in", argument, obj)
            return ("not", ("in", argument, obj)) if sense == "==" else None
        if literal != ("number", 0.0):
            return None
        if sense == ">=":
            return ("in", argument, obj)
        if sense == "<":
            return ("not", ("in", argument, obj))
        if sense in ("==", "!=") and _is_text(obj):
            starts = ("call", ("member", obj, "startswith"), [argument])
            return starts if sense == "==" else ("not", starts)
        return None
    return None


def _index_of(node: Any) -> tuple[Any, Any] | None:
    """The receiver and argument of a converted `X.indexOf(Y)`, else ``None``."""
    if node[0] != "call" or node[1][0] != "member" or node[1][2] != "indexOf":
        return None
    return (node[1][1], node[2][0]) if len(node[2]) == 1 else None


def _is_text(node: Any) -> bool:
    """Whether a converted node is provably a string, as the page asks it.

    A literal and the compiler's `"" + x` cast prove it; nothing else here does,
    and `t.indexOf("Crystal") == 0` on an array is a different question from the
    same on a string.
    """
    return node[0] == "text" or (
        node[0] == "call" and node[1] == ("name", "str") and len(node[2]) == 1
    )


def _member(node: Node, source: bytes, renames: dict[str, str]) -> Any:
    obj, prop = _require(node, "object"), _require(node, "property")
    name = _text(prop, source)
    # `.h` is the engine's own map, not a field of the game's data.
    if name == "h":
        return convert(obj, source, renames)
    # `X.length` is how JavaScript asks how long a list is, and `len(X)` is how
    # the page asks it. Neither side can compute it -- the list is opaque -- so
    # this only has to give the question one name.
    if name == "length":
        return ("call", ("name", "len"), [convert(obj, source, renames)])
    return ("member", convert(obj, source, renames), name)


def _call(node: Node, source: bytes, renames: dict[str, str]) -> Any:
    callee = _require(node, "function")
    arguments = _field(node, "arguments")
    given = [] if arguments is None else list(arguments.named_children)
    name = _text(callee, source).rsplit(".", 1)[-1]

    if name in _WRAPPERS:
        if not given:
            raise Unsupported(f"{name} with no argument")
        return convert(given[0], source, renames)
    if name == "getGameAttribute":
        if len(given) != 1 or given[0].type != "string":
            raise Unsupported("getGameAttribute of a computed name")
        attribute = _text(given[0], source)[1:-1]
        # The shipped tables are their own root on the page, not fields of the
        # save: `CustomLists.GodsInfo`, never `save.CustomLists.GodsInfo`.
        if attribute in _OWN_ROOT:
            return ("name", attribute)
        root = "cache" if attribute in _CACHE else "save"
        held = "DNSM" if attribute in _CACHE else attribute
        return ("member", ("name", root), held)
    if name == "call" and _text(callee, source).startswith(_HAS_OWN):
        # `Object.prototype.hasOwnProperty.call(x, "Y")` asks whether the
        # developer's cache has worked `Y` out yet, and the page renders that as
        # `x.Y is set` (decision 65). Two spellings of one question; without
        # this the bundle side reads it as a call to something named `call` and
        # draws a number for it.
        if len(given) != 2 or given[1].type != "string":
            raise Unsupported("hasOwnProperty of a computed name")
        return (
            "probe",
            ("member", convert(given[0], source, renames), _text(given[1], source)[1:-1]),
        )
    if name == "getBehavior":
        # `X.behaviors.getBehavior("ActorEvents_670")` is the page's
        # `X.ActorEvents_670`. A convention, declared, and not the arithmetic
        # this module exists to check -- but the two sides have to spell the
        # read the same way or they draw different numbers for it.
        if len(given) != 1 or given[0].type != "string":
            raise Unsupported("getBehavior of a computed name")
        holder = _field(callee, "object")
        if holder is None:
            raise Unsupported("getBehavior with no receiver")
        if holder.type == "member_expression":
            inner = _field(holder, "property")
            if inner is not None and _text(inner, source) == "behaviors":
                holder = _require(holder, "object")
        return (
            "member",
            convert(holder, source, renames),
            _text(given[0], source)[1:-1],
        )
    if name.startswith("_customBlock_"):
        bare = name.removeprefix("_customBlock_")
        return (
            "call",
            ("name", renames.get(bare, bare)),
            [convert(one, source, renames) for one in given],
        )
    if name in _MATHS and _text(callee, source).startswith("Math."):
        return (
            "call",
            ("name", _MATHS[name]),
            [convert(one, source, renames) for one in given],
        )
    arguments_converted = [convert(one, source, renames) for one in given]
    # A method called on something the formula computed keeps its receiver:
    # `save.PixelHelperActor[25].shout(x)` is a read of that actor, and named
    # `shout(x)` it collides with every other `shout` in the corpus and with
    # nothing the page writes. A receiver that is a bare name is left off, which
    # is what the page does with the engine's own `c.randomInt(1, 6)`.
    if callee.type == "member_expression":
        holder = _field(callee, "object")
        if holder is not None and holder.type != "identifier":
            return (
                "call",
                ("member", convert(holder, source, renames), name),
                arguments_converted,
            )
    return ("call", ("name", renames.get(name, name)), arguments_converted)
