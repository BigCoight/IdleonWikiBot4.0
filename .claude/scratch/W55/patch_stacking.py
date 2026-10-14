"""One-off patch of core/bonuses/stacking.py: list pushes, `s +=`, rebinding, roll bounds."""
import pathlib

p = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = p.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


sub('''ROUNDING = ("floor", "round", "ceil", "asNumber")
''', '''ROUNDING = ("floor", "round", "ceil", "asNumber")
#: Calls whose result moves with each argument: a roll between two bounds.
RANGES = ("randomInt",)
''')
sub('''        elif parent.type == "arguments" and _callee(parent.parent, source) in ROUNDING:''',
    '''        elif parent.type == "arguments" and _callee(parent.parent, source) in ROUNDING + RANGES:''')
sub('''        elif parent.type == "sequence_expression" and parent.named_children[-1] == node:
            node = parent
''', '''        elif parent.type == "sequence_expression" and parent.named_children[-1] == node:
            node = parent
        elif parent.type == "binary_expression" and _op(parent, source) == "|" \\
                and parent.child_by_field_name("left") == node \\
                and text_of(parent.child_by_field_name("right") or node, source) == "0":
            node = parent  # `x|0` truncates
''')
sub('''    tables: frozenset[str]
    #: local -> the ``DNSM`` field it holds, for a local every assignment of
    #: which is that one field.
    fields: Mapping[str, str]
''', '''    tables: frozenset[str]
    #: local -> the ``DNSM`` field it holds, for a local every assignment of
    #: which is that one field.
    fields: Mapping[str, str]
    #: The span of each value pushed onto a ``DNSM`` list -> the entry it
    #: becomes, by its order among that list's pushes (``DNSM.F[0]``, ...).
    pushes: Mapping[tuple[int, int], str]
''')
sub('''def _entry(node: Node, source: bytes, names: _Names) -> str | None:''', '''def _pushes(root: Node, source: bytes, tables: frozenset[str]) -> dict[tuple[int, int], str]:
    """Each value pushed onto a ``DNSM`` list, by its span, named as the entry it
    becomes: the n-th push of a list is its entry n. A list pushed inside a
    choice is not named, since which entry a value becomes would be guessed."""
    found: dict[str, list[Node]] = {}
    for node in _walk(root):
        function = node.child_by_field_name("function") if node.type == "call_expression" else None
        arguments = node.child_by_field_name("arguments")
        if function is None or arguments is None or _property(function, source) != "push" \\
                or len(arguments.named_children) != 1:
            continue
        holder = function.child_by_field_name("object")
        field = _table_field(holder, source, tables) if holder is not None else None
        if field is not None:
            found.setdefault(field[0], []).append(arguments.named_children[0])
    out: dict[tuple[int, int], str] = {}
    for field, values in found.items():
        if any(_in_choice(one) for one in values):
            continue
        for at, value in enumerate(sorted(values, key=lambda one: one.start_byte)):
            out[(value.start_byte, value.end_byte)] = f"DNSM.{field}[{at}]"
    return out


def _in_choice(node: Node) -> bool:
    """Whether ``node`` runs only on one branch of a test."""
    parent = node.parent
    while parent is not None and parent.type not in STOPS:
        if parent.type in ("ternary_expression", "if_statement"):
            return True
        parent = parent.parent
    return False


def _entry(node: Node, source: bytes, names: _Names) -> str | None:''')
sub('''    step = node.child_by_field_name("object")
    if key is None or step is None or _property(step, source) != "h":
        return None
    holder = step.child_by_field_name("object")''', '''    step = node.child_by_field_name("object")
    if key is None or step is None:
        return None
    if node.type == "subscript_expression":
        listed = _table_field(step, source, names.tables)
        if listed is not None:
            return f"DNSM.{listed[0]}[{text_of(key, source)}]"
    if _property(step, source) != "h":
        return None
    holder = step.child_by_field_name("object")''')
sub('''    if parent.type == "assignment_expression" and parent.child_by_field_name("right") == node:
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    return None''', '''    if parent.type == "assignment_expression" and parent.child_by_field_name("right") == node:
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    if parent.type == "augmented_assignment_expression":
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    if parent.type == "arguments":
        return names.pushes.get((node.start_byte, node.end_byte))
    return None''')
sub('''            if not written:
                found.setdefault(_name(node, source, names), []).append(node)
                continue
        stack.extend(node.children)
    return found''', '''            if not written:
                name = _name(node, source, names)
                found.setdefault(name, []).append(node)
                if name.startswith("DNSM.") and "[" in name:
                    # An entry read is also a read of its whole field.
                    found.setdefault(name.split("[", 1)[0], []).append(node)
                continue
        stack.extend(node.children)
    return found


def _write_index(root: Node, source: bytes, names: _Names) -> dict[str, list[int]]:
    """Where each local, field or entry is assigned a new value, by its name:
    a read after that reads the new value."""
    found: dict[str, list[int]] = {}
    for node in _walk(root):
        if node.type == "variable_declarator":
            target = node.child_by_field_name("name")
        elif node.type == "assignment_expression":
            target = node.child_by_field_name("left")
        else:
            continue
        if target is not None:
            found.setdefault(_name(target, source, names), []).append(node.start_byte)
    return found''')
sub('''        self.names = _Names(tables, _field_locals(root, source, tables))
        self.reads = _read_index(root, source, self.names)''', '''        self.names = _Names(tables, _field_locals(root, source, tables),
                            _pushes(root, source, tables))
        self.reads = _read_index(root, source, self.names)
        self.writes = _write_index(root, source, self.names)''')
sub('''            # Followed to every later read. A local copied into a field nothing
            # here reads again is a store, not part of the value, and a local
            # read back into itself adds nothing it has not already said.
            found: set[Stacking] = set()
            for read in walk.reads.get(local, []):
                if read.start_byte > child.end_byte:
                    for outer in walk.place(read):
                        found.add(_through(outer, members, group))
            return found''', '''            # Followed to every later read before the local is assigned again. A
            # local copied into a field nothing here reads again is a store, not
            # part of the value, and a local read back into itself adds nothing
            # it has not already said. `s += x` sums x into s.
            if parent.type == "augmented_assignment_expression":
                members, group = max(members, 2), parent.start_byte
            until = min((at for at in walk.writes.get(local, []) if at > child.end_byte),
                        default=None)
            found: set[Stacking] = set()
            for read in walk.reads.get(local, []):
                if read.start_byte > child.end_byte and (until is None or read.start_byte < until):
                    for outer in walk.place(read):
                        found.add(_through(outer, members, group))
            return found''')
p.write_text(t, encoding="utf-8")
