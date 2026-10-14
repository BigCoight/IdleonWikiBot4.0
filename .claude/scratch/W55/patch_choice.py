"""One-off patch: a conditional write does not end the value before it."""
import pathlib

p = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = p.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


sub('''def _in_choice(node: Node) -> bool:
    """Whether ``node`` runs only on one branch of a test."""
    parent = node.parent
    while parent is not None and parent.type not in STOPS:
        if parent.type in ("ternary_expression", "if_statement"):
            return True
        parent = parent.parent
    return False''', '''#: What a rule's own code runs inside: past it, nothing is conditional.
FUNCTIONS = ("function_expression", "function_declaration", "program")
#: Statements whose body may run any number of times, or none.
LOOPS = ("for_statement", "for_in_statement", "while_statement", "do_statement")


def _in_choice(node: Node) -> bool:
    """Whether ``node`` runs only on some paths through the rule: a branch of a
    test, the right side of ``&&`` / ``||``, or a loop's body."""
    while node.parent is not None and node.parent.type not in FUNCTIONS:
        parent = node.parent
        if parent.type in ("ternary_expression", "if_statement") \\
                and parent.child_by_field_name("condition") != node:
            return True
        if parent.type == "binary_expression" and parent.child_by_field_name("right") == node \\
                and parent.child_by_field_name("operator") is not None \\
                and parent.child_by_field_name("operator").type in ("&&", "||"):  # type: ignore[union-attr]
            return True
        if parent.type in LOOPS:
            return True
        node = parent
    return False''')
sub('''def _write_index(root: Node, source: bytes, names: _Names) -> dict[str, list[int]]:
    """Where each local, field or entry is assigned a new value, by its name:
    a read after the assignment ends reads the new value."""''', '''def _write_index(root: Node, source: bytes, names: _Names) -> dict[str, list[int]]:
    """Where each local, field or entry is always assigned a new value, by its
    name: a read after the assignment ends reads the new value. A write on some
    paths only (``bun_u && (t.h.X = i)``) leaves the old value read past it."""''')
sub('''        if target is not None:
            found.setdefault(_name(target, source, names), []).append(node.end_byte)''', '''        if target is not None and not _in_choice(node):
            found.setdefault(_name(target, source, names), []).append(node.end_byte)''')
p.write_text(t, encoding="utf-8")
