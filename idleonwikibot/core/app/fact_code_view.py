"""A fact on the code it reads: the function drawn, each matched span marked.

``/facts/code?fact=<name>&version=<build>`` reads the fact on that build, live
(:func:`facts.shapes.trace.trace`), and draws the function it reads as the
capture view does. A piece is outlined, a hole is filled and labelled with the
value it read, a threshold or key with the value it gives. Where the build
refuses, the refusal is printed and the nearest candidate is marked. A rules
fact's branches are outlined as formulas run as code. A reader written by hand
has each value marked where a shared helper read it, and its functions are
drawn one at a time, picked by ``&fn=<start byte>``.

A build is parsed once and kept (:func:`core.app.capture_view.loaded`), so the
first view of a build costs a parse and the next does not.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from tree_sitter import Tree

from idleonwikibot.core.app import capture_view
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT, load
from idleonwikibot.core.extract.facts import Fact, WholeFile, remembering
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.facts._core.registry import all_facts
from idleonwikibot.facts.shapes.trace import trace


def builds(archive: Archive, name: str, history_root: Path = HISTORY_ROOT) -> list[dict[str, str]]:
    """Every build holding a bundle, oldest first, as the picker lists it: its
    label, and ``read`` or ``refused`` where the history has read the fact there."""
    history = load(name, history_root)
    state = {} if history is None else {one.label: ("read" if one.value else "refused") for one in history.builds}
    return [
        {"label": one.label, "state": state.get(one.label, "")}
        for one in archive.in_build_order()
        if archive.has_bundle(one.sha256)
    ]


def default_build(listed: list[dict[str, str]]) -> str:
    """The newest build the fact reads on where the history says; else the newest."""
    read = [one["label"] for one in listed if one["state"] == "read"]
    return read[-1] if read else listed[-1]["label"]


def page_context(
    archive: Archive, query: dict[str, str], history_root: Path = HISTORY_ROOT
) -> dict[str, Any]:
    """What the page draws; ``error`` is set where the fact or build is unknown."""
    name = query.get("fact", "")
    context: dict[str, Any] = {"name": name, "error": None, "label": "", "builds": []}
    fact = next((one for one in all_facts() if one.name == name), None)
    if fact is None:
        context["error"] = f"no fact is declared as {name!r}"
        return context
    listed = builds(archive, name, history_root)
    if not listed:
        context["error"] = "the archive holds no bundle"
        return context
    label = query.get("version") or default_build(listed)
    context.update(builds=listed, label=label, about=fact.about)
    try:
        bundle = capture_view.loaded(archive, label)
    except KeyError as error:
        context["error"] = str(error).strip("\"'")
        return context
    picked = query.get("fn", "")
    with remembering():
        context.update(drawn(
            fact, bundle.tree, bundle.source,
            None if isinstance(fact.at, WholeFile) else bundle.definitions,
            int(picked) if picked.isdigit() else None,
        ))
    return context


def drawn(
    fact: Fact[Any], tree: Tree, source: bytes, definitions: list[Definition] | None, at: int | None = None
) -> dict[str, Any]:
    """``fact`` read on ``tree``, and its function drawn -- the one starting at
    ``at`` where its marks lie in several -- as the page's context."""
    found = trace(fact, tree, source, definitions, at)
    shown: dict[str, Any] = {
        "how": found.how, "refused": found.refused, "reader": found.reader, "html": "", "nodes": [],
        "functions": [
            {"start": one.start, "name": one.name, "marks": one.marks} for one in found.functions
        ],
        "picked": found.body.start if found.body is not None else None,
        "value_count": found.values, "unplaced": list(found.unplaced),
    }
    if found.body is not None:
        shown["html"], shown["nodes"] = capture_view.drawn_html(found.body)
    return {**shown, **_marked(shown["nodes"], found.marks)}


def _marked(nodes: list[dict[str, Any]], marks: tuple[Any, ...]) -> dict[str, Any]:
    """Each mark as the index of the drawn node it spans exactly; a mark with
    no such node is listed apart, so none is silently dropped."""
    index: dict[tuple[int, int], int] = {}
    for at, node in enumerate(nodes):
        # The first of equal spans is the innermost.
        index.setdefault((node["start"], node["end"]), at)
    placed: list[dict[str, Any]] = []
    undrawn: list[dict[str, Any]] = []
    for mark in marks:
        shown = {
            "n": index.get((mark.start, mark.end)), "label": mark.label, "kind": mark.kind,
            "start": mark.start, "end": mark.end,
        }
        (undrawn if shown["n"] is None else placed).append(shown)
    return {"marks": placed, "undrawn": undrawn}
