"""One-off patch: _up's widenings as one predicate; push field naming typed."""
import pathlib

p = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = p.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


start = t.index('def _up(node: Node, source: bytes) -> Node:')
end = t.index('def _property(node: Node, source: bytes) -> str:')
t = t[:start] + '''def _up(node: Node, source: bytes) -> Node:
    """``node`` widened over what does not change how it stacks."""
    while node.parent is not None:
        parent = node.parent
        if parent.type == "arguments" and _callee(parent.parent, source) in ROUNDING + RANGES:
            node = parent.parent  # type: ignore[assignment]
        elif _transparent(parent, node, source):
            node = parent
        else:
            break
    return node


def _transparent(parent: Node, node: Node, source: bytes) -> bool:
    """Whether ``parent`` passes ``node``'s value on unchanged in how it stacks:
    parentheses, a sign, an index or the ``.h`` step of a map read, a branch of
    a choice, the last value of a comma sequence, ``x|0``."""
    holds = parent.child_by_field_name("object") == node
    if parent.type in ("parenthesized_expression", "unary_expression"):
        return True
    if parent.type == "subscript_expression":
        return holds
    if parent.type == "member_expression":
        return holds and "h" in (_property(parent, source), _property(node, source))
    if parent.type == "ternary_expression":
        return parent.child_by_field_name("condition") != node
    if parent.type == "sequence_expression":
        return parent.named_children[-1] == node
    right = parent.child_by_field_name("right")
    return parent.type == "binary_expression" and _op(parent, source) == "|" \\
        and parent.child_by_field_name("left") == node \\
        and right is not None and text_of(right, source) == "0"


''' + t[end:]
sub('''        field = _table_field(holder, source, tables) if holder is not None else None
        if field is not None:
            found.setdefault(field[0], []).append(arguments.named_children[0])''',
    '''        listed = _table_field(holder, source, tables) if holder is not None else None
        if listed is not None:
            found.setdefault(listed[0], []).append(arguments.named_children[0])''')
sub('''from idleonwikibot.core.bonuses.terms import Term, _aliases, _table_field, _walk, term_nodes''',
    '''from idleonwikibot.core.bonuses.terms import (
    Term,
    _aliases,
    _table_field,
    _walk,
    term_nodes,
)''')
p.write_text(t, encoding="utf-8")
