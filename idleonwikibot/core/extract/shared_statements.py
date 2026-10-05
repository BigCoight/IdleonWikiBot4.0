"""The statements a stat branch reads that the function runs before its branches.

A dispatch function may compute a total once and read it in several branches:
``AFKgainrates`` adds the AFK gains every skill but fighting shares into
``DNSM.AFKgainzzALL`` (``if ("Fighting" != e) { ... }``), and its ``Mining``
branch returns ``.5 + ... + DNSM.AFKgainzzALL ...``. The branch alone names the
total, not what it is made of. :func:`shared_for` gives a branch the
statements, outside every keyed branch and before it, whose guards hold for
its key and which set a ``DNSM`` value the branch reads (or a statement it
takes reads, in turn). A guard the key does not settle keeps its statement
out: what the statement adds is not known to be there for that key.
"""

from __future__ import annotations

import bisect
import re
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.logic.dispatch import (
    _NESTED_FUNCTION,
    _effects_and_test,
    _string_literal,
    _text,
    _unwrapped,
    settled_by,
)

#: A ``DNSM`` value written: ``t.h.AFKgainzzALL = i`` (not ``==``).
_WRITES = re.compile(r"\.h\.(\w+)\s*=(?!=)")
#: A ``DNSM`` value read.
_READS = re.compile(r"\.h\.(\w+)\b(?!\s*=(?!=))")

#: A local variable written: ``i = ...`` or ``var t = ..., i = ...`` (not a member).
_LOCAL_WRITES = re.compile(r"(?<![.\w$])([A-Za-z_$][\w$]*)\s*=(?!=)")
#: A name read where it is not a member: a local, or a module alias (``a``, ``c``).
_NAMES = re.compile(r"(?<![.\w$])([A-Za-z_$][\w$]*)\b(?!\s*=(?!=))")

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
    if operator is None or left is None or right is None or _text(operator, source) not in {"==", "==="}:
        return False
    return any(_string_literal(first, source) is not None and _text(second, source) == param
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
        text = _text(node, source)
        out.append(Shared(node, guards, frozenset(_WRITES.findall(text)), frozenset(_READS.findall(text)),
                          frozenset(_LOCAL_WRITES.findall(text)), frozenset(_NAMES.findall(text))))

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
                if not holds_a_key_test(one):
                    keep(one, guards)
            if _is_key_test(test, param, source):
                # A keyed branch: its body is that key's own, read with its rule.
                if alternative is not None:
                    stack.append((alternative, guards))
                continue
            if consequence is not None:
                stack.append((consequence, (*guards, (test, True))))
            if alternative is not None:
                stack.append((alternative, (*guards, (test, False))))
            continue
        if node.type in _STATEMENTS and not holds_a_key_test(node):
            keep(node, guards)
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


def shared_for(shared: list[Shared], key: str, start: int, reads: str, param: str, source: bytes) -> list[str]:
    """The statements, before ``start``, that the branch ``key`` reads through
    the ``DNSM`` values in ``reads``, in source order.

    A value read is what its last write before the read left, so each name
    read -- a ``DNSM`` value or a local -- brings the nearest statement before
    the reader that writes it. A write that reads the value itself
    (``i = SkillStatsDN + 4``) carries the chain back to the write before it;
    a reset (``SkillStatsDN = 0``) ends it.
    """
    reachable = [one for one in shared if one.node.end_byte <= start and all(
        settled_by(test, key, param, source) is holds for test, holds in one.guards)]

    def nearest(before: int, name: str, local: bool) -> int | None:
        for other in range(before - 1, -1, -1):
            if name in (reachable[other].locals_written if local else reachable[other].writes):
                return other
        return None

    queue = [found for name in set(_READS.findall(reads))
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
    return [_text(one.node, source) for at, one in enumerate(reachable) if at in taken]
