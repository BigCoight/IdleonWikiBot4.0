"""Build a canonical tree from tree-sitter's syntax tree, one node type at a time.

Each handler turns one JavaScript node type into a :class:`~core.logic.canonical.Canon`
through :func:`~core.logic.canonical.make`, which resolves the aliases it spells
and orders its operands. A node type with no handler becomes ``other``,
labelled with its type and holding its named children, so nothing in the code
is dropped silently: a pattern can still match around it, and the capture view
still draws it.
"""

from __future__ import annotations

from collections.abc import Callable

from tree_sitter import Node

from idleonwikibot.core.logic.canonical import (
    Canon,
    make,
    number,
    parsed_number,
    string,
    unquoted,
)

#: Statement types that are a list of statements.
BLOCKS = frozenset({"program", "statement_block", "class_body", "switch_body"})

#: Literal keywords and what they are labelled.
KEYWORDS = {"true": "true", "false": "false", "null": "null", "undefined": "undefined"}

#: Function-like node types.
FUNCTIONS = frozenset({
    "function_expression", "function_declaration", "arrow_function",
    "method_definition", "function", "generator_function_declaration",
})  # fmt: skip


def build(node: Node) -> Canon:
    """The canonical tree of ``node``, before temporaries are removed."""
    handler = _HANDLERS.get(node.type)
    if handler is not None:
        return handler(node)
    if node.type in BLOCKS:
        return _block(node)
    if node.type in FUNCTIONS:
        return _function(node)
    if node.type in KEYWORDS:
        return make("lit", KEYWORDS[node.type], (), node.start_byte, node.end_byte)
    return make("other", node.type, _all(node.named_children), node.start_byte, node.end_byte)


def _all(nodes: list[Node]) -> list[Canon]:
    return [build(one) for one in nodes if one.type != "comment"]


def _field(node: Node, name: str) -> Node | None:
    return node.child_by_field_name(name)


def _built(node: Node | None, at: Node) -> Canon:
    """``node`` built, or an ``empty`` placeholder at ``at`` where it is absent."""
    if node is None:
        return make("empty", "", (), at.end_byte, at.end_byte)
    return build(node)


def _body(node: Node | None, at: Node) -> Canon:
    """A statement's body, always a block: ``for(..)x`` and ``for(..){x}`` are
    one loop."""
    built = _built(node, at)
    if built.kind in {"block", "empty"}:
        return built
    return make("block", "", (built,), built.start, built.end)


def _text(node: Node) -> str:
    raw = node.text
    return raw.decode("utf-8", "replace") if raw is not None else ""


def _operator(node: Node) -> str:
    found = _field(node, "operator")
    return _text(found) if found is not None else ""


def _block(node: Node) -> Canon:
    statements: list[Canon] = []
    for child in _all(node.named_children):
        # A sequence in statement position is several statements.
        statements.extend(child.children if child.kind == "seq" else (child,))
    return make("block", "", statements, node.start_byte, node.end_byte)


def _function(node: Node) -> Canon:
    parameters = _field(node, "parameters") or _field(node, "parameter")
    named = _all(parameters.named_children) if parameters is not None else []
    if parameters is not None and parameters.type == "identifier":
        named = [build(parameters)]
    params = make("seq", "params", named, node.start_byte, node.start_byte)
    body = _built(_field(node, "body"), node)
    return make("function", "function", (params, body), node.start_byte, node.end_byte)


def _expression_statement(node: Node) -> Canon:
    inner = [one for one in node.named_children if one.type != "comment"]
    if len(inner) == 1:
        return build(inner[0])
    return make("seq", "", _all(inner), node.start_byte, node.end_byte)


def _parenthesized(node: Node) -> Canon:
    inner = [one for one in node.named_children if one.type != "comment"]
    if len(inner) == 1:
        return build(inner[0])
    return make("seq", "", _all(inner), node.start_byte, node.end_byte)


def _sequence(node: Node) -> Canon:
    items: list[Canon] = []
    for child in _all(node.named_children):
        items.extend(child.children if child.kind == "seq" and not child.label else (child,))
    return make("seq", "", items, node.start_byte, node.end_byte)


def _binary(node: Node) -> Canon:
    left, right = _field(node, "left"), _field(node, "right")
    parts = [_built(left, node), _built(right, node)]
    return make("binary", _operator(node), parts, node.start_byte, node.end_byte)


def _unary(node: Node) -> Canon:
    argument = _built(_field(node, "argument"), node)
    return make("unary", _operator(node), (argument,), node.start_byte, node.end_byte)


def _update(node: Node) -> Canon:
    argument = _built(_field(node, "argument"), node)
    return make("update", _operator(node), (argument,), node.start_byte, node.end_byte)


def _assignment(node: Node) -> Canon:
    target = _built(_field(node, "left"), node)
    value = _built(_field(node, "right"), node)
    operator = _operator(node) or "="
    return make("assign", operator, (target, value), node.start_byte, node.end_byte)


def _declaration(node: Node) -> Canon:
    items: list[Canon] = []
    for declarator in node.named_children:
        if declarator.type != "variable_declarator":
            continue
        name, value = _field(declarator, "name"), _field(declarator, "value")
        if name is None or value is None:
            continue
        items.append(
            make("assign", "=", (build(name), build(value)), declarator.start_byte, declarator.end_byte)
        )
    return make("seq", "", items, node.start_byte, node.end_byte)


def _ternary(node: Node) -> Canon:
    parts = [_built(_field(node, name), node) for name in ("condition", "consequence", "alternative")]
    return make("ternary", "?:", parts, node.start_byte, node.end_byte)


def _call(node: Node) -> Canon:
    callee = _field(node, "function")
    arguments_node = _field(node, "arguments")
    arguments = _all(arguments_node.named_children) if arguments_node is not None else []
    if callee is not None and callee.type == "member_expression":
        receiver, prop = _field(callee, "object"), _field(callee, "property")
        if receiver is not None and prop is not None:
            parts = [build(receiver), *arguments]
            return make("method", _text(prop), parts, node.start_byte, node.end_byte)
    if callee is not None and callee.type == "identifier":
        return make("call", _text(callee), arguments, node.start_byte, node.end_byte)
    parts = [_built(callee, node), *arguments]
    return make("other", "call", parts, node.start_byte, node.end_byte)


def _member(node: Node) -> Canon:
    owner, prop = _field(node, "object"), _field(node, "property")
    label = _text(prop) if prop is not None else ""
    return make("member", label, (_built(owner, node),), node.start_byte, node.end_byte)


def _subscript(node: Node) -> Canon:
    parts = [_built(_field(node, "object"), node), _built(_field(node, "index"), node)]
    return make("index", "[]", parts, node.start_byte, node.end_byte)


def _number(node: Node) -> Canon:
    return number(parsed_number(_text(node)), node.start_byte, node.end_byte)


def _string(node: Node) -> Canon:
    return string(unquoted(_text(node)), node.start_byte, node.end_byte)


def _identifier(node: Node) -> Canon:
    return make("name", _text(node), (), node.start_byte, node.end_byte)


def _if(node: Node) -> Canon:
    otherwise = _field(node, "alternative")
    if otherwise is not None and otherwise.type == "else_clause":
        inner = [one for one in otherwise.named_children if one.type != "comment"]
        otherwise = inner[0] if inner else None
    parts = [
        _built(_field(node, "condition"), node),
        _body(_field(node, "consequence"), node),
        _body(otherwise, node),
    ]
    return make("if", "if", parts, node.start_byte, node.end_byte)


def _for(node: Node) -> Canon:
    initializer = _field(node, "initializer")
    named = [one for one in node.named_children if one.type != "comment"]
    body = _field(node, "body")
    # The condition and the increment are the named children between the
    # initializer and the body; an empty one is an `empty_statement` or absent.
    middle = [one for one in named if one not in (initializer, body)]
    condition = middle[0] if middle and middle[0].type != "empty_statement" else None
    increment = middle[1] if len(middle) > 1 else None
    parts = [_built(initializer, node), _built(condition, node), _built(increment, node), _body(body, node)]
    return make("for", "for", parts, node.start_byte, node.end_byte)


def _for_in(node: Node) -> Canon:
    parts = [_built(_field(node, "left"), node), _built(_field(node, "right"), node), _body(_field(node, "body"), node)]
    return make("forin", _operator(node) or "in", parts, node.start_byte, node.end_byte)


def _while(node: Node) -> Canon:
    parts = [_built(_field(node, "condition"), node), _body(_field(node, "body"), node)]
    return make("while", node.type, parts, node.start_byte, node.end_byte)


def _return(node: Node) -> Canon:
    inner = [one for one in node.named_children if one.type != "comment"]
    return make("return", "return", _all(inner[:1]), node.start_byte, node.end_byte)


def _jump(node: Node) -> Canon:
    return make("jump", node.type.removesuffix("_statement"), (), node.start_byte, node.end_byte)


def _array(node: Node) -> Canon:
    return make("array", "[]", _all(node.named_children), node.start_byte, node.end_byte)


def _object(node: Node) -> Canon:
    return make("object", "{}", _all(node.named_children), node.start_byte, node.end_byte)


def _pair(node: Node) -> Canon:
    key, value = _field(node, "key"), _field(node, "value")
    key_canon = _built(key, node)
    if key is not None and key.type == "property_identifier":
        key_canon = string(_text(key), key.start_byte, key.end_byte)
    return make("pair", ":", (key_canon, _built(value, node)), node.start_byte, node.end_byte)


def _new(node: Node) -> Canon:
    constructor = _field(node, "constructor")
    arguments_node = _field(node, "arguments")
    arguments = _all(arguments_node.named_children) if arguments_node is not None else []
    label = _text(constructor) if constructor is not None else ""
    return make("new", label, arguments, node.start_byte, node.end_byte)


def _empty(node: Node) -> Canon:
    return make("empty", "", (), node.start_byte, node.end_byte)


_HANDLERS: dict[str, Callable[[Node], Canon]] = {
    "expression_statement": _expression_statement,
    "parenthesized_expression": _parenthesized,
    "sequence_expression": _sequence,
    "binary_expression": _binary,
    "unary_expression": _unary,
    "update_expression": _update,
    "assignment_expression": _assignment,
    "augmented_assignment_expression": _assignment,
    "variable_declaration": _declaration,
    "lexical_declaration": _declaration,
    "ternary_expression": _ternary,
    "call_expression": _call,
    "member_expression": _member,
    "subscript_expression": _subscript,
    "number": _number,
    "string": _string,
    "identifier": _identifier,
    "property_identifier": _identifier,
    "shorthand_property_identifier": _identifier,
    "this": _identifier,
    "if_statement": _if,
    "for_statement": _for,
    "for_in_statement": _for_in,
    "while_statement": _while,
    "do_statement": _while,
    "return_statement": _return,
    "break_statement": _jump,
    "continue_statement": _jump,
    "array": _array,
    "object": _object,
    "pair": _pair,
    "new_expression": _new,
    "empty_statement": _empty,
}
