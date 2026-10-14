"""One-off patch: a write ends the value before it for the reads on its own paths."""
import pathlib

p = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = p.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


sub('''def _write_index(root: Node, source: bytes, names: _Names) -> dict[str, list[int]]:
    """Where each local, field or entry is always assigned a new value, by its
    name: a read after the assignment ends reads the new value. A write on some
    paths only (``bun_u && (t.h.X = i)``) leaves the old value read past it."""
    found: dict[str, list[int]] = {}
    for node in _walk(root):
        if node.type == "variable_declarator":
            target = node.child_by_field_name("name")
        elif node.type == "assignment_expression":
            target = node.child_by_field_name("left")
        else:
            continue
        if target is not None and not _in_choice(node):
            found.setdefault(_name(target, source, names), []).append(node.end_byte)
    return found''', '''def _write_index(root: Node, source: bytes,
                 names: _Names) -> dict[str, list[tuple[int, tuple[int, int] | None]]]:
    """Where each local, field or entry is assigned a new value, by its name:
    where the assignment ends, and the part of the rule it runs in only on some
    paths (None where it always runs)."""
    found: dict[str, list[tuple[int, tuple[int, int] | None]]] = {}
    for node in _walk(root):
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
               for end, span in writes)''')
sub('''            until = None if local.startswith("DNSM.") else min(
                (at for at in walk.writes.get(local, []) if at > child.end_byte), default=None)''',
    '''            writes = [] if local.startswith("DNSM.") else walk.writes.get(local, [])''')
sub('''                if read.start_byte > child.end_byte and (until is None or read.start_byte < until):''',
    '''                if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read):''')
p.write_text(t, encoding="utf-8")
