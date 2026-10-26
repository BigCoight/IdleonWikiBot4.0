"""Turn the bundle's own parse tree into the same shape the page parses to.

The other half of the value check. This is deliberately a **second, dumber
implementation** of the handful of engine conventions the rewriter also knows:
if it shared the rewriter's code it would agree with a mistake as readily as
with a fact, and the comparison would prove nothing.

It knows only what it must to give a read the same name the page gives it:
the engine's casts wrap a value and are not part of it, `getGameAttribute("X")`
is the save's `X`, `.h` is the engine's own map and is not a field, and
`_customBlock_F` is the game's bonus function `F`.

The one table it has to build is what the minified letters are:
:func:`engine_classes` reads the bundle's own `X.__name__ = "..."` lines, which
is the same fact `logic.engine_names` reads and is deliberately read again here
rather than imported. Its docstring says what the second reading is for and
where it is dumber than the first on purpose.
"""

from __future__ import annotations

import dataclasses
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.tools.checks.value_page import Unsupported

#: Stencyl's script helper. Its members are the game's own scripting verbs --
#: `randomInt`, `getCurrentSceneName`, `switchScene` -- and the receiver is a
#: module rather than a value the formula computed, so the page prints
#: `c.randomInt(1, 6)` as `randomInt(1, 6)` and this side has to as well.
SCRIPT = "com.stencyl.behavior.Script"

#: Stencyl's utilities. Two of them are a question the page has a word for:
#: `Utils.contains(x, y)` is `y in x` and `Utils.mapCount(x)` is `len(x)`.
UTILS = "com.stencyl.utils.Utils"


@dataclasses.dataclass(frozen=True)
class Names:
    """What this side calls the things the bundle spells in minified letters.

    Both tables are read off the bundle rather than guessed, and both have to
    match what the page decided independently or the same read gets two names
    and draws two numbers.
    """

    #: A `_customBlock_` function's bare name to the rule name it is known by.
    rules: dict[str, str] = dataclasses.field(default_factory=dict)
    #: A minified class letter to the qualified class the bundle registers it
    #: as. Empty means every receiver that is a bare name is left as it stands.
    classes: dict[str, str] = dataclasses.field(default_factory=dict)


def engine_classes(root: Node, source: bytes) -> dict[str, str]:
    """Every ``X.__name__ = "a.b.C"`` the bundle writes, as a letter to a class.

    The Haxe compiler emits a registration line for each class it emits, so the
    bundle states what each minified letter is; nothing here is inferred. The
    page reads the same lines through :mod:`logic.engine_names` -- and this
    reads them again rather than importing that, because a shared answer about
    what a receiver is called would be a shared mistake, and the two sides are
    written apart precisely so a mistake cannot be shared.

    **Deliberately the dumber of the two.** It takes a registration wherever it
    sits and never asks whether a nearer scope binds the same letter, which the
    page's does per site. Eleven of `u`'s 47 sites are an ordinary temporary,
    and at those this side says `FirebaseStorage` where the page says `u` -- so
    the rule is reported as spelled differently on each side, which is loud,
    rather than being quietly agreed about.

    A letter registered under two names is dropped rather than resolved: "this
    letter means two things here" is a finding, not something to pick a winner
    for.
    """
    seen: dict[str, set[str]] = {}
    stack = [root]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type != "assignment_expression":
            continue
        left, right = _field(node, "left"), _field(node, "right")
        if left is None or right is None:
            continue
        if left.type != "member_expression" or right.type != "string":
            continue
        prop, owner = _field(left, "property"), _field(left, "object")
        if prop is None or owner is None or owner.type != "identifier":
            continue
        if nodes.text(prop, source) != "__name__":
            continue
        seen.setdefault(nodes.text(owner, source), set()).add(
            nodes.text(right, source).strip("\"'")
        )
    return {letter: next(iter(found)) for letter, found in seen.items() if len(found) == 1}


#: Wrappers that carry no value of their own: the argument is the value.
_WRAPPERS = frozenset(
    {"asNumber", "asInt", "asBool", "string", "parseNum", "toString", "__cast"}
)

#: `Math.floor` and friends, under the names the page writes them with.
#: `log` and `random` are here even though neither side can compute them: the
#: page still drops the `Math.` qualifier, so a read of one has to lose it here
#: too or the two sides name it differently.
_MATHS = {
    "floor": "floor",
    "ceil": "ceil",
    "round": "round",
    "abs": "abs",
    "pow": "pow",
    "max": "max",
    "min": "min",
    "sqrt": "sqrt",
    "log": "log",
    "random": "random",
}

#: The attribute the page calls `cache.DNSM` rather than a save read.
_CACHE = frozenset({"DNSM", "DummyNumbersStatManager"})

#: Shipped tables the page writes as their own root.
_OWN_ROOT = frozenset({"CustomLists", "CustomMaps"})

#: How the compiler asks whether a map holds a key. The page writes `is set`.
_HAS_OWN = "Object.prototype.hasOwnProperty."


def _field(node: Node, name: str) -> Node | None:
    return node.child_by_field_name(name)


def convert(node: Node, source: bytes, names: Names) -> Any:
    """One JavaScript expression as the tree :mod:`core.tools.checks.value_eval` evaluates."""
    kind = node.type
    if kind == "parenthesized_expression":
        if not node.named_children:
            raise Unsupported("empty brackets")
        return convert(node.named_children[0], source, names)
    if kind == "number":
        return ("number", float(nodes.text(node, source)))
    if kind == "string":
        return ("text", nodes.text(node, source)[1:-1])
    if kind in ("true", "false"):
        return ("number", 1.0 if kind == "true" else 0.0)
    if kind in ("null", "undefined"):
        return ("name", kind)
    if kind == "identifier":
        return ("name", nodes.text(node, source))
    if kind == "unary_expression":
        return _unary(node, source, names)
    if kind == "binary_expression":
        return _binary(node, source, names)
    if kind == "ternary_expression":
        return (
            "if",
            convert(_require(node, "condition"), source, names),
            convert(_require(node, "consequence"), source, names),
            convert(_require(node, "alternative"), source, names),
        )
    if kind == "member_expression":
        return _member(node, source, names)
    if kind == "subscript_expression":
        return (
            "index",
            convert(_require(node, "object"), source, names),
            convert(_require(node, "index"), source, names),
        )
    if kind == "call_expression":
        return _call(node, source, names)
    if kind == "sequence_expression":
        if not node.named_children:
            raise Unsupported("empty sequence")
        return convert(node.named_children[-1], source, names)
    if kind == "array":
        return ("list", [convert(one, source, names) for one in node.named_children])
    raise Unsupported(f"node {kind}")


def _require(node: Node, name: str) -> Node:
    found = _field(node, name)
    if found is None:
        raise Unsupported(f"missing {name}")
    return found


def _unary(node: Node, source: bytes, names: Names) -> Any:
    operator = nodes.text(_require(node, "operator"), source)
    inner = convert(_require(node, "argument"), source, names)
    if operator == "-":
        return ("negate", inner)
    if operator == "!":
        return ("not", inner)
    if operator == "+":
        return inner
    raise Unsupported(f"unary {operator}")


def _binary(node: Node, source: bytes, names: Names) -> Any:
    operator = nodes.text(_require(node, "operator"), source)
    left, right = _require(node, "left"), _require(node, "right")
    # `x | 0` and `0 | x` are the compiler's integer cast, which truncates.
    if operator == "|":
        for a, b in ((left, right), (right, left)):
            if b.type == "number" and nodes.text(b, source) == "0":
                return ("call", ("name", "floor"), [convert(a, source, names)])
        raise Unsupported("bitwise or")
    # `"" + x` is how the compiler spells a cast to text, and the page writes
    # that back as `str(x)` (`logic.rewrite_idioms`). Left as a concatenation
    # this side computes a string where the page draws a value for a read it
    # calls `str(x)`, and the two never line up.
    if operator == "+":
        for empty, value in ((left, right), (right, left)):
            if _is_empty_string(empty, source):
                return ("call", ("name", "str"), [convert(value, source, names)])
    converted = (convert(left, source, names), convert(right, source, names))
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
    return node.type == "string" and nodes.text(node, source) in ('""', "''")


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


def _guard(container: Any, key: Any) -> Any:
    """``hasOwnProperty(container, key)`` as the question the page prints.

    The compiler has one way of asking whether a map holds a key and the page
    has two, because the question means two different things. Of the developer's
    own cache it asks whether a value has been *worked out yet*, printed
    `X is set`; of anything else it asks whether the key is *there*, which
    is a membership test and is printed as one. `logic.guards` splits it exactly
    here, on whether the container is the cache, and this has to split it the
    same way or the two sides name the same guard differently.

    A literal key becomes an attribute of the cache -- `cache.DNSM.AtomBonCalc1`
    -- because that is how the lines under the guard refer to it, so the guard
    and the body name one slot. A computed key keeps the subscript it needs,
    which is what lets this run the 7 rules that ask about one.
    """
    if _rooted_at(container, ("save", "CustomLists", "CustomMaps")):
        return ("in", key, container)
    if key[0] == "text" and str(key[1]).isidentifier():
        return ("probe", ("member", container, key[1]))
    return ("probe", ("index", container, key))


def _rooted_at(node: Any, roots: tuple[str, ...]) -> bool:
    """Whether a converted read provably hangs off one of the page's roots.

    False for a bare local, which is the shape the compiler most often parks a
    container in and which only the statement runner's alias table can resolve.
    A guard on one of those keeps the cache's spelling, because that is the
    reading the alias resolves to; asking the question here would answer it
    from a name that has not been followed yet.
    """
    while node[0] in ("member", "index"):
        node = node[1]
    return bool(node[0] == "name" and node[1] in roots)


def _member(node: Node, source: bytes, names: Names) -> Any:
    obj, prop = _require(node, "object"), _require(node, "property")
    name = nodes.text(prop, source)
    # `.h` is the engine's own map, not a field of the game's data.
    if name == "h":
        return convert(obj, source, names)
    # `X.length` is how JavaScript asks how long a list is, and `len(X)` is how
    # the page asks it. Neither side can compute it -- the list is opaque -- so
    # this only has to give the question one name.
    if name == "length":
        # `Object.keys(x).length` asks how many keys `x` has, which is `len(x)`.
        # The list of keys in between is JavaScript's way of counting them, not
        # part of the question, and the page does not print it either.
        keys = _object_keys(obj, source, names)
        inside = convert(obj, source, names) if keys is None else keys
        return ("call", ("name", "len"), [inside])
    engine = _engine_receiver(obj, source, names)
    if engine is not None:
        # A bare member of an engine class keeps a qualifier even where a
        # *call* on the script helper drops one: unqualified, `mpx` reads as a
        # variable the formula set. The page settled this; this matches it.
        return ("member", ("name", engine or SCRIPT.rsplit(".", 1)[-1]), name)
    return ("member", convert(obj, source, names), name)


def _engine_receiver(node: Node, source: bytes, names: Names) -> str | None:
    """How to name an engine receiver: its class, or `""` for the script helper.

    ``None`` when this is not a class the bundle registers -- an ordinary
    temporary, or a value the formula computed, both of which keep whatever
    they are.
    """
    if node.type != "identifier":
        return None
    found = names.classes.get(nodes.text(node, source))
    if found is None:
        return None
    return "" if found == SCRIPT else found.rsplit(".", 1)[-1]


def _object_keys(node: Node, source: bytes, names: Names) -> Any:
    """The converted argument of an ``Object.keys(x)`` call, else ``None``."""
    if node.type != "call_expression":
        return None
    callee, arguments = _field(node, "function"), _field(node, "arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        return None
    owner, prop = _field(callee, "object"), _field(callee, "property")
    given = list(arguments.named_children)
    if owner is None or prop is None or len(given) != 1:
        return None
    if nodes.text(owner, source) != "Object" or nodes.text(prop, source) != "keys":
        return None
    return convert(given[0], source, names)


def _wrapped(name: str, given: list[Node], source: bytes, names: Names) -> Any:
    """The value inside one of the engine's casts. The cast is not part of it."""
    if not given:
        raise Unsupported(f"{name} with no argument")
    return convert(given[0], source, names)


def _game_attribute(given: list[Node], source: bytes) -> Any:
    """``getGameAttribute("X")``, under the root the page reads it from."""
    if len(given) != 1 or given[0].type != "string":
        raise Unsupported("getGameAttribute of a computed name")
    attribute = nodes.text(given[0], source)[1:-1]
    # The shipped tables are their own root on the page, not fields of the
    # save: `CustomLists.GodsInfo`, never `save.CustomLists.GodsInfo`.
    if attribute in _OWN_ROOT:
        return ("name", attribute)
    # The page prints whichever of the two names the site was written
    # with -- `cache.DNSM` at most sites, `cache.DummyNumbersStatManager`
    # at 132 of them -- so this side does too. It costs one slot being
    # counted as two where a rule writes it under one name and reads it
    # under the other; both sides pay that identically, so what the
    # comparison asks is unaffected.
    root = "cache" if attribute in _CACHE else "save"
    return ("member", ("name", root), attribute)


def _has_own(given: list[Node], source: bytes, names: Names) -> Any:
    """``Object.prototype.hasOwnProperty.call(x, k)``, as the page's guard."""
    if len(given) != 2:
        raise Unsupported("hasOwnProperty with the wrong arguments")
    return _guard(convert(given[0], source, names), convert(given[1], source, names))


def _behavior(callee: Node, given: list[Node], source: bytes, names: Names) -> Any:
    """``X.behaviors.getBehavior("A")``, which the page writes as ``X.A``.

    A convention, declared, and not the arithmetic this module exists to check
    -- but the two sides have to spell the read the same way or they draw
    different numbers for it.
    """
    if len(given) != 1 or given[0].type != "string":
        raise Unsupported("getBehavior of a computed name")
    holder = _field(callee, "object")
    if holder is None:
        raise Unsupported("getBehavior with no receiver")
    if holder.type == "member_expression":
        inner = _field(holder, "property")
        if inner is not None and nodes.text(inner, source) == "behaviors":
            holder = _require(holder, "object")
    return ("member", convert(holder, source, names), nodes.text(given[0], source)[1:-1])


def _custom_block(name: str, given: list[Node], source: bytes, names: Names) -> Any:
    """``_customBlock_F(...)``, under the rule name ``F`` is known by."""
    bare = name.removeprefix("_customBlock_")
    return (
        "call",
        ("name", names.rules.get(bare, bare)),
        [convert(one, source, names) for one in given],
    )


def _method(callee: Node, name: str, given: list[Any], source: bytes, names: Names) -> Any:
    """A call on a receiver, or ``None`` where the receiver is not one this knows.

    Returns:
        ``None`` when the receiver is a bare name the class table does not
        recognise, which is the caller's signal to treat the whole thing as a
        plain call rather than a method on something.
    """
    holder = _require(callee, "object")
    engine = _engine_receiver(holder, source, names)
    # Read in the bundle rather than guessed from the name: `contains` is a
    # loop comparing each element and returning a boolean, and `mapCount`
    # counts an object's keys. The page has a word for each question and
    # writes it, so this side has to as well.
    if engine == UTILS.rsplit(".", 1)[-1]:
        if name == "contains" and len(given) == 2:
            return ("in", given[1], given[0])
        if name == "mapCount" and len(given) == 1:
            return ("call", ("name", "len"), given)
    if engine:
        return ("call", ("member", ("name", engine), name), given)
    # A method called on something the formula computed keeps its receiver:
    # `save.PixelHelperActor[25].shout(x)` is a read of that actor, and
    # named `shout(x)` it collides with every other `shout` in the corpus
    # and with nothing the page writes. The one receiver that comes off is
    # the script helper's, whose members are the game's own scripting verbs
    # and whose name is a module -- `c.randomInt(1, 6)` is `randomInt(1, 6)`
    # on the page too.
    if engine is None:
        return ("call", ("member", convert(holder, source, names), name), given)
    return None


def _call(node: Node, source: bytes, names: Names) -> Any:
    """One call, in the notation the page writes it in.

    Every form the engine has a convention for is recognised by the callee's
    last segment; anything none of them claims is a plain call under whatever
    name the rule table gives it.
    """
    callee = _require(node, "function")
    arguments = _field(node, "arguments")
    given = [] if arguments is None else list(arguments.named_children)
    name = nodes.text(callee, source).rsplit(".", 1)[-1]
    qualified = nodes.text(callee, source)

    if name in _WRAPPERS:
        return _wrapped(name, given, source, names)
    if name == "getGameAttribute":
        return _game_attribute(given, source)
    if name == "call" and qualified.startswith(_HAS_OWN):
        return _has_own(given, source, names)
    if name == "getBehavior":
        return _behavior(callee, given, source, names)
    if name.startswith("_customBlock_"):
        return _custom_block(name, given, source, names)
    if name in _MATHS and qualified.startswith("Math."):
        return (
            "call",
            ("name", _MATHS[name]),
            [convert(one, source, names) for one in given],
        )
    keys = _object_keys(node, source, names)
    if keys is not None:
        # `Object.keys(x)` is the page's `keys(x)`.
        return ("call", ("name", "keys"), [keys])

    converted = [convert(one, source, names) for one in given]
    if callee.type == "member_expression":
        method = _method(callee, name, converted, source, names)
        if method is not None:
            return method
    return ("call", ("name", names.rules.get(name, name)), converted)
