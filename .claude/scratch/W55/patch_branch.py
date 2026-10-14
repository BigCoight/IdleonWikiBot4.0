"""One-off patch: a list's pushes are named when they all run on the same paths."""
import pathlib

p = pathlib.Path("idleonwikibot/core/bonuses/stacking.py")
t = p.read_text(encoding="utf-8")


def sub(old: str, new: str) -> None:
    global t
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)


sub('''    """Each value pushed onto a ``DNSM`` list, by its span, named as the entry it
    becomes: the n-th push of a list is its entry n. A list pushed inside a
    choice is not named, since which entry a value becomes would be guessed."""''',
    '''    """Each value pushed onto a ``DNSM`` list, by its span, named as the entry it
    becomes: the n-th push of a list is its entry n. A list whose pushes do not
    all run on the same paths is not named, since which entry a value becomes
    would be guessed."""''')
sub('''        if any(_in_choice(one) for one in values):
            continue''', '''        if len({_branch(one) for one in values}) > 1:
            continue''')
sub('''def _in_choice(node: Node) -> bool:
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
    return False''', '''def _branch(node: Node) -> tuple[int, int] | None:
    """The span of the innermost part of the rule ``node`` runs in only on some
    paths (a branch of a test, the right side of ``&&`` / ``||``, a loop's
    body); None where it always runs."""
    while node.parent is not None and node.parent.type not in FUNCTIONS:
        parent = node.parent
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        if (parent.type in ("ternary_expression", "if_statement")
                and parent.child_by_field_name("condition") != node) \\
                or (operator is not None and operator.type in ("&&", "||")
                    and parent.child_by_field_name("right") == node) \\
                or parent.type in LOOPS:
            return (node.start_byte, node.end_byte)
        node = parent
    return None


def _in_choice(node: Node) -> bool:
    """Whether ``node`` runs only on some paths through the rule."""
    return _branch(node) is not None''')
p.write_text(t, encoding="utf-8")
