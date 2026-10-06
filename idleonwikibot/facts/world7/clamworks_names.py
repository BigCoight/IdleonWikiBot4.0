"""The Clamworks upgrades' names, as the Clamworks screen draws them.

The names are in no list. The screen draws each upgrade's name from one
space-separated literal, split and indexed by the upgrade's position, in the
expression chain that draws the upgrade's cost::

    this._DT1 = "" + "PEARL_VALUE CLAM_COMRADES ... ANTI_INFLATION".split(" ")[0|this._DRI]

so the names are the literal split on its own separator, in the upgrades'
order (``Spelunky[27]``).
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The cost the screen draws in the same expression chain as the name.
COST = '"Clam_Cost"'


def _chain(node: Node, source: bytes) -> Node | None:
    """The nearest expression chain (``a, b, c``) around ``node`` that draws the cost.

    None where the nearest statement is reached first: a list drawn in another
    statement of the same block is another screen element.
    """
    at = node.parent
    while at is not None and at.type not in ("expression_statement", "statement_block"):
        if at.type == "sequence_expression" and COST in text_of(at, source):
            return at
        at = at.parent
    return None


def read_clamworks_names(root: Node, source: bytes) -> Record:
    """``{"names": [...]}``, by upgrade position.

    Raises:
        FactNotFound: If not exactly one indexed split literal is drawn in the
            expression chain that draws the upgrade's cost.
    """
    found = []
    for one in matches(
        root,
        "(subscript_expression object: (call_expression function: (member_expression"
        " object: (string) @names property: (property_identifier) @split)"
        ' arguments: (arguments (string) @by)) (#eq? @split "split")) @picked',
    ):
        if _chain(one["picked"], source) is not None:
            found.append((literal(one["names"], source), literal(one["by"], source)))
    if len(found) != 1:
        raise FactNotFound(f"the Clamworks screen draws {len(found)} split name lists beside {COST}, not one")
    names, by = found[0]
    if not isinstance(names, str) or not isinstance(by, str):
        raise FactNotFound("the Clamworks names are not a string split on a string")
    return {"names": names.split(by)}


class ClamworksNamesRecord(Model):
    """The ``clamworks_names`` record."""

    names: list[str]


CLAMWORKS_NAMES = Fact(
    name="clamworks_names",
    at=WHOLE_FILE,
    about="the Clamworks upgrades' names, as the Clamworks screen draws them",
    read=read_clamworks_names,
    gives=ClamworksNamesRecord,
)
