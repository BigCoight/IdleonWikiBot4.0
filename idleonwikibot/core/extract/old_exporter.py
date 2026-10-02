"""What a bundle from the older Stencyl exporter needs that an `N.js` does not.

Builds up to 2023 ship `Z.js`, written by an older Haxe compiler. It routes
every `StringMap` write and read through a guard against reserved key names::

    null != d.equip ? e.setReserved("equip", a) : e.h.equip = a

`d` is Haxe's `__map_reserved`, a top-level `{}` the game never fills, so
the guard always takes its second branch -- the same `e.h.equip = a` an `N.js`
writes directly. The minifier renames it per build (`d` in January 2023, `c`
in April 2021), so it is found by that shape rather than by name.

An `N.js` holds no such guard, and nothing here changes how one is read.
"""

from __future__ import annotations

from collections import Counter

from tree_sitter import Node, Tree

#: The method only the guarded write calls. A bundle without it has no guard.
GUARDED_WRITE = "setReserved"


def find_map_reserved(tree: Tree) -> str | None:
    """The identifier the bundle uses as `__map_reserved`, or None.

    The one most often tested in `null != X.key ? Y.setReserved(...) : ...`.
    Measured: 50,885 guards on `d` in January 2023's `Z.js`, 27,917 on `c` in
    April 2021's, and none in an `N.js`.
    """
    source = tree.root_node.text
    if source is None or f".{GUARDED_WRITE}(".encode() not in source:
        return None
    found: Counter[str] = Counter()
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "ternary_expression":
            guard = _guard(node)
            if guard is not None:
                found[guard] += 1
        stack.extend(node.children)
    return found.most_common(1)[0][0] if found else None


def _guard(node: Node) -> str | None:
    """`X` when ``node`` is `null != X.key ? Y.setReserved(...) : ...`."""
    condition = node.child_by_field_name("condition")
    consequence = node.child_by_field_name("consequence")
    if condition is None or consequence is None:
        return None
    if condition.type != "binary_expression" or consequence.type != "call_expression":
        return None
    operator = condition.child_by_field_name("operator")
    left = condition.child_by_field_name("left")
    right = condition.child_by_field_name("right")
    if operator is None or operator.text != b"!=" or left is None or left.type != "null":
        return None
    if right is None or right.type != "member_expression":
        return None
    owner = right.child_by_field_name("object")
    if owner is None or owner.type != "identifier" or owner.text is None:
        return None
    method = consequence.child_by_field_name("function")
    called = None if method is None else method.child_by_field_name("property")
    if called is None or called.text != GUARDED_WRITE.encode():
        return None
    return owner.text.decode("utf-8")
