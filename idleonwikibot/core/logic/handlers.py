"""The game's handlers that read its tables, rendered beside the rules.

A rule computes an answer; a handler does something -- draws a screen, runs a
purchase, sets a scene up. Decision 257 keeps handlers out of the rule corpus,
and they stay out: they are their own record set (``_handlers.json``), their
own pages and their own page in the app, and nothing that reads the rules sees
them. They are rendered because the game reads most of its tables here: on
1.22, 431 of the 650 (section, column) pairs it reads are read only outside the
rules.

**The set is every body that reads ``CustomLists`` and is not a rule**:
``_event_*`` and ``_customEvent_*`` handlers, ``init`` (a behaviour's setup
code, where the Lab's Chip Repository rotation is drawn), and a
``_customBlock_*`` that returns nothing and holds no string chain the corpus
already renders.

**A body is named by its behaviour class**, ``ActorEvents_548.init``. A handler's
own name repeats -- ``_event_Updating`` is written 37 times -- and the class the
bundle names with ``__name__`` tells every one apart.

**Each carries the table columns it reads**, as ``Section[column]`` with a
computed index written ``*``: ``TaskShopDesc[*][*][5]``. A read through a field
set from the table in straight-line code counts as the table's --
``this._DummyList = CustomLists.TaskShopDesc[shop][t]`` then
``this._DummyList[5]`` -- while the text keeps the field, which outlives the
line and other code reads.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.locate import (
    find_definitions,
    find_module_aliases,
    find_property_definitions,
)
from idleonwikibot.core.extract.nodes import every_node
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.core.logic.dispatch import HANDLER, MARKER, returns_a_value
from idleonwikibot.core.logic.report import RENAME, Decipherer
from idleonwikibot.core.logic.simplify import rename_hoists, simplify_counted
from idleonwikibot.core.store import generated_files

#: Written beside ``_rules.json``, and read by the app's handler page.
HANDLERS_FILE = "_handlers.json"

#: The setup a behaviour runs once, when its actor is created.
SETUP = "init"

#: How the bundle reaches the shipped tables. A body without it reads none.
TABLES = b'getGameAttribute("CustomLists")'

#: What a drawing handler does with its first parameter, the engine's drawing
#: context. A parameter used this way is that context, and is printed as
#: `graphics`: `e.alpha = 0.5` says nothing, and a bare `alpha` less.
DRAWING = frozenset(
    {
        "drawString", "setFont", "font", "alpha", "fillRect", "drawRect",
        "fillCircle", "drawCircle", "drawLine", "fillColor", "strokeColor",
        "strokeSize", "translateToScreen", "translateToActor", "drawImage",
        "fillRoundRect", "drawRoundRect", "moveTo", "lineTo",
    }
)

#: What the drawing context is printed as.
GRAPHICS = "graphics"


def reads_tables(code: bytes) -> bool:
    """Whether a body's code reads the game's tables."""
    return TABLES in code


@dataclass(frozen=True)
class Handler:
    """One body the game runs for what it does, found in the bundle."""

    #: The behaviour class it is written in, without the `scripts.` prefix.
    behaviour: str
    #: Its own name: `init`, `_event_KILL`, `_customBlock_MonsterKill`.
    event: str
    body: Node
    parameters: tuple[str, ...]

    @property
    def name(self) -> str:
        return f"{self.behaviour}.{self.event}"


@dataclass(frozen=True, slots=True)
class HandlerRecord:
    """One handler, rendered, with what it reads."""

    formula: str
    calls: list[str] = field(default_factory=list)
    state: list[str] = field(default_factory=list)
    #: The table columns it reads, as `Section[column]`.
    tables: list[str] = field(default_factory=list)
    params: list[str] = field(default_factory=list)

    def to_json(self) -> dict[str, Any]:
        return {
            "formula": self.formula,
            "calls": self.calls,
            "state": self.state,
            "tables": self.tables,
            "params": self.params,
        }

    @classmethod
    def from_json(cls, payload: dict[str, Any]) -> HandlerRecord:
        return cls(
            formula=str(payload["formula"]),
            calls=list(payload.get("calls", [])),
            state=list(payload.get("state", [])),
            tables=list(payload.get("tables", [])),
            params=list(payload.get("params", [])),
        )


def find_handlers(tree: Tree, source: bytes, ruled: set[str], wanted: Callable[[bytes], bool] = reads_tables) -> list[Handler]:
    """Every body that reads the game's tables and is not a rule, by name.

    Args:
        tree: The bundle's parse.
        source: The bundle's bytes.
        ruled: The block names the rule corpus renders, without the
            `_customBlock_` marker; those stay rules.
        wanted: Whether a body's code is one to find; those that read the tables by default.
    """
    aliases = find_module_aliases(tree)
    found: list[Handler] = []
    for definition in find_property_definitions(tree):
        if not (definition.name.startswith(HANDLER) or definition.name == SETUP):
            continue
        if not wanted(source[definition.body.start_byte : definition.body.end_byte]):
            continue
        behaviour = _behaviour(definition.body, aliases, source)
        found.append(
            Handler(behaviour, definition.name, definition.body, definition.parameters)
        )
    for definition in find_definitions(tree):
        name = definition.name.removeprefix(MARKER)
        if name == definition.name or name in ruled:
            continue
        if returns_a_value(definition.body) or not wanted(source[definition.body.start_byte : definition.body.end_byte]):
            continue
        behaviour = aliases.get(definition.owner, definition.owner).removeprefix("scripts.")
        found.append(
            Handler(behaviour, definition.name, definition.body, definition.parameters)
        )
    return _distinct(sorted(found, key=lambda one: (one.name, one.body.start_byte)))


def ruled_blocks(decipherer: Decipherer) -> set[str]:
    """The block names the rule corpus renders, as the bundle spells them."""
    renamed = {shown: raw for raw, shown in RENAME.items()}
    return {renamed.get(name, name) for name in decipherer.functions}


def _behaviour(body: Node, aliases: dict[str, str], source: bytes) -> str:
    """The class whose prototype holds this property, by the name the bundle gives it.

    ``Oq.prototype = E(ua.prototype, { _event_Updating: function ... })`` with
    ``Oq.__name__ = "scripts.ActorEvents_198"``. Unresolved, the minified
    identifier is kept, which says plainly that it is one.
    """
    current: Node | None = body
    while current is not None and current.type != "assignment_expression":
        current = current.parent
    if current is None:
        return "?"
    left = current.child_by_field_name("left")
    if left is None or left.type != "member_expression":
        return "?"
    owner = left.child_by_field_name("object")
    if owner is None or owner.type != "identifier":
        return "?"
    name = source[owner.start_byte : owner.end_byte].decode("utf-8", "replace")
    return aliases.get(name, name).removeprefix("scripts.")


def _distinct(handlers: list[Handler]) -> list[Handler]:
    """Numbered where a class writes one name twice, which keeps both bodies."""
    seen: dict[str, int] = {}
    out = []
    for one in handlers:
        seen[one.name] = seen.get(one.name, 0) + 1
        if seen[one.name] > 1:
            one = Handler(one.behaviour, f"{one.event}#{seen[one.name]}", one.body, one.parameters)
        out.append(one)
    return out


def decipher_handler(decipherer: Decipherer, handler: Handler) -> HandlerRecord:
    """One handler through the rule renderer, with the tables it reads."""
    source = decipherer.source
    inputs = {}
    context = drawing_context(handler, source)
    if context is not None:
        inputs[context] = GRAPHICS
    rewritten = decipherer.rewriter.rewrite(handler.body, inputs)
    simplified, _spans = simplify_counted(rewritten.text)
    return HandlerRecord(
        formula=rename_hoists(decipherer.annotator.annotate(simplified)),
        calls=sorted(rewritten.calls),
        state=sorted(rewritten.state),
        tables=tables_read(handler.body, source),
        params=[inputs.get(one, one) for one in handler.parameters],
    )


#: What one process rendering handlers peaks at: its own decipherer of the bundle.
PER_WORKER = 3_000 * 2**20

#: Fewer handlers than this are rendered here: a worker's decipherer costs 20 s to build.
FEW = 40


def records_of_handlers(decipherer: Decipherer, workers: int | None = None) -> dict[str, HandlerRecord]:
    """Every handler in one bundle that reads the game's tables, rendered.

    Each handler is rendered on its own, so they are shared among processes,
    every ``count``-th to one; each worker builds a decipherer of its own.

    Args:
        workers: Processes rendering at once; ``1`` renders every one here,
            ``None`` as many as cores and memory allow.
    """
    found = find_handlers(decipherer.tree, decipherer.source, ruled_blocks(decipherer))
    count = 1 if len(found) < FEW else worker_count(PER_WORKER, len(found), workers)
    if count == 1:
        return {one.name: decipher_handler(decipherer, one) for one in found}
    names = [one.name for one in found]
    rendered: dict[str, HandlerRecord] = {}
    with ProcessPoolExecutor(count - 1) as pool:
        jobs = [
            pool.submit(
                _render_share,
                decipherer.version,
                decipherer.source,
                decipherer.sections_root,
                decipherer.with_proposals,
                names[at::count],
            )
            for at in range(1, count)
        ]
        for one in found[::count]:
            rendered[one.name] = decipher_handler(decipherer, one)
        for job in jobs:
            rendered.update(job.result())
    return {name: rendered[name] for name in names}


def _render_share(
    version: str, source: bytes, sections_root: Path | None, with_proposals: bool, names: list[str]
) -> dict[str, HandlerRecord]:
    """Render the handlers named, on a decipherer of this process's own. Run in a worker."""
    decipherer = Decipherer(version, source, sections_root=sections_root, with_proposals=with_proposals)
    wanted = set(names)
    found = find_handlers(decipherer.tree, decipherer.source, ruled_blocks(decipherer))
    return {one.name: decipher_handler(decipherer, one) for one in found if one.name in wanted}


def drawing_context(handler: Handler, source: bytes) -> str | None:
    """The parameter that is the engine's drawing context, if the handler draws."""
    if not handler.parameters:
        return None
    first = handler.parameters[0]
    for node in every_node(handler.body):
        if node.type != "member_expression":
            continue
        owner = node.child_by_field_name("object")
        prop = node.child_by_field_name("property")
        if owner is None or prop is None or owner.type != "identifier":
            continue
        if nodes.text(owner, source) == first and nodes.text(prop, source) in DRAWING:
            return first
    return None


def tables_read(body: Node, source: bytes) -> list[str]:
    """Every table column this body reads, directly or through a field set from it."""
    reads: set[str] = set()
    aliases: list[tuple[str, int, str, list[str]]] = []
    for node in every_node(body):
        section = _section(node, source)
        if section is None:
            continue
        top, indexes = _indexes(node, source)
        reads.add(_spelled(section, indexes))
        alias = _alias_of(top, source)
        if alias is not None:
            aliases.append((alias, top.end_byte, section, indexes))
    for alias, start, section, indexes in aliases:
        end = _next_write(body, alias, start, source)
        for node in every_node(body):
            if not start <= node.start_byte < end or node.type != "subscript_expression":
                continue
            owner = node.child_by_field_name("object")
            if owner is None or owner.end_byte - owner.start_byte != len(alias):
                continue
            if nodes.text(owner, source) != alias:
                continue
            _top, more = _indexes(owner, source)
            reads.add(_spelled(section, indexes + more))
    return sorted(reads)


def _section(node: Node, source: bytes) -> str | None:
    """`SECTION` where this node is `<getGameAttribute("CustomLists")>.h.SECTION`."""
    if node.type != "member_expression":
        return None
    owner = node.child_by_field_name("object")
    prop = node.child_by_field_name("property")
    if owner is None or prop is None or owner.type != "member_expression":
        return None
    accessor = owner.child_by_field_name("property")
    call = owner.child_by_field_name("object")
    if accessor is None or call is None or nodes.text(accessor, source) != "h":
        return None
    if call.type != "call_expression":
        return None
    # Only the call's tail is compared: its receiver can be any length, and
    # decoding it for every member read is quadratic in a large body.
    tail = source[max(call.start_byte, call.end_byte - len(TABLES)) : call.end_byte]
    return nodes.text(prop, source) if tail == TABLES else None


def _indexes(node: Node, source: bytes) -> tuple[Node, list[str]]:
    """The subscripts applied to this node, a literal kept and a computed one `*`."""
    indexes: list[str] = []
    current = node
    while current.parent is not None and current.parent.type == "subscript_expression":
        parent = current.parent
        if parent.child_by_field_name("object") != current:
            break
        index = parent.child_by_field_name("index")
        indexes.append(
            nodes.text(index, source) if index is not None and index.type == "number" else "*"
        )
        current = parent
    return current, indexes


def _spelled(section: str, indexes: list[str]) -> str:
    return section + "".join(f"[{one}]" for one in indexes)


def _alias_of(top: Node, source: bytes) -> str | None:
    """The field or name a table read is stored in, when it is stored whole."""
    parent = top.parent
    while parent is not None and parent.type == "parenthesized_expression":
        parent = parent.parent
    if parent is None:
        return None
    if parent.type == "assignment_expression":
        left = parent.child_by_field_name("left")
        if left is not None and left.type in ("identifier", "member_expression"):
            return nodes.text(left, source)
    if parent.type == "variable_declarator":
        name = parent.child_by_field_name("name")
        if name is not None:
            return nodes.text(name, source)
    return None


def _next_write(body: Node, alias: str, start: int, source: bytes) -> int:
    """Where the alias is next written after ``start``, or the body's end."""
    writes = [
        node.start_byte
        for node in every_node(body)
        if node.type == "assignment_expression"
        and node.start_byte > start
        and (left := node.child_by_field_name("left")) is not None
        and left.end_byte - left.start_byte == len(alias)
        and nodes.text(left, source) == alias
    ]
    return min(writes, default=body.end_byte)



def write_handlers(records: dict[str, HandlerRecord], destination: Path) -> Path:
    """Save a version's handlers beside its rules."""
    path = destination / HANDLERS_FILE
    path.write_text(
        json.dumps(
            {name: record.to_json() for name, record in records.items()},
            indent=1,
            ensure_ascii=False,
            sort_keys=True,
        ),
        encoding="utf-8",
    )
    return path


def load_handlers(version: str, exported_root: Path) -> dict[str, HandlerRecord]:
    """Read one version's saved handlers.

    Raises:
        FileNotFoundError: If that version's handlers were never written, with
            the command that writes them.
    """
    path = exported_root / version / "logic" / HANDLERS_FILE
    if not generated_files.exists(path):
        raise FileNotFoundError(
            f"No saved handlers for version {version}: {path}\n"
            f"Write them with:\n"
            f"    python -m idleonwikibot logic --version {version} --markdown"
        )
    payload: dict[str, Any] = json.loads(generated_files.read_bytes(path))
    return {name: HandlerRecord.from_json(value) for name, value in payload.items()}
