"""One-off patch: a local holds the field its last write on the path gave it; a
computed-key read stands for every entry of its field."""
import pathlib

p = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = p.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


sub('''    #: local -> the ``DNSM`` field it holds, for a local every assignment of
    #: which is that one field.
    fields: Mapping[str, str]''', '''    #: local -> each assignment of it: where it ends, the part of the rule it
    #: runs in only on some paths (None: always), and the ``DNSM`` field it
    #: assigns ("" for any other value).
    fields: Mapping[str, list[tuple[int, tuple[int, int] | None, str]]]''')
sub('''def _field_locals(root: Node, source: bytes, tables: frozenset[str]) -> dict[str, str]:
    """``local -> DNSM field`` for each local only ever assigned that field."""
    held: dict[str, set[str]] = {}
    for node in _walk(root):
        if node.type == "variable_declarator":
            target, value = node.child_by_field_name("name"), node.child_by_field_name("value")
        elif node.type == "assignment_expression":
            target, value = node.child_by_field_name("left"), node.child_by_field_name("right")
        else:
            continue
        if target is None or value is None or target.type != "identifier":
            continue
        field = _table_field(value, source, tables)
        held.setdefault(text_of(target, source), set()).add(field[0] if field is not None else "")
    return {local: next(iter(fields)) for local, fields in held.items() if len(fields) == 1 and "" not in fields}''',
    '''def _field_locals(root: Node, source: bytes,
                  tables: frozenset[str]) -> dict[str, list[tuple[int, tuple[int, int] | None, str]]]:
    """Each local's assignments, in order: where each ends, the part of the rule
    it runs in only on some paths, and the ``DNSM`` field it assigns ("" for
    any other value)."""
    held: dict[str, list[tuple[int, tuple[int, int] | None, str]]] = {}
    for node in _walk(root):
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
    assignment gives; None where that is not one field."""
    before = [one for one in writes if one[0] <= at.start_byte]
    on_path = [one for one in before if one[1] is None or one[1][0] <= at.start_byte < one[1][1]]
    if on_path:
        return on_path[-1][2] or None
    fields = {one[2] for one in before}
    return next(iter(fields)) if len(fields) == 1 and "" not in fields else None''')
sub('''        field = names.fields.get(text_of(holder, source))''',
    '''        field = _held(names.fields.get(text_of(holder, source), []), node)''')
sub('''                name = _name(node, source, names)
                found.setdefault(name, []).append(node)
                if name.startswith("DNSM.") and "[" in name:
                    # An entry read is also a read of its whole field.
                    found.setdefault(name.split("[", 1)[0], []).append(node)''', '''                name = _name(node, source, names)
                found.setdefault(name, []).append(node)
                if name.startswith("DNSM.") and "[" in name:
                    # An entry read is also a read of its whole field, and one
                    # by a computed key may read any entry.
                    field, key = name[:-1].split("[", 1)
                    found.setdefault(field, []).append(node)
                    if not _literal_key(key):
                        found.setdefault(f"{field}[*]", []).append(node)''')
sub('''def _write_index(root: Node, source: bytes,''', '''def _literal_key(key: str) -> bool:
    """Whether an entry's key is written out: a number or a quoted string."""
    return key.isdigit() or (len(key) > 1 and key[0] == key[-1] and key[0] in "\\"'")


def _reads_of(walk: _Walk, local: str) -> list[Node]:
    """Every read of ``local``; for an entry, the reads of its field by a
    computed key too."""
    found = list(walk.reads.get(local, []))
    if local.startswith("DNSM.") and local.endswith("]"):
        found += walk.reads.get(local.split("[", 1)[0] + "[*]", [])
    return found


def _write_index(root: Node, source: bytes,''')
sub('''            for read in walk.reads.get(local, []):
                if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read):''',
    '''            for read in _reads_of(walk, local):
                if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read):''')
p.write_text(t, encoding="utf-8")
