"""The statements a stat branch reads that the function runs before its branches.

A dispatch function may compute a total once and read it in several branches:
``AFKgainrates`` adds the AFK gains every skill but fighting shares into
``DNSM.AFKgainzzALL`` (``if ("Fighting" != e) { ... }``), and its ``Mining``
branch returns ``.5 + ... + DNSM.AFKgainzzALL ...``. The branch alone names the
total, not what it is made of. :func:`shared_for` gives a branch the
statements, outside every keyed branch and before it, whose guards hold for
its key and which set a ``DNSM`` value the branch reads (or a statement it
takes reads, in turn). A guard the key fails keeps its statement out; a guard
the key does not settle (``-1 == Dungon()``) is looked through, and the
statement is kept as it runs where the test holds: a stat's terms are what it
reads when they apply. Under such a guard only a write that reads its value
back is taken; one that sets it afresh (``DungeonStats`` made where missing)
would cut off what came before it.

A keyed choice outside the branches is a guard like any other: ``TotalStats``
scales the worn total, ``"STR" == e ? (... TotalStatsDN * (1 + Talent(96) ...))
: "AGI" == e ? ...``, before its own ``"STR" == e`` branch reads it. Each arm
holds where its key test does, and the arm after it where the test fails. The
right side of ``a && b`` runs where ``a`` holds, of ``a || b`` where it fails.
"""

from __future__ import annotations

import bisect
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.nodes import text as node_text
from idleonwikibot.core.logic.dispatch import (
    _NESTED_FUNCTION,
    _effects_and_test,
    _string_literal,
    _unwrapped,
    settled_by,
)


def _assigned(node: Node) -> bool:
    """Whether ``node`` is what an assignment (``=``, not ``+=``) or a declaration writes."""
    parent = node.parent
    if parent is None:
        return False
    if parent.type == "assignment_expression":
        return parent.child_by_field_name("left") == node
    return parent.type == "variable_declarator" and parent.child_by_field_name("name") == node


def _names(nodes: list[Node], source: bytes) -> tuple[set[str], set[str], set[str], set[str]]:
    """The ``DNSM`` values (``x.h.<name>``) written and read, and the locals written
    and the names read, in ``nodes``."""
    writes: set[str] = set()
    reads: set[str] = set()
    locals_written: set[str] = set()
    names: set[str] = set()
    stack = list(nodes)
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type == "member_expression":
            owner = node.child_by_field_name("object")
            named = node.child_by_field_name("property")
            held = owner.child_by_field_name("property") if owner is not None and owner.type == "member_expression" else None
            if named is not None and held is not None and node_text(held, source) == "h":
                (writes if _assigned(node) else reads).add(node_text(named, source))
        elif node.type == "identifier":
            (locals_written if _assigned(node) else names).add(node_text(node, source))
    return writes, reads, locals_written, names


_STATEMENTS = frozenset({"expression_statement", "variable_declaration", "lexical_declaration"})


@dataclass(frozen=True, slots=True)
class Shared:
    """One statement outside the keyed branches, and the tests around it."""

    node: Node
    #: Each enclosing test and whether the statement runs where it holds.
    guards: tuple[tuple[Node, bool], ...]
    writes: frozenset[str]
    reads: frozenset[str]
    #: Local variables the statement assigns, and the names it reads.
    locals_written: frozenset[str] = frozenset()
    names: frozenset[str] = frozenset()


def _is_key_test(node: Node, param: str, source: bytes) -> bool:
    node = _unwrapped(node)
    if node.type != "binary_expression":
        return False
    operator = node.child_by_field_name("operator")
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if operator is None or left is None or right is None or node_text(operator, source) not in {"==", "==="}:
        return False
    return any(_string_literal(first, source) is not None and node_text(second, source) == param
               for first, second in ((left, right), (right, left)))


def _key_tests(body: Node, param: str, source: bytes) -> list[int]:
    """The start of every key test in the body, sorted."""
    found: list[int] = []
    stack = [body]
    while stack:
        node = stack.pop()
        if node.type in _NESTED_FUNCTION:
            continue
        if node.type == "binary_expression" and _is_key_test(node, param, source):
            found.append(node.start_byte)
        stack.extend(node.children)
    return sorted(found)


def shared_statements(body: Node, param: str, source: bytes) -> list[Shared]:
    """Every statement of the body outside a keyed branch, with its guards."""
    tests = _key_tests(body, param, source)

    def holds_a_key_test(node: Node) -> bool:
        at = bisect.bisect_left(tests, node.start_byte)
        return at < len(tests) and tests[at] < node.end_byte

    out: list[Shared] = []

    def keep(node: Node, guards: tuple[tuple[Node, bool], ...]) -> None:
        writes, reads, locals_written, names = _names([node], source)
        out.append(Shared(node, guards, frozenset(writes), frozenset(reads), frozenset(locals_written), frozenset(names)))

    stack: list[tuple[Node, tuple[tuple[Node, bool], ...]]] = [(body, ())]
    while stack:
        node, guards = stack.pop()
        if node.type in _NESTED_FUNCTION:
            continue
        if node.type in {"if_statement", "ternary_expression"}:
            condition = node.child_by_field_name("condition")
            consequence = node.child_by_field_name("consequence")
            alternative = node.child_by_field_name("alternative")
            if condition is None:
                continue
            effects, test = _effects_and_test(condition)
            for one in effects:
                if holds_a_key_test(one):
                    stack.append((one, guards))
                else:
                    keep(one, guards)
            if consequence is not None:
                stack.append((consequence, (*guards, (test, True))))
            if alternative is not None:
                stack.append((alternative, (*guards, (test, False))))
            continue
        if node.type in _STATEMENTS and not holds_a_key_test(node):
            keep(node, guards)
            continue
        if node.type == "binary_expression" and holds_a_key_test(node):
            operator = node.child_by_field_name("operator")
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            said = node_text(operator, source) if operator is not None else ""
            if left is not None and right is not None and said in {"&&", "||"}:
                stack.append((right, (*guards, (left, said == "&&"))))
                if holds_a_key_test(left):
                    stack.append((left, guards))
                continue
        if node.type == "sequence_expression":
            # ``return t = DNSM, i = ..., t.h.X = i, "Mining" == e ? ... : ...``: the
            # steps before the keyed chain run first, for every key.
            parts = [child for child in node.named_children if child.type != "comment"]
            for part in parts:
                if holds_a_key_test(part):
                    stack.append((part, guards))
                else:
                    keep(part, guards)
            continue
        stack.extend((child, guards) for child in reversed(node.children))
    return sorted(out, key=lambda one: one.node.start_byte)


def shared_for(shared: list[Shared], key: str, start: int, reads: list[Node], param: str, source: bytes) -> list[str]:
    """The statements, before ``start``, that the branch ``key`` reads through
    the ``DNSM`` values read in ``reads``, the branch's code, in source order.

    A value read is what its last write before the read left, so each name
    read -- a ``DNSM`` value or a local -- brings the nearest statement before
    the reader that writes it. A write that reads the value itself
    (``i = SkillStatsDN + 4``) carries the chain back to the write before it;
    a reset (``SkillStatsDN = 0``) ends it.
    """
    reachable = [one for one in shared if one.node.end_byte <= start and all(
        settled_by(test, key, param, source) in (holds, None) for test, holds in one.guards)]

    unsettled = [any(settled_by(test, key, param, source) is None for test, _ in one.guards) for one in reachable]

    def nearest(before: int, name: str, local: bool) -> int | None:
        for other in range(before - 1, -1, -1):
            written = reachable[other].locals_written if local else reachable[other].writes
            if name in written and (local or not unsettled[other] or accumulates(other, name)):
                return other
        return None

    def accumulates(at: int, name: str) -> bool:
        """Whether the write at ``at`` reads ``name`` back, itself or through a local it stores."""
        one = reachable[at]
        if name in one.reads:
            return True
        for local in one.names - one.locals_written:
            found = nearest(at, local, local=True)
            if found is not None and name in reachable[found].reads:
                return True
        return False

    queue = [found for name in _names(reads, source)[1]
             if (found := nearest(len(reachable), name, local=False)) is not None]
    taken: set[int] = set()
    while queue:
        at = queue.pop()
        if at in taken:
            continue
        taken.add(at)
        one = reachable[at]
        for name in one.reads:
            if (found := nearest(at, name, local=False)) is not None:
                queue.append(found)
        for name in one.names - one.locals_written:
            if (found := nearest(at, name, local=True)) is not None:
                queue.append(found)
    return [node_text(one.node, source) for at, one in enumerate(reachable) if at in taken]
