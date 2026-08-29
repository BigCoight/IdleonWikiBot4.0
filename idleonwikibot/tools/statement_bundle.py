"""Turn the bundle's own statements into the shape the runner runs.

The other half of the statement check, and a **second, dumber implementation**
for the same reason :mod:`tools.value_bundle` is one: a converter that shared the
renderer's code would agree with a mistake as readily as with a fact.

Measured before it was written, over the 183 multi-statement rules the page can
read: the bundle uses six statement kinds and no more -- a block, a ``return``,
an expression, a ``for``, an ``if`` and a ``break``. No ``while``, no ``switch``,
no ``var``. So this is small on purpose rather than by omission.

Two idioms of minified JavaScript need saying out loud, because both are control
flow wearing an expression's clothes and treating them as expressions would run
neither side of them:

- ``a && b`` as a statement is ``if a: b``, and ``a || b`` is ``if not a: b``.
  The compiler writes a guarded assignment this way in preference to an ``if``.
- ``a, b, c`` as a statement is three statements. The compiler collapses a block
  into one comma expression whenever it can.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.tools.statements import AUGMENTED, Block, Statement
from idleonwikibot.tools.value_bundle import convert
from idleonwikibot.tools.value_page import Unsupported

#: `e++` and `--e` step by one; which side the operator sits on decides the
#: value of the expression and not the effect, and only the effect survives here.
_STEP = {"++": "+", "--": "-"}


def _named(node: Node) -> list[Node]:
    return [one for one in node.named_children if one.type != "comment"]


def read(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    """A rule's body as statements.

    Raises:
        Unsupported: On any node this was not taught, naming its kind. A rule
            that cannot be converted is reported unchecked.
    """
    if node.type == "statement_block":
        return [one for child in _named(node) for one in _statement(child, source, renames)]
    return list(_statement(node, source, renames))


def _statement(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    kind = node.type
    if kind in ("empty_statement", "comment"):
        return []
    if kind == "statement_block":
        return read(node, source, renames)
    if kind == "return_statement":
        inside = _named(node)
        if not inside:
            return [("return", None)]
        return _returning(inside[0], source, renames)
    if kind == "break_statement":
        if _named(node):
            raise Unsupported("break with a label")
        return [("break",)]
    if kind == "if_statement":
        return _if(node, source, renames)
    if kind == "for_statement":
        return [_for(node, source, renames)]
    if kind == "expression_statement":
        inside = _named(node)
        if not inside:
            return []
        return _effect(inside[0], source, renames)
    if kind in ("variable_declaration", "lexical_declaration"):
        return _declaration(node, source, renames)
    # A `for` header hands over a bare expression rather than a statement, so
    # anything left is run for its effect rather than refused.
    return _effect(node, source, renames)


def _declaration(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    """``var a = 1, b`` -- the declarations with an initialiser, in order.

    A declaration with nothing on the right introduces a name and no value, and
    the runner draws one on first read exactly as it would have anyway.
    """
    found: list[Statement] = []
    for child in _named(node):
        if child.type != "variable_declarator":
            raise Unsupported(f"declaration {child.type}")
        value = child.child_by_field_name("value")
        if value is None:
            continue
        # `var r = s++` declares one name and steps another, so the initialiser
        # goes through the same path a nested effect does.
        before, expression = _valued(value, source, renames)
        found.extend(before)
        found.append(
            (
                "assign",
                convert(_require(child, "name"), source, renames),
                "=",
                expression,
            )
        )
    return found


def _returning(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    """``return a, b, c`` -- two side effects and a returned value.

    The single most important line in this module. The compiler collapses a whole
    function body into one comma expression behind one `return`, and converting
    it as an expression silently drops every assignment before the last comma.
    Measured while it did: 61 of 148 runnable rules "disagreed", every one of
    them because a cache the page filled in had never been written on this side.
    """
    if node.type == "parenthesized_expression":
        inside = _named(node)
        if not inside:
            raise Unsupported("return of empty brackets")
        return _returning(inside[0], source, renames)
    if node.type == "sequence_expression":
        inside = _named(node)
        if not inside:
            raise Unsupported("an empty comma expression")
        return [
            *(
                one
                for child in inside[:-1]
                for one in _effect(child, source, renames)
            ),
            *_returning(inside[-1], source, renames),
        ]
    # `return x = 1` and `return e++` both do a thing and are worth what the
    # thing left behind. Converting them as expressions loses the assignment,
    # which is the same defect the comma case above exists for.
    if node.type in ("assignment_expression", "augmented_assignment_expression"):
        return [
            *_effect(node, source, renames),
            ("return", convert(_require(node, "left"), source, renames)),
        ]
    if node.type == "update_expression":
        target = _require(node, "argument")
        return [
            *_effect(node, source, renames),
            ("return", convert(target, source, renames)),
        ]
    return [("return", convert(node, source, renames))]


def _if(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    """An ``if``, and whatever its condition does before it decides anything.

    The compiler puts work in the test: ``if (-1 != t ? (e = DNSM, _ = ...) :
    _ = 1, _)`` sets two things and then branches on one of them. Those effects
    are hoisted in front of the branch, which is where they run.
    """
    before, condition = _valued(_require(node, "condition"), source, renames)
    body = read(_require(node, "consequence"), source, renames)
    otherwise = node.child_by_field_name("alternative")
    if otherwise is None:
        return [*before, ("if", [(condition, body)], [])]
    inside = _named(otherwise)
    if not inside:
        raise Unsupported("else with nothing in it")
    return [
        *before,
        ("if", [(condition, body)], read(inside[0], source, renames)),
    ]


def _for(node: Node, source: bytes, renames: dict[str, str]) -> Statement:
    """A C-style ``for`` as a setup, a condition, a step and a body.

    Kept general rather than recognised as a counted loop. The compiler moves the
    increment into the body as often as it leaves it in the header, and a
    converter that insisted on the counted shape would refuse half of them.
    """
    setup: Block = []
    initialiser = node.child_by_field_name("initializer")
    if initialiser is not None:
        setup = _statement(initialiser, source, renames)
    condition = node.child_by_field_name("condition")
    if condition is None:
        raise Unsupported("a loop with no condition")
    step: Block = []
    increment = node.child_by_field_name("increment")
    if increment is not None:
        step = _effect(increment, source, renames)
    return (
        "loop",
        setup,
        _test(condition, source, renames),
        step,
        read(_require(node, "body"), source, renames),
    )


def _test(node: Node, source: bytes, renames: dict[str, str]) -> Any:
    """A loop's condition, which tree-sitter wraps in an expression statement."""
    if node.type == "expression_statement":
        inside = _named(node)
        if not inside:
            raise Unsupported("a loop with an empty condition")
        node = inside[0]
    return convert(node, source, renames)


def _effect(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    """One expression run for what it does rather than what it is worth."""
    kind = node.type
    if kind == "parenthesized_expression":
        inside = _named(node)
        return _effect(inside[0], source, renames) if inside else []
    if kind == "sequence_expression":
        # Flat, not a pair: tree-sitter gives `a, b, c` three named children and
        # no `left`/`right` fields at all.
        return [
            one for child in _named(node) for one in _effect(child, source, renames)
        ]
    if kind in ("assignment_expression", "augmented_assignment_expression"):
        operator = "=" if kind == "assignment_expression" else _text(
            _require(node, "operator"), source
        )
        if operator != "=" and operator not in AUGMENTED:
            raise Unsupported(f"assignment {operator}")
        before, value = _valued(_require(node, "right"), source, renames)
        return [
            *before,
            ("assign", convert(_require(node, "left"), source, renames), operator, value),
        ]
    if kind == "update_expression":
        before, _value = _valued(node, source, renames)
        return list(before)
    if kind == "binary_expression":
        return _guarded(node, source, renames)
    if kind == "ternary_expression":
        return [
            (
                "if",
                [
                    (
                        convert(_require(node, "condition"), source, renames),
                        _effect(_require(node, "consequence"), source, renames),
                    )
                ],
                _effect(_require(node, "alternative"), source, renames),
            )
        ]
    return [("do", convert(node, source, renames))]


def _valued(node: Node, source: bytes, renames: dict[str, str]) -> tuple[Block, Any]:
    """What to run before an expression, and what the expression is then worth.

    The compiler nests effects inside values freely: ``t = (DNSM.x = 0)`` sets
    two things, and ``s = t++`` sets two and reads a third. Converting the
    right-hand side as a plain expression drops the inner effect, so both sides
    of the check then disagree about a cache neither of them filled in.
    """
    if node.type == "parenthesized_expression":
        inside = _named(node)
        if not inside:
            raise Unsupported("empty brackets")
        return _valued(inside[0], source, renames)
    if node.type == "sequence_expression":
        parts = _named(node)
        if not parts:
            raise Unsupported("an empty comma expression")
        before, value = _valued(parts[-1], source, renames)
        return (
            [
                *(
                    one
                    for child in parts[:-1]
                    for one in _effect(child, source, renames)
                ),
                *before,
            ],
            value,
        )
    if node.type == "ternary_expression":
        # Both arms may do work, and only the taken one may run. Kept in a name
        # of this converter's own so the branch decides which effects happen.
        arm: Any = ("name", f"__arm{node.start_byte}")
        return (
            [
                (
                    "if",
                    [
                        (
                            convert(_require(node, "condition"), source, renames),
                            _keeping(arm, _require(node, "consequence"), source, renames),
                        )
                    ],
                    _keeping(arm, _require(node, "alternative"), source, renames),
                )
            ],
            arm,
        )
    if node.type in ("assignment_expression", "augmented_assignment_expression"):
        # `s = (x = 0)` is worth the 0, not a fresh read of `x`. Returning the
        # target would make the outer assignment look like an alias of it, and
        # the two names would then move together for the rest of the rule --
        # which is how a loop counter came to share a slot with the total it
        # was accumulating.
        kept: Any = ("name", f"__was{node.start_byte}")
        target = convert(_require(node, "left"), source, renames)
        value = convert(_require(node, "right"), source, renames)
        if node.type == "augmented_assignment_expression":
            operator = _text(_require(node, "operator"), source)
            if operator not in AUGMENTED:
                raise Unsupported(f"assignment {operator}")
            value = ("arith", AUGMENTED[operator], target, value)
        return (
            [("assign", kept, "=", value), ("assign", target, "=", kept)],
            kept,
        )
    if node.type == "update_expression":
        return _update(node, source, renames)
    return [], convert(node, source, renames)


def _keeping(
    kept: Any, node: Node, source: bytes, renames: dict[str, str]
) -> Block:
    """One arm of a ternary: its effects, and its value put in ``kept``."""
    before, value = _valued(node, source, renames)
    return [*before, ("assign", kept, "=", value)]


def _update(node: Node, source: bytes, renames: dict[str, str]) -> tuple[Block, Any]:
    """``e++`` and ``++e``: the step, and what the expression is worth.

    Postfix is worth the value the variable had; prefix the value it has after.
    The two differ by one and the game uses both, so the old value is kept in a
    name of this converter's own -- named after the byte the expression starts
    at, which is unique within one bundle and stable across runs of it.
    """
    operator = ""
    for child in node.children:
        if _text(child, source) in _STEP:
            operator = _text(child, source)
    target = node.child_by_field_name("argument")
    if target is None or not operator:
        raise Unsupported("an update with no target")
    variable = convert(target, source, renames)
    step: Statement = ("assign", variable, f"{_STEP[operator]}=", ("number", 1.0))
    postfix = bool(node.children) and node.children[0].id == target.id
    if not postfix:
        return [step], variable
    kept: Any = ("name", f"__was{node.start_byte}")
    return [("assign", kept, "=", variable), step], kept


def _guarded(node: Node, source: bytes, renames: dict[str, str]) -> Block:
    """``a && b`` and ``a || b`` at statement level, which are branches."""
    operator = _text(_require(node, "operator"), source)
    if operator not in ("&&", "||"):
        return [("do", convert(node, source, renames))]
    condition = convert(_require(node, "left"), source, renames)
    body = _effect(_require(node, "right"), source, renames)
    if operator == "||":
        condition = ("not", condition)
    return [("if", [(condition, body)], [])]


def _require(node: Node, field: str) -> Node:
    found = node.child_by_field_name(field)
    if found is None:
        raise Unsupported(f"{node.type} with no {field}")
    return found


def _text(node: Node, source: bytes) -> str:
    return source[node.start_byte : node.end_byte].decode("utf-8", "replace")
