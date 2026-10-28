"""The capture view: click the game's code, name what it holds, save a fact.

A body is opened three ways: a rule (``RunCodeOfType.Costs2TypeAnvilPA``), a
handler (``ActorEvents_38._event_InvItem5custom``), or any function holding a
string literal (``/code?find=Gift``) -- the last for code in neither list.
It is drawn from its canonical tree (:mod:`core.logic.canonical`), every node a
span carrying its place in the bundle, so a click names one node exactly. The
rule pages' own text is not touched.

**The largest structure around a click is offered first**: a threshold chain,
an equality chain or a screen's fills before the clicked pieces themselves, each
with a line saying what it reads. A click inside a dispatch branch is declared
on that branch (:mod:`.captured`), so no anchor is needed. Code a fact already
reads is listed for the page to tint.

**The bundle is parsed once per build and kept** for the app's life, one build
at a time: a parse is 7 to 9 seconds and a click must not cost one. Every
answer is computed on that build -- the newest unless the page names another
-- and a save writes into this checkout (:mod:`facts.shapes.writer`).
"""

from __future__ import annotations

import html
from dataclasses import asdict, dataclass
from functools import cached_property
from pathlib import Path
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.app import captured, preparing
from idleonwikibot.core.extract.code_literals import branch_value
from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.facts import (
    FactNotFound,
    block_body,
    read_facts,
    remembering,
)
from idleonwikibot.core.extract.locate import Definition, find_definitions, parse
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.core.logic.canonical_render import drawn
from idleonwikibot.core.logic.handlers import find_handlers
from idleonwikibot.core.logic.report import RENAME
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.facts._core.registry import all_facts
from idleonwikibot.facts.shapes.anchors import Literal, occurrences, scope_of
from idleonwikibot.facts.shapes.branches import Keyed
from idleonwikibot.facts.shapes.chain import Chain
from idleonwikibot.facts.shapes.offer import Offer, Where, body_tree, offers
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.writer import Capture, SaveRefused, write
from idleonwikibot.repos._core.places import areas

#: The most functions holding a string listed for choosing between.
LISTED = 200


class Loaded:
    """One build's bundle, parsed, and what finding a body in it needs."""

    def __init__(self, label: str, source: bytes, tree: Tree) -> None:
        self.label = label
        self.source = source
        self.tree = tree

    @cached_property
    def definitions(self) -> list[Definition]:
        """Every function definition: four seconds a time, so once."""
        return find_definitions(self.tree)

    @cached_property
    def handlers(self) -> dict[str, Node]:
        """Every handler's body by name: ten seconds a time, so once."""
        return {one.name: one.body for one in find_handlers(self.tree, self.source, set())}

    @cached_property
    def shaped_records(self) -> dict[str, Any]:
        """Every shaped fact's record on this build: read once, compared on every offer."""
        shaped = tuple(fact for fact in all_facts() if isinstance(fact.read, (Pieces, Chain, Keyed)))
        records, _refused = read_facts(self.tree, self.source, shaped)
        return dict(records)

    @cached_property
    def classes(self) -> dict[str, str]:
        """Each class variable by the name the bundle gives the class."""
        return captured.class_names(self.source)

    @cached_property
    def handler_names(self) -> dict[tuple[int, int], str]:
        """Each handler's name by the span of the function holding its body."""
        return {
            (one.parent.start_byte, one.parent.end_byte): name
            for name, one in self.handlers.items()
            if one.parent is not None
        }


def loaded(archive: Archive, label: str) -> Loaded:
    """``label``'s bundle, parsed once and kept until another build is asked for.

    Parsed in the background with its definitions and handlers found, which
    takes tens of seconds; until then this raises :class:`preparing.Preparing`.
    """

    def make() -> Loaded:
        preparing.step("Reading the bundle")
        source = archive.read_bundle(archive.by_label(label).entry.sha256)
        if is_early(source):
            source = normalise(source)
        preparing.step("Parsing it")
        found = Loaded(label, source, parse(source))
        # The two slow walks, made here rather than in the request that first
        # reads them.
        preparing.step("Finding its functions")
        _ = found.definitions
        preparing.step("Finding its handlers")
        _ = found.handlers
        return found

    return preparing.ready(
        "bundle", (str(archive.root), label), f"Reading and parsing the bundle of {label}", make,
        holds=True, expected=30.0,
    )


def newest(archive: Archive) -> str:
    """The newest build the archive holds a bundle for."""
    held = [one.label for one in archive.in_build_order() if archive.has_bundle(one.sha256)]
    if not held:
        raise FileNotFoundError("the archive holds no bundle")
    return held[-1]


@dataclass(frozen=True)
class Body:
    """A body opened in the view."""

    #: How the page names it: ``rule=...``, ``handler=...`` or ``find=...&at=n``.
    title: str
    node: Node
    #: ``(block, key)`` for a rule that is one branch of a dispatch function.
    branch: tuple[str, str] | None = None
    #: The function, for a rule that is a whole function.
    block: str | None = None


def rule_body(load: Loaded, name: str) -> Body:
    """A rule, ``Function.Key``, as the code it returns.

    ``Function.Function`` is the whole function, which has no branch to name:
    the body is the function's own.

    Raises:
        KeyError: If the build has no such rule.
    """
    function, _, key = name.partition(".")
    raw = {shown: raw for raw, shown in RENAME.items()}.get(function, function)
    body = block_body(load.tree, load.source, raw, load.definitions)
    if body is None or not key:
        raise KeyError(f"{load.label} has no rule {name!r}")
    try:
        return Body(f"rule {name}", branch_value(body, load.source, key), (raw, key))
    except FactNotFound as error:
        if key == function:
            return Body(f"rule {name}", body, block=raw)
        raise KeyError(f"{name}: {error}") from error


def handler_body(load: Loaded, name: str) -> Body:
    """A handler, ``Behaviour.event``.

    Raises:
        KeyError: If the build has no such handler.
    """
    if name not in load.handlers:
        raise KeyError(f"{load.label} has no handler {name!r}")
    return Body(f"handler {name}", load.handlers[name])


def found_bodies(load: Loaded, text: str) -> list[Node]:
    """Every function holding the string literal ``text``, each once."""
    root = load.tree.root_node
    scopes = {}
    for one in occurrences(root, load.source, Literal(text)):
        scope = scope_of(one, root)
        scopes[(scope.start_byte, scope.end_byte)] = scope
    return [scopes[key] for key in sorted(scopes)]


def function_name(load: Loaded, node: Node) -> str:
    """What the bundle calls the function ``node``: its handler name, the
    ``_customBlock_`` or event it is assigned to -- named by its class where it
    has one, ``scripts.ItemDefinitions.make`` -- or the variable holding it;
    empty for an anonymous one."""
    handler = load.handler_names.get((node.start_byte, node.end_byte))
    if handler is not None:
        return handler
    parent = node.parent
    while parent is not None and parent.type == "parenthesized_expression":
        parent = parent.parent
    if parent is None:
        return ""
    if parent.type == "assignment_expression":
        left = parent.child_by_field_name("left")
        member = left.child_by_field_name("property") if left is not None and left.type == "member_expression" else left
        if member is None:
            return ""
        assigned = load.source[member.start_byte : member.end_byte].decode("utf-8", "replace")
        owner = left.child_by_field_name("object") if left is not None and left.type == "member_expression" else None
        if owner is not None and owner.type == "identifier":
            return captured.qualified(load.source[owner.start_byte : owner.end_byte].decode(), assigned, load.classes)
        return assigned
    if parent.type == "pair":
        key = parent.child_by_field_name("key")
        return load.source[key.start_byte : key.end_byte].decode("utf-8", "replace") if key else ""
    if parent.type == "variable_declarator":
        name = parent.child_by_field_name("name")
        return load.source[name.start_byte : name.end_byte].decode("utf-8", "replace") if name else ""
    return ""


def opened(load: Loaded, query: dict[str, str]) -> Body:
    """The body a page's query names.

    Raises:
        KeyError: If it names nothing this build has.
    """
    if query.get("rule"):
        return rule_body(load, query["rule"])
    if query.get("handler"):
        return handler_body(load, query["handler"])
    if query.get("find"):
        bodies = found_bodies(load, query["find"])
        at = int(query.get("at") or 0)
        if not 0 <= at < len(bodies):
            raise KeyError(f"{query['find']!r} is in {len(bodies)} functions; there is no {at}")
        return Body(f'"{query["find"]}" in function {at + 1} of {len(bodies)}', bodies[at])
    raise KeyError("name a rule, a handler, or a string to find")


def drawn_html(tree: Canon) -> tuple[str, list[dict[str, Any]]]:
    """The body as HTML, every node a ``<span data-n>``, and the node table."""
    picture = drawn(tree)
    nodes = [
        {"kind": node.kind, "label": node.label[:80], "start": node.start, "end": node.end}
        for _start, _end, node in picture.spans
    ]
    opens: dict[int, list[int]] = {}
    closes: dict[int, int] = {}
    for index, (start, end, _node) in enumerate(picture.spans):
        if start == end:
            continue
        opens.setdefault(start, []).append(index)
        closes[end] = closes.get(end, 0) + 1
    parts: list[str] = []
    for at, char in enumerate(picture.text + "\0"):
        parts.append("</span>" * closes.get(at, 0))
        # Outer spans open first: a later span in the list encloses an earlier one.
        for index in sorted(opens.get(at, []), key=lambda one: -one):
            parts.append(f'<span data-n="{index}">')
        if at < len(picture.text):
            parts.append(html.escape(char))
    return "".join(parts), nodes


def page_context(archive: Archive, query: dict[str, str]) -> dict[str, Any]:
    """What the capture page draws: the body, its node table, and how it was found."""
    label = query.get("version") or newest(archive)
    load = loaded(archive, label)
    context: dict[str, Any] = {"label": label, "query": query, "error": None, "found": []}
    if query.get("find"):
        every = found_bodies(load, query["find"])
        context["found"] = [
            {
                "at": at,
                "start": one.start_byte,
                "length": one.end_byte - one.start_byte,
                "name": function_name(load, one),
            }
            for at, one in enumerate(every[:LISTED])
        ]
        context["found_total"] = len(every)
    try:
        body = opened(load, query)
    except KeyError as error:
        context["error"] = str(error).strip("'\"")
        return context
    with remembering():
        tree = body_tree(body.node, load.source)
    context["title"] = body.title
    context["html"], context["nodes"] = drawn_html(tree)
    return context


def marks_payload(archive: Archive, version: str | None) -> list[dict[str, Any]]:
    """Every span a fact reads on the build, with the fact's name: the code to tint.

    Every fact is traced once per build, in the background.
    """
    label = version or newest(archive)
    load = loaded(archive, label)
    return preparing.ready(
        "fact-marks", (str(archive.root), label), f"Finding the code the facts read on {label}",
        lambda: captured.fact_marks(load.tree, load.source, load.definitions),
        expected=120.0,
    )


def offer_payload(archive: Archive, payload: dict[str, Any]) -> dict[str, Any]:
    """The shapes offered for the node a page selected, each previewed."""
    label, body, found = _offered(archive, payload)
    return {
        "label": label,
        "offers": [
            {**asdict(one), "summary": captured.summary(one.kind, one.record, one.pieces)}
            for one in found
        ],
        "existing": _existing(loaded(archive, label), found),
        "branch": list(body.branch) if body.branch else None,
        "block": body.block,
        "located": body.branch is not None or body.block is not None,
    }


def _offered(archive: Archive, payload: dict[str, Any]) -> tuple[str, Body, list[Offer]]:
    """The build, the body and the offers a page's selection and choices give."""
    query = {key: str(value) for key, value in payload.get("query", {}).items()}
    label = query.get("version") or newest(archive)
    load = loaded(archive, label)
    pieces = [(int(start), int(end)) for start, end in payload["pieces"]]
    body = _in_branch(load, opened(load, query), pieces)
    with remembering():
        tree = body_tree(body.node, load.source)
        selected = [_selected(tree, start, end) for start, end in pieces]
        where = Where(load.tree.root_node, body.node, body.branch, body.block)
        found = offers(selected, tree, where, load.source, payload.get("chosen"))
    # The largest structure first: the pieces are the fallback.
    return label, body, sorted(found, key=lambda one: one.kind == "pieces")


def _in_branch(load: Loaded, body: Body, pieces: list[tuple[int, int]]) -> Body:
    """The dispatch branch every piece sits in, as the body; else ``body`` as it is."""
    if body.branch is not None or body.block is not None or not pieces:
        return body
    start, end = min(one[0] for one in pieces), max(one[1] for one in pieces)
    located = captured.branch_at(body.node, function_name(load, body.node), load.source, start, end)
    if located is None or not (located.node.start_byte <= start and end <= located.node.end_byte):
        return body
    return Body(f"rule {located.block}.{located.key}", located.node, (located.block, located.key))


def _selected(tree: Canon, start: int, end: int) -> Canon:
    """The node of ``tree`` spanning exactly ``start..end``, innermost first.

    Raises:
        KeyError: If no node spans it.
    """
    for node in sorted(tree.walk(), key=lambda one: one.end - one.start):
        if node.start == start and node.end == end:
            return node
    raise KeyError(f"no node spans bytes {start}..{end}")


def _existing(load: Loaded, found: list[Any]) -> list[dict[str, Any]]:
    """Shaped facts whose record holds every value an offer reads: the code
    already has a reader, and the view says so beside the preview."""
    values = [_leaves(one.record) for one in found if one.record is not None]
    if not values:
        return []
    records = load.shaped_records
    return [
        {"name": name, "record": record}
        for name, record in records.items()
        if any(one and one <= _leaves(record) for one in values)
    ]


def _leaves(record: Any) -> set[str]:
    """Every scalar a record holds, as text: what two records share whatever
    their keys are called."""
    if isinstance(record, dict):
        return set().union(*(_leaves(one) for one in record.values())) if record else set()
    if isinstance(record, list):
        return set().union(*(_leaves(one) for one in record)) if record else set()
    return {repr(record)}


def save_payload(archive: Archive, payload: dict[str, Any], root: Path) -> dict[str, Any]:
    """Read the chosen shape again and write it as a declaration and a test under
    ``root``.

    A refusal is an answer: it comes back with its reasons, nothing written.
    """
    label, body, found = _offered(archive, payload)
    chosen = [one for one in found if one.kind == payload.get("kind")]
    if not chosen:
        return {"saved": [], "refused": f"no {payload.get('kind')} shape is offered for that code"}
    offer = chosen[0]
    capture = Capture(
        name=str(payload.get("name") or ""),
        system=str(payload.get("system") or ""),
        about=str(payload.get("about") or ""),
        kind=offer.kind,
        anchor=offer.anchor,
        pieces=offer.pieces,
        holes=offer.holes,
        record=offer.record,
        matched=offer.matched,
        branch=body.branch if offer.anchor is None else None,
        block=body.block if offer.anchor is None else None,
        anchor_name=offer.anchor_name,
        holds=offer.holds,
        label=label,
    )
    try:
        written = write(capture, root, {fact.name for fact in all_facts()})
    except SaveRefused as error:
        return {"saved": [], "refused": str(error)}
    return {"saved": [one.relative_to(root).as_posix() for one in written], "refused": None}


def systems(root: Path) -> list[str]:
    """The places a fact may be saved at, as ``places.toml`` lists them: ``Sneaking``,
    ``The Caverns / The Bell``."""
    return [
        name for area in areas() for system, subsystems in area.systems.items()
        for name in (system, *(f"{system} / {sub}" for sub in subsystems))
    ]
