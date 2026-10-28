"""What the capture view knows about the code around a click.

Three answers, each made from the bundle rather than kept by hand:

- **The class a function belongs to.** The bundle names each of its classes
  as it defines them (``xb.__name__="scripts.DialogueDefinitions"``), so a
  function assigned as ``xb.make`` is ``scripts.DialogueDefinitions.make``:
  two different functions both called ``make`` are told apart.
- **The dispatch branch a click sits in.** Inside a ``_customBlock_``
  function the branch is found by :func:`core.logic.dispatch.scan`, the scan
  the rules are made by, so a fact captured there is declared on
  ``Branch(block, key)`` and needs no anchor.
- **The code a fact already reads.** Every fact is traced on the build once
  (:func:`facts.shapes.trace.trace`), and each span it marks is listed with
  the fact's name, for the view to tint.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.code_literals import branch_value, text_of
from idleonwikibot.core.extract.facts import FactNotFound, remembering
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.logic.dispatch import scan
from idleonwikibot.facts._core.registry import all_facts
from idleonwikibot.facts.shapes.trace import trace

#: Where the bundle names a class: ``xb.__name__="scripts.DialogueDefinitions"``.
#: Where the bundle names a class: ``xb.__name__="scripts.DialogueDefinitions"``.
NAMED = b'.__name__="'

#: The name's quoted value, after :data:`NAMED`.
VALUE = re.compile(rb'([^"]+)"')

#: The owner's name, read backwards from :data:`NAMED`.
OWNER = re.compile(rb"[A-Za-z0-9_$]+")

#: The prefix of a dispatch function's name.
BLOCK = "_customBlock_"


def class_names(source: bytes) -> dict[str, str]:
    """Each class variable of the bundle, by the name the bundle gives the class.

    Found by the literal ``.__name__="`` and read outwards from it: a pattern
    starting at every identifier of a forty-megabyte bundle takes minutes.
    """
    found: dict[str, str] = {}
    at = source.find(NAMED)
    while at != -1:
        start = at
        while start > 0 and OWNER.fullmatch(source[start - 1 : start]):
            start -= 1
        value = VALUE.match(source, at + len(NAMED))
        if value is not None and start < at:
            found[source[start:at].decode()] = value.group(1).decode("utf-8", "replace")
        at = source.find(NAMED, at + len(NAMED))
    return found


def qualified(owner: str, member: str, classes: dict[str, str]) -> str:
    """``member`` named by its class where the owner is one: ``scripts.ItemDefinitions.make``."""
    return f"{classes[owner]}.{member}" if owner in classes else member


@dataclass(frozen=True)
class Located:
    """The dispatch branch a click sits in."""

    block: str
    key: str
    #: The expression the branch returns, the body a fact on it reads.
    node: Node


def branch_at(function: Node, name: str, source: bytes, start: int, end: int) -> Located | None:
    """The branch of the dispatch function ``function`` holding ``start..end``.

    None where ``function`` is not a ``_customBlock_`` function, or no branch
    the scan takes holds the span, or the branch returns no value.
    """
    if BLOCK not in name:
        return None
    body = function.child_by_field_name("body")
    parameters = function.child_by_field_name("parameters")
    if body is None or parameters is None:
        return None
    definition = Definition(
        name="",
        owner="",
        body=body,
        parameters=tuple(text_of(one, source) for one in parameters.named_children),
        offset=body.start_byte,
    )
    holding = [
        one for one in scan(definition, source).taken
        if one.body.start_byte <= start and end <= one.body.end_byte
    ]
    if not holding:
        return None
    branch = min(holding, key=lambda one: one.body.end_byte - one.body.start_byte)
    try:
        node = branch_value(body, source, branch.key)
    except FactNotFound:
        return None
    return Located(name.split(BLOCK, 1)[1], branch.key, node)


def fact_marks(tree: Tree, source: bytes, definitions: list[Definition]) -> list[dict[str, Any]]:
    """Every span a fact reads on this build, with the fact's name."""
    found: list[dict[str, Any]] = []
    with remembering():
        for fact in all_facts():
            traced = trace(fact, tree, source, definitions)
            found.extend(
                {"start": mark.start, "end": mark.end, "fact": fact.name} for mark in traced.marks
            )
    return found


#: How the bundle reads a game attribute: ``a.engine.getGameAttribute("AnvilPAstats")``.
ATTRIBUTE = re.compile(r'[\w$]+\.engine\.getGameAttribute\("([^"]+)"\)')

#: A number cast around a read: ``c.asNumber(...)``.
CAST = re.compile(r"[\w$]+\.as(?:Number|String)\((.*)\)")


def shortened(read: str) -> str:
    """A chain's input as the game names it: ``AnvilPAstats[2]``, not the engine call."""
    text = ATTRIBUTE.sub(r"\1", read)
    cast = CAST.fullmatch(text)
    return cast.group(1) if cast else text


def summary(kind: str, record: Any, pieces: list[str]) -> str:
    """One line saying what an offer reads: ``Threshold chain: 26 steps, AnvilPAstats[2] to item``."""
    if kind == "chain" and isinstance(record, dict):
        steps = record.get("steps") or []
        values = {type(one.get("value")).__name__ for one in steps if isinstance(one, dict)}
        to = "text" if values == {"str"} else "number" if values <= {"int", "float"} else "value"
        return f"Threshold chain: {len(steps)} steps, {shortened(str(record.get('reads', '?')))} to {to}"
    if kind == "keyed" and isinstance(record, dict):
        return f"Equality chain: {len(record)} keys"
    if kind == "fills" and isinstance(record, dict):
        return f"Screen fills: {len(record)} keys"
    if kind != "pieces":
        return {"chain": "Threshold chain", "keyed": "Equality chain", "fills": "Screen fills"}.get(kind, kind)
    return f"Pieces: {len(pieces)} pattern{'s' if len(pieces) != 1 else ''}"


__all__ = ["Located", "branch_at", "class_names", "fact_marks", "qualified", "summary"]
