"""What the Coral Reef screen fills each coral's description marks with.

The screen reads a coral's text and replaces its marks for some corals only,
each guarded by the coral's index::

    this._DT1 = "" + h.string(CustomLists.CoralReef[s][0]),
    0 == s && (this._DT1 = y.replace(this._DT1, "{", "" + Math.round(Thingies("GrindTimeDaily", 0, 0)))),
    4 == s && (this._DT1 = y.replace(y.replace(this._DT1, "}", ...), "{", "" + 3 * Spelunk[13][4]))

so the record is each guarded coral's marks, each with the expression the
screen puts there, as the bundle writes it. ``Spelunk[13][i]`` is coral
``i``'s level.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The list the screen reads each coral's text from.
TEXTS = "CoralReef"


def _fills(guarded: Node, source: bytes) -> dict[str, str]:
    """Each ``replace(text, mark, expression)`` under one guard, by mark."""
    found: dict[str, str] = {}
    for one in matches(
        guarded,
        "(call_expression function: (member_expression property: (property_identifier) @call)"
        ' arguments: (arguments (_) (string) @mark (_) @value) (#eq? @call "replace"))',
    ):
        mark = literal(one["mark"], source)
        value = text_of(one["value"], source)
        found[str(mark)] = value[3:] if value.startswith('""+') else value
    return found


def read_coral_fills(root: Node, source: bytes) -> Record:
    """``{"fills": {"<coral index>": {"<mark>": "<expression>"}}}``.

    The chain is one comma sequence: the read of the coral's text, then each
    ``<index> == s && (...)`` that follows it, up to the first item of any
    other shape.

    Raises:
        FactNotFound: If no chain reads a coral's text and then fills it under
            index guards, or more than one does.
    """
    chains = []
    for one in matches(
        root,
        "(assignment_expression right: (binary_expression right: (call_expression arguments:"
        " (arguments (subscript_expression object: (subscript_expression object: (member_expression"
        f' property: (property_identifier) @list)))))) (#eq? @list "{TEXTS}")) @read',
    ):
        chain = one["read"].parent
        if chain is None or chain.type != "sequence_expression":
            continue
        items = chain.named_children
        fills: dict[str, dict[str, str]] = {}
        for item in items[items.index(one["read"]) + 1 :]:
            guard = item.child_by_field_name("left") if item.type == "binary_expression" else None
            at = guard.child_by_field_name("left") if guard is not None else None
            if (
                guard is None
                or text_of(item.child_by_field_name("operator") or item, source) != "&&"
                or guard.type != "binary_expression"
                or at is None
                or at.type != "number"
            ):
                break
            fills[text_of(at, source)] = _fills(item, source)
        if fills:
            chains.append(fills)
    if len(chains) != 1:
        raise FactNotFound(f"{len(chains)} chains read a coral's text and fill it by index, not one")
    return {"fills": chains[0]}


class CoralFillsRecord(Model):
    """The ``coral_fills`` record."""

    fills: dict[str, dict[str, str]]


CORAL_FILLS = Fact(
    name="coral_fills",
    at=WHOLE_FILE,
    about="what the Coral Reef screen fills each coral's description marks with",
    read=read_coral_fills,
    gives=CoralFillsRecord,
)
