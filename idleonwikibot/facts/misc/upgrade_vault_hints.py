"""The Upgrade Vault's hints: the line the screen writes under an upgrade when it is tapped.

The hints are in no list. The screen sets ``this._DT1`` to ``"none"``, tests
the tapped upgrade's row of ``UpgradeVault`` (``this._GenINFO[166]``, set to the
row it draws: ``n + this._GenINFO[160]``) in a run of conditionals, each arm
setting ``this._DT1`` to a hint, and draws ``this._DT1`` when it is not
``"none"``::

    this._DT1 = "none", ..., 1 == this._GenINFO[166] && (this._DT1 = "These_talent_points..."),
    6 == this._GenINFO[166] ? this._DT1 = "..." : 10 == this._GenINFO[166] && (...), ...

- **An arm may test several rows** (``14 == X || 20 == X || 27 == X``): each
  gets the arm's hint.
- **An arm may test the player's class** inside: that row has one hint per
  class, in the order the arm tests them (Beginner, Warrior, Archer, Mage).
- **An arm giving** ``"filler"`` gives no hint.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The first arm's hint: the run of arms is the expression holding it.
FIRST_HINT = "These_talent_points_are_just_for_the_1st_Tab."

#: The screen's slot for the tapped row, and the one for the text it draws.
TAPPED, TEXT = "this._GenINFO[166]", "this._DT1"

#: What an arm gives where the row has no hint.
NO_HINT = "filler"


def read_upgrade_vault_hints(root: Node, source: bytes) -> Record:
    """Each row's hints, by its row of ``UpgradeVault``.

    Raises:
        FactNotFound: If the first hint is not in one place, its run of arms
            cannot be found, or two arms test one row.
    """
    found = strings_equal_to(root, FIRST_HINT)
    if len(found) != 1:
        raise FactNotFound(f"{FIRST_HINT!r} is in {len(found)} places, not one")
    run = found[0]
    while run.parent is not None and run.type != "sequence_expression":
        run = run.parent
    while run.parent is not None and run.parent.type == "sequence_expression":
        run = run.parent
    if run.type != "sequence_expression":
        raise FactNotFound(f"{FIRST_HINT!r} is in no run of arms")
    hints: dict[str, list[str]] = {}
    for rows, texts in _arms(run, source):
        for row in rows:
            if str(row) in hints:
                raise FactNotFound(f"two arms test row {row}")
            if texts != [NO_HINT]:
                hints[str(row)] = texts
    if not hints:
        raise FactNotFound(f"the run of arms around {FIRST_HINT!r} gives no hint")
    return {"hints": hints}


def _arms(node: Node, source: bytes) -> list[tuple[list[int], list[str]]]:
    """The arms under ``node``: the rows each tests, and the hints it gives."""
    node = unwrapped(node)
    if node.type == "sequence_expression":
        return [arm for child in node.named_children for arm in _arms(child, source)]
    rest = None
    if node.type == "ternary_expression":
        test, consequence = _field(node, "condition"), _field(node, "consequence")
        rest = _field(node, "alternative")
    elif node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "&&":
        test, consequence = _field(node, "left"), _field(node, "right")
    else:
        return []
    rows = _rows(test, source)
    arms = [(rows, _texts(consequence, source))] if rows else []
    return arms + (_arms(rest, source) if rest is not None else [])


def _rows(test: Node, source: bytes) -> list[int]:
    """The rows a test compares the tapped row with, or none where it tests something else."""
    test = unwrapped(test)
    if test.type != "binary_expression":
        return []
    operator = text_of(_field(test, "operator"), source)
    left, right = _field(test, "left"), _field(test, "right")
    if operator == "||":
        both = _rows(left, source), _rows(right, source)
        return both[0] + both[1] if all(both) else []
    if operator in ("==", "===") and text_of(right, source) == TAPPED and left.type == "number":
        return [int(literal(left, source))]
    return []


def _texts(consequence: Node, source: bytes) -> list[str]:
    """Every hint an arm sets, in the code's order.

    Raises:
        FactNotFound: If the arm sets its text to anything but a literal.
    """
    texts = []
    stack = [consequence]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression" and text_of(_field(node, "left"), source) == TEXT:
            texts.append(str(literal(_field(node, "right"), source)))
            continue
        stack.extend(reversed(node.named_children))
    if not texts:
        raise FactNotFound(f"an arm sets no hint: `{text_of(consequence, source)[:80]}`")
    return texts


def _field(node: Node, name: str) -> Node:
    """A node's child by its field name.

    Raises:
        FactNotFound: If the node has no such child.
    """
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class UpgradeVaultHintsRecord(Model):
    """The ``upgrade_vault_hints`` record: each row's hints, keyed by its row as text."""

    hints: dict[str, list[str]]


#: The Upgrade Vault screen's hint under a tapped upgrade.
UPGRADE_VAULT_HINTS = Fact(
    name="upgrade_vault_hints",
    at=WHOLE_FILE,
    about="the Upgrade Vault's hints, the line its screen writes under a tapped upgrade",
    read=read_upgrade_vault_hints,
    gives=UpgradeVaultHintsRecord,
)
