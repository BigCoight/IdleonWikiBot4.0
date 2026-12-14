"""Where a value in a rule's code goes: the locals, ``DNSM`` fields, map
entries and lists it is written to, and every place each is read again.

:mod:`core.bonuses.stacking` follows a term through these to the arithmetic
that finally uses it. A name is what the code reads a value back by:
``DNSM.<field>`` for a field whatever alias reads it, ``DNSM.<field>[<key>]``
for an entry of a field's map or list, and the code's own text for a plain
local. A write cuts a plain local's earlier value off only for the reads on
its own paths; a field is never cut off by its own writes (see :func:`core.bonuses.stacking._kinds`).
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import _table_field
from idleonwikibot.core.bonuses.vocabulary import (
    BEHAVIOURS,
    CAST,
    FUNCTIONS,
    GET_BEHAVIOUR,
    LOOPS,
)
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.nodes import walk


def _property(node: Node, source: bytes) -> str:
    """The field a member read names (``h`` in ``x.h``); "" for anything else."""
    found = node.child_by_field_name("property") if node.type == "member_expression" else None
    return text_of(found, source) if found is not None else ""


def callee(node: Node | None, source: bytes) -> str:
    """The name a call calls, its last dotted part; "" for anything else."""
    if node is None or node.type != "call_expression":
        return ""
    found = node.child_by_field_name("function")
    return text_of(found, source).rsplit(".", 1)[-1] if found is not None else ""


def behaviour_step(parent: Node, node: Node, source: bytes) -> bool:
    """Whether ``parent`` is a step from an actor to a field of one of its behaviours, passing
    ``node``'s value on: ``.behaviors``, ``.getBehavior(name)``, the cast ``n.__cast(behaviour, type)``
    (its arguments, then the call), and a field read off the behaviour."""
    if parent.type == "member_expression" and parent.child_by_field_name("object") == node:
        return _property(parent, source) in (BEHAVIOURS, GET_BEHAVIOUR) or callee(node, source) in (GET_BEHAVIOUR, CAST)
    if parent.type == "call_expression":
        held = parent.child_by_field_name("function") == node and _property(node, source) == GET_BEHAVIOUR
        return held or (parent.child_by_field_name("arguments") == node and callee(parent, source) == CAST)
    return parent.type == "arguments" and callee(parent.parent, source) == CAST and parent.named_children[0] == node


@dataclass(frozen=True, slots=True)
class _Names:
    """The locals a rule binds to the ``DNSM`` table, and those bound to one of its fields."""

    tables: frozenset[str]
    #: local -> each assignment of it: where it ends, the part of the rule it
    #: runs in only on some paths (None: always), and the ``DNSM`` field it
    #: assigns ("" for any other value).
    fields: Mapping[str, list[tuple[int, tuple[int, int] | None, str]]]
    #: The span of each value pushed onto a ``DNSM`` list -> the entry it
    #: becomes, by its order among that list's pushes (``DNSM.F[0]``, ...).
    pushes: Mapping[tuple[int, int], str]


def _field_locals(root: Node, source: bytes,
                  tables: frozenset[str]) -> dict[str, list[tuple[int, tuple[int, int] | None, str]]]:
    """Each local's assignments, in order: where each ends, the part of the rule
    it runs in only on some paths, and the ``DNSM`` field it assigns ("" for
    any other value)."""
    held: dict[str, list[tuple[int, tuple[int, int] | None, str]]] = {}
    for node in walk(root):
        if node.type == "variable_declarator":
            target, value = node.child_by_field_name("name"), node.child_by_field_name("value")
        elif node.type == "assignment_expression":
            target, value = node.child_by_field_name("left"), node.child_by_field_name("right")
        else:
            continue
        if target is None or value is None or target.type != "identifier":
            continue
        field = _table_field(value, source, tables)
        held.setdefault(text_of(target, source), []).append(
            (node.end_byte, _branch(node), field[0] if field is not None else ""))
    return {local: sorted(writes) for local, writes in held.items()}


def _held(writes: list[tuple[int, tuple[int, int] | None, str]], at: Node) -> str | None:
    """The ``DNSM`` field a local holds where ``at`` reads it: the field its last
    assignment before ``at`` on ``at``'s path gave it, or, where no assignment
    always runs before it (one per branch of a test), the field every earlier
    assignment gives; None where that is not one field. Assignments on two or
    more branches after the last one on the path, all of one field, replace it:
    a local bound to the table, then to one field on each arm of a later test."""
    before = [one for one in writes if one[0] <= at.start_byte]
    on_path = [one for one in before if one[1] is None or one[1][0] <= at.start_byte < one[1][1]]
    since = before[before.index(on_path[-1]) + 1:] if on_path else before
    if len({one[1] for one in since}) > 1 and len({one[2] for one in since}) == 1 and since[0][2]:
        return since[0][2]
    if on_path:
        return on_path[-1][2] or None
    fields = {one[2] for one in before}
    return next(iter(fields)) if len(fields) == 1 and "" not in fields else None


def _pushes(root: Node, source: bytes, tables: frozenset[str]) -> dict[tuple[int, int], str]:
    """Each value pushed onto a ``DNSM`` list, by its span, named as the entry it
    becomes: the n-th push of a list is its entry n. Where a list's pushes do
    not all run on the same paths (Talent Points pushes tab 4 in one branch of
    a test or the other), which entry a value becomes would be guessed, so each
    is named as the whole list."""
    found: dict[str, list[Node]] = {}
    for node in walk(root):
        function = node.child_by_field_name("function") if node.type == "call_expression" else None
        arguments = node.child_by_field_name("arguments")
        if function is None or arguments is None or _property(function, source) != "push" \
                or len(arguments.named_children) != 1:
            continue
        holder = function.child_by_field_name("object")
        listed = _table_field(holder, source, tables) if holder is not None else None
        if listed is not None:
            found.setdefault(listed[0], []).append(arguments.named_children[0])
    out: dict[tuple[int, int], str] = {}
    for field, values in found.items():
        numbered = len({_branch(one) for one in values}) == 1
        for at, value in enumerate(sorted(values, key=lambda one: one.start_byte)):
            out[(value.start_byte, value.end_byte)] = f"DNSM.{field}[{at}]" if numbered else f"DNSM.{field}"
    return out


def _branch(node: Node) -> tuple[int, int] | None:
    """The span of the innermost part of the rule ``node`` runs in only on some
    paths (a branch of a test, the right side of ``&&`` / ``||``, a loop's body
    or step; a loop's start always runs); None where it always runs."""
    while node.parent is not None and node.parent.type not in FUNCTIONS:
        parent = node.parent
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        if (parent.type in ("ternary_expression", "if_statement")
                and parent.child_by_field_name("condition") != node) \
                or (operator is not None and operator.type in ("&&", "||")
                    and parent.child_by_field_name("right") == node) \
                or (parent.type in LOOPS and node in (parent.child_by_field_name("body"),
                                                      parent.child_by_field_name("increment"))):
            return (node.start_byte, node.end_byte)
        node = parent
    return None


def _entry(node: Node, source: bytes, names: _Names) -> str | None:
    """``DNSM.<field>[<key>]`` where ``node`` is an entry of a ``DNSM`` field's
    map (``x.h[k]`` or ``x.h.k``), read directly or through a local holding the
    field; None otherwise."""
    if node.type == "subscript_expression":
        key = node.child_by_field_name("index")
    elif node.type == "member_expression":
        key = node.child_by_field_name("property")
    else:
        return None
    step = node.child_by_field_name("object")
    if key is None or step is None:
        return None
    if node.type == "subscript_expression":
        listed = _table_field(step, source, names.tables)
        if listed is not None:
            return f"DNSM.{listed[0]}[{text_of(key, source)}]"
    if _property(step, source) != "h":
        return None
    holder = step.child_by_field_name("object")
    if holder is None:
        return None
    if holder.type == "identifier":
        field = _held(names.fields.get(text_of(holder, source), []), node)
    else:
        found = _table_field(holder, source, names.tables)
        field = found[0] if found is not None else None
    return f"DNSM.{field}[{text_of(key, source)}]" if field is not None else None


def _name(node: Node, source: bytes, names: _Names) -> str:
    """What a local or field is called: a ``DNSM`` field or entry by its field
    whatever alias reads it."""
    entry = _entry(node, source, names)
    if entry is not None:
        return entry
    field = _table_field(node, source, names.tables)
    return field_name(field[0]) if field is not None else text_of(node, source)


def _local(node: Node, source: bytes, names: _Names) -> str | None:
    """The local ``node`` is assigned to, where it is a declaration's or assignment's whole value."""
    parent = node.parent
    if parent is None:
        return None
    if parent.type == "variable_declarator" and parent.child_by_field_name("value") == node:
        name = parent.child_by_field_name("name")
        return _name(name, source, names) if name is not None else None
    if parent.type == "assignment_expression" and parent.child_by_field_name("right") == node:
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    if parent.type == "augmented_assignment_expression":
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    if parent.type == "arguments":
        return names.pushes.get((node.start_byte, node.end_byte))
    return None


def _read_index(root: Node, source: bytes, names: _Names) -> dict[str, list[Node]]:
    """Every read of every local, ``DNSM`` field or field entry, by its name."""
    found: dict[str, list[Node]] = {}
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type in ("identifier", "member_expression") or _entry(node, source, names) is not None:
            parent = node.parent
            written = parent is not None and (
                (parent.type == "variable_declarator" and parent.child_by_field_name("name") == node)
                or (parent.type == "assignment_expression" and parent.child_by_field_name("left") == node)
                or _is_base_of_write(node))
            if not written:
                name = _name(node, source, names)
                found.setdefault(name, []).append(node)
                if is_field(name) and "[" in name:
                    # An entry read is also a read of its whole field, and one
                    # by a computed key may read any entry.
                    field, key = name[:-1].split("[", 1)
                    found.setdefault(field, []).append(node)
                    if not _literal_key(key):
                        found.setdefault(f"{field}[*]", []).append(node)
                continue
        stack.extend(node.children)
    return found


def _is_base_of_write(node: Node) -> bool:
    """Whether ``node`` is the table an assignment writes an entry of
    (``DNSM.F`` in ``DNSM.F[i] = v``): writing an entry does not read the table."""
    top = node
    while top.parent is not None and top.parent.type in ("subscript_expression", "member_expression")             and top.parent.child_by_field_name("object") == top:
        top = top.parent
    return top is not node and top.parent is not None and top.parent.type == "assignment_expression"         and top.parent.child_by_field_name("left") == top


def _literal_key(key: str) -> bool:
    """Whether an entry's key is written out: a number or a quoted string."""
    return key.isdigit() or (len(key) > 1 and key[0] == key[-1] and key[0] in "\"'")


def field_name(field: str) -> str:
    """The name this module gives the stat-manager field ``field``."""
    return f"DNSM.{field}"


def is_field(name: str) -> bool:
    """Whether a name this module gives is a ``DNSM`` field or one of its entries."""
    return name.startswith("DNSM.")


def _reads_of(reads: Mapping[str, list[Node]], local: str) -> list[Node]:
    """Every read of ``local``; for an entry, the reads of its field by a
    computed key too."""
    found = list(reads.get(local, []))
    if is_field(local) and local.endswith("]"):
        field, key = local[:-1].split("[", 1)
        found += reads.get(field + "[*]", [])
        if not _literal_key(key):
            # An entry written by a computed key may be any entry: a read of
            # the field or of any one of its entries reads it.
            found += [read for read in reads.get(field, []) if read not in found]
    return found


def _write_index(root: Node, source: bytes,
                 names: _Names) -> dict[str, list[tuple[int, tuple[int, int] | None]]]:
    """Where each local, field or entry is assigned a new value, by its name:
    where the assignment ends, and the part of the rule it runs in only on some
    paths (None where it always runs)."""
    found: dict[str, list[tuple[int, tuple[int, int] | None]]] = {}
    for node in walk(root):
        if node.type == "variable_declarator":
            target = node.child_by_field_name("name")
        elif node.type == "assignment_expression":
            target = node.child_by_field_name("left")
        else:
            continue
        if target is not None:
            found.setdefault(_name(target, source, names), []).append((node.end_byte, _branch(node)))
    return found


def _replaced(writes: list[tuple[int, tuple[int, int] | None]], after: int, read: Node) -> bool:
    """Whether a write between ``after`` and ``read`` always runs before it: one
    that always runs, or one on a path the read is on too (``s = i++`` ahead of
    ``X[s]`` in the same loop body). ``bun_u && (t.h.X = i)`` does not."""
    return any(after < end <= read.start_byte
               and (span is None or span[0] <= read.start_byte < span[1])
               for end, span in writes)


def rescaled_field(product: Node, source: bytes, names: _Names,
                   reads: Mapping[str, list[Node]], field: str) -> bool:
    """Whether the value of ``product`` -- a product or a sum -- is written back
    into the stat-manager field ``field``, directly or through the local it is
    assigned to: the total accumulating or scaling itself, where the rows the
    total sums are placed. A read of the total there is looked through to where
    the total is read next."""
    target = _local(product, source, names)
    if target is not None and not is_field(target):
        later = [read for read in _reads_of(reads, target) if read.start_byte > product.end_byte]
        target = _local(min(later, key=_start), source, names) if later else None
    return target == field_name(field)


def _start(node: Node) -> int:
    return node.start_byte
