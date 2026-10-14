"""What an actor's scratch list holds at an index, from the pushes that build it.

Many behaviours build ``_GenINFO`` when they start by pushing onto it in
order, ``this._GenINFO.push(x)``, and read it back by index elsewhere in the
same behaviour. **``_GenINFO[n]`` names nothing on its own** -- every actor has
one -- so a fact reads it here only inside one behaviour's prototype, and only
where the prototype's own code reads the index.

The ``n``-th element is the ``n``-th push in the order the initialising code
runs:

- the two arms of one ``if``/``else`` push once between them;
- a push inside a loop's body refuses, because the positions after it are not
  fixed;
- a push of a temporary list (``this._DL1=[], this._DL1.push("a"), ...,
  this._GenINFO.push(this._DL1)``) is the literals pushed to the temporary
  since it was last emptied.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    Literal,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import FactNotFound

#: The list the pushes build.
SCRATCH = "_GenINFO"

#: Where a function body ends, for the walks up from a push.
FUNCTION = {"function_expression", "method_definition", "function_declaration"}


def pushed_at(prototype: Node, source: bytes, index: int) -> Literal | list[Literal]:
    """The ``index``-th value ``this._GenINFO.push`` pushes in ``prototype``.

    Raises:
        FactNotFound: If a push before it runs in a loop's body, there are
            fewer pushes, or the value is neither a literal nor a temporary
            list of literals.
    """
    return _value(prototype, source, push_at(prototype, index))


def push_at(prototype: Node, index: int) -> Node:
    """The ``index``-th ``this._GenINFO.push(...)`` call in ``prototype``, itself.

    For a fact whose value is computed rather than literal: the caller reads
    the code around the call.

    Raises:
        FactNotFound: If a push before it runs in a loop's body, or there are
            fewer pushes.
    """
    pushes = _pushes(prototype, "this", SCRATCH)
    position = -1
    for push in pushes:
        if _in_loop_body(push):
            raise FactNotFound(
                f"a push at {push.start_byte} runs in a loop; positions past it are not fixed"
            )
        if _in_else_of_a_pushing_if(push, pushes):
            continue
        position += 1
        if position == index:
            return push
    raise FactNotFound(f"{SCRATCH} has {position + 1} pushes, not {index + 1}")


def _value(prototype: Node, source: bytes, push: Node) -> Literal | list[Literal]:
    arguments = push.child_by_field_name("arguments")
    if arguments is None or len(arguments.named_children) != 1:
        raise FactNotFound(f"the push at {push.start_byte} has no single argument")
    argument = arguments.named_children[0]
    if argument.type == "member_expression" and text_of(argument, source).startswith("this."):
        return _temporary(prototype, source, text_of(argument, source)[len("this.") :], push)
    return literal(argument, source)


def _temporary(prototype: Node, source: bytes, name: str, used: Node) -> list[Literal]:
    """The literals pushed to ``this.<name>`` since it was last set to ``[]``."""
    resets = [
        one["set"].start_byte
        for one in matches(
            prototype,
            "((assignment_expression left: (member_expression object: (this)"
            " property: (property_identifier) @name) right: (array) @empty) @set"
            f' (#eq? @name "{name}"))',
        )
        if one["set"].start_byte < used.start_byte
    ]
    if not resets:
        raise FactNotFound(f"this.{name} is pushed at {used.start_byte} but never emptied before")
    since = max(resets)
    found: list[Literal] = []
    for push in _pushes(prototype, "this", name):
        if since < push.start_byte < used.start_byte:
            if _in_loop_body(push):
                raise FactNotFound(f"this.{name} is filled in a loop at {push.start_byte}")
            arguments = push.child_by_field_name("arguments")
            if arguments is None or len(arguments.named_children) != 1:
                raise FactNotFound(f"a push to this.{name} at {push.start_byte} is not one value")
            found.append(literal(arguments.named_children[0], source))
    return found


def _pushes(prototype: Node, owner: str, name: str) -> list[Node]:
    """Every ``<owner>.<name>.push(...)`` call, in source order."""
    found = [
        one["call"]
        for one in matches(
            prototype,
            f"((call_expression function: (member_expression object: (member_expression"
            f" object: ({owner}) property: (property_identifier) @list) property:"
            f' (property_identifier) @method)) @call (#eq? @list "{name}") (#eq? @method "push"))',
        )
    ]
    return sorted(found, key=lambda node: node.start_byte)


def _in_loop_body(node: Node) -> bool:
    child, parent = node, node.parent
    while parent is not None and parent.type not in FUNCTION:
        if parent.type in {"for_statement", "while_statement", "do_statement"} and (
            child == parent.child_by_field_name("body")
        ):
            return True
        child, parent = parent, parent.parent
    return False


def _in_else_of_a_pushing_if(node: Node, pushes: list[Node]) -> bool:
    parent = node.parent
    while parent is not None and parent.type not in FUNCTION:
        if parent.type == "else_clause" and parent.parent is not None:
            consequence = parent.parent.child_by_field_name("consequence")
            if consequence is not None and any(
                consequence.start_byte <= one.start_byte < consequence.end_byte for one in pushes
            ):
                return True
        parent = parent.parent
    return False


def read_by_the_behaviour(prototype: Node, source: bytes, index: int) -> bool:
    """Whether the prototype's own code reads ``this._GenINFO[index]``."""
    return any(
        text_of(one["at"], source) == str(index)
        for one in matches(
            prototype,
            "((subscript_expression object: (member_expression object: (this)"
            f' property: (property_identifier) @list) index: (number) @at) (#eq? @list "{SCRATCH}"))',
        )
    )


def pushes_from(call: Node, source: bytes) -> list[Literal]:
    """The literal ``call`` pushes, and those of the pushes to the same list
    that follow it, in a comma sequence or as statements, up to the first thing
    that is not one: ``x.push("Null"), x.push("Zoomo"), ...``.

    Raises:
        FactNotFound: If ``call`` is not a push of one literal.
    """
    callee = call.child_by_field_name("function")
    if callee is None or not text_of(callee, source).endswith(".push"):
        raise FactNotFound(f"`{text_of(call, source)[:60]}` is not a push")
    pushed = text_of(callee, source)
    items = siblings(call)
    found: list[Literal] = []
    for one in items[items.index(_item(call)) :]:
        inner = unwrapped(one.named_children[0]) if one.type == "expression_statement" and one.named_children else unwrapped(one)
        target = inner.child_by_field_name("function") if inner.type == "call_expression" else None
        arguments = inner.child_by_field_name("arguments") if inner.type == "call_expression" else None
        if target is None or arguments is None or text_of(target, source) != pushed or len(arguments.named_children) != 1:
            break
        found.append(literal(arguments.named_children[0], source))
    return found


def _item(node: Node) -> Node:
    """The element of a sequence, or the statement, ``node`` is."""
    while node.parent is not None and node.parent.type in {"parenthesized_expression"}:
        node = node.parent
    if node.parent is not None and node.parent.type == "expression_statement":
        return node.parent
    return node


def siblings(call: Node) -> list[Node]:
    """The elements of the comma sequence ``call`` is in, flattened, or the
    statements of its block."""
    item = _item(call)
    top = item
    while top.parent is not None and top.parent.type == "sequence_expression":
        top = top.parent
    if top is not item:
        return _flattened(top)
    parent = item.parent
    return list(parent.named_children) if parent is not None else [item]


def _flattened(sequence: Node) -> list[Node]:
    found: list[Node] = []
    for child in sequence.named_children:
        if unwrapped(child).type == "sequence_expression":
            found += _flattened(unwrapped(child))
        else:
            found.append(child)
    return found
