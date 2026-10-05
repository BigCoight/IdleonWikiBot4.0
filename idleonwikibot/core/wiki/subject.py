"""A wiki subject declared in Python: its tables, published as one data page.

A subject is a class: each `Table` (or `Board`) it holds is a table the wiki
draws, declared by the repository its rows come from, the field that keys a
row, and its columns (``columns.py``). Publishing the subject writes
``Module:<Name>/data.json`` with an ``_tables`` block: each table's caption,
columns and rows, which ``Module:GameTable``'s ``p.table`` draws for
``{{#invoke:GameTable|table|<Name>|<table>}}``. A plain table needs no Lua.

**A subject is discovered**, as a repository is: a `Subject` subclass in a
module under the subjects package is published; nothing is registered by hand.

**A field is a method or the row's own.** A column's ``field`` names a method of
the subject, called with the row, before it names the row's attribute: a value
worked out in Python (a cost formula, a duration) is a method, and the data
page carries its result under the method's name. A method sees the whole build
through ``self.source``.

**A row's values are published, never wikitext.** The data page is read by the
Lua kinds of the same names; the subject decides what each value is, the Lua
how it looks.

**Rows sit beside their declaration.** ``_tables.<table>.rows`` cannot clash
with a key an unconverted module still reads from the same page, so a subject's
old keys (``legacy``) stay published until nothing reads them.
"""

from __future__ import annotations

import dataclasses
import importlib
import json
import pkgutil
import re
from collections.abc import Iterator, Sequence
from dataclasses import KW_ONLY, dataclass, fields
from types import ModuleType
from typing import Any, ClassVar

from idleonwikibot.core.wiki.part import Part, Reader, UnknownField, said
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage


@dataclass(frozen=True, slots=True)
class Group:
    """Heading rows: one before each run of rows sharing ``field``'s value.

    ``title`` is a format string over the first row of the run (``"{hand}"``);
    ``heads`` maps a column id to the heading it takes under this group, where
    a group repeats the column heads with its own words.
    """

    field: str
    title: str = "{value}"
    heads: dict[str, str] = dataclasses.field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Notes:
    """Where a table's notes come from: a page of ``{{TableNote}}`` calls, by default.

    A Cargo-stored note template (``TalentNote``) is declared as it stands,
    with ``template``, ``table`` and ``key``: editors keep writing what they
    write, and the readers of its Cargo table keep reading it.
    """

    page: str
    template: str = "TableNote"
    table: str | None = None
    key: str | None = None


@dataclass(frozen=True, slots=True)
class LevelBox:
    """A board card's level box (``T.levelGroup``): named by ``name``'s field, bounded by ``max``'s.

    ``parts`` is how many of the body's lines it drives, from the first; all
    where left out.
    """

    name: str
    max: str
    parts: int | None = None


@dataclass(frozen=True, slots=True)
class AtLevel:
    """A box over a per-level table (``T.atLevel``): a number N, and each output at N."""

    name: str
    label: str
    outputs: tuple[tuple[str, str], ...]
    least: int = 1


@dataclass
class Table:
    """One table a subject declares.

    Args:
        rows: The repository whose rows it draws, or the name of a subject
            method returning them (filtered, joined, ordered).
        key: The field naming a row: what notes match and a level box is named by.
        columns: The parts drawn, in order.
        caption: Its title.
        notes: Its notes; the subject's notes page by default, False for none.
        form: ``table``, ``upgrade`` or ``numbers`` where the content chooses wrongly.
        collapsible, collapsed, sortable: The table folds, starts folded, sorts.
        max_level, min_level: Fields bounding a row's level box.
        level: False draws no level boxes.
        digits, placeholder: A level box's width and its empty text.
        title: The id of the column naming a row, or False for none.
        per_row: Entries drawn side by side.
        group: Heading rows (`Group`).
        head: False leaves out the heading row.
        at_level: A box over the table computing each output at a typed N.
        across, wide, style, attrs: As ``T.draw`` takes them.
    """

    rows: type[Any] | str
    _: KW_ONLY
    key: str
    columns: Sequence[Part]
    caption: str = ""
    notes: Notes | str | bool = True
    form: str | None = None
    collapsible: bool = False
    collapsed: bool = False
    sortable: bool = False
    max_level: str | None = None
    min_level: str | int | None = None
    level: bool = True
    digits: int | None = None
    placeholder: str | None = None
    title: str | bool | None = None
    per_row: int | None = None
    group: Group | None = None
    head: bool = True
    at_level: AtLevel | None = None
    across: int | None = None
    wide: bool = False
    style: str | None = None
    attrs: str | None = None

    #: The options passed to the Lua as they are, when set.
    PASSED: ClassVar[tuple[str, ...]] = (
        "form", "collapsible", "collapsed", "sortable", "max_level", "min_level", "level", "digits",
        "placeholder", "title", "per_row", "head", "across", "wide", "style", "attrs",
    )

    def parts(self) -> Iterator[Part]:
        yield from self.columns


@dataclass
class Board:
    """A game's board (``T.cards``): each row a card at its place.

    Args:
        rows: The repository, or a subject method returning the cards in the game's order.
        key: The field naming a card.
        row, column: Fields placing it (from 0).
        half: A field true for a card set half a card to the right.
        label: A field labelling its tile and key line, in place of its number.
        style: A field holding the card's own CSS.
        body: The parts drawn on the card, one line each.
        level_box: A `LevelBox` over the body's lines.
        columns: The board's width in cards; the widest row when left out.
        id: The board's anchor, unique on the page.
        compact: Tiles and a key at every width.
    """

    rows: type[Any] | str
    _: KW_ONLY
    key: str
    row: str
    column: str
    body: Sequence[Part]
    id: str  # noqa: A003
    caption: str = ""
    half: str | None = None
    label: str | None = None
    style: str | None = None
    level_box: LevelBox | None = None
    columns: int | None = None
    compact: bool = False

    def parts(self) -> Iterator[Part]:
        yield from self.body


class Subject:
    """A wiki subject: its declared tables, published to ``Module:<name>/data.json``.

    Attributes a subclass may set:
        name: The wiki's name for it, the module's (``ZenithMarket``); the class name by default.
        notes: Its notes page; ``Data:<Name, spaced> Notes`` by default.
    """

    name: ClassVar[str] = ""
    notes: ClassVar[str] = ""

    def __init__(self, source: Source, version: str) -> None:
        self.source = source
        self.version = version

    @classmethod
    def wiki_name(cls) -> str:
        return cls.name or cls.__name__

    @classmethod
    def notes_page(cls) -> str:
        if cls.notes:
            return cls.notes
        return "Data:" + re.sub(r"(?<=[a-z])(?=[A-Z])", " ", cls.wiki_name()) + " Notes"

    @classmethod
    def title(cls) -> str:
        return f"Module:{cls.wiki_name()}/data.json"

    @classmethod
    def tables(cls) -> dict[str, Table | Board]:
        """Every table and board the subject declares, in the order written."""
        found: dict[str, Table | Board] = {}
        for klass in reversed(cls.__mro__):
            for name, value in vars(klass).items():
                if isinstance(value, (Table, Board)):
                    found[name] = value
        return found

    def legacy(self) -> dict[str, Any]:
        """Keys an unconverted module still reads from the same page; none by default."""
        return {}

    def payload(self) -> dict[str, Any]:
        """The data page's content."""
        out: dict[str, Any] = {"_generated": {"by": "IdleonWikiBot", "from": self.version, "notice": NOTICE}}
        out |= self.legacy()
        declared = {name: self.declare(name, table) for name, table in self.tables().items()}
        if declared:
            out["_tables"] = declared
        return out

    def page(self) -> DataPage:
        return DataPage(
            title=self.title(),
            text=json.dumps(self.payload(), ensure_ascii=False, indent=1) + "\n",
            content_model=JSON_MODEL,
            filename=f"{self.wiki_name()}-data.json",
        )

    def read(self, row: Any, name: str) -> Any:
        """A field of a row: this subject's method of that name, else the row's own.

        Raises:
            UnknownField: Naming the field, when neither has it. A column that
                reads nothing is a mistake in the declaration, never a blank cell.
        """
        method = getattr(type(self), name, None)
        if callable(method) and name not in vars(Subject):
            return getattr(self, name)(row)
        if isinstance(row, dict):
            if name in row:
                return row[name]
        elif hasattr(row, name):
            return getattr(row, name)
        raise UnknownField(f"{type(self).__name__}: no method or row field {name!r} ({type(row).__name__})")

    def rows_of(self, table: Table | Board) -> list[Any]:
        """A table's rows: its method's, or its repository's, one per key in the repository's order.

        **Keyed, not the ordered list.** A repository's ``as_list`` keeps every
        row the game ships, placeholders included (Research's observations hold
        37 unnamed ``Name`` slots under one key); a table keys its rows, and two
        rows under one key would share a level box and a note.
        """
        if isinstance(table.rows, str):
            return list(getattr(self, table.rows)())
        return [one for _key, one in self.source.repo(table.rows).items()]

    def declare(self, name: str, table: Table | Board) -> dict[str, Any]:
        """One table's declaration and its published rows."""
        rows = self.rows_of(table)
        reader: Reader = self.read
        out: dict[str, Any] = {"key": table.key}
        if table.caption:
            out["caption"] = table.caption
        if isinstance(table, Board):
            out |= _board(table)
            out["body"] = [part.declaration(reader, rows) for part in table.body]
        else:
            defaults = {one.name: one.default for one in fields(Table) if one.name != "_"}
            out |= {option: getattr(table, option) for option in Table.PASSED
                    if getattr(table, option) != defaults[option]}
            notes = self.notes_of(table)
            if notes is not None:
                out["notes"] = {"page": notes.page, "template": notes.template} | (
                    {"table": notes.table, "key": notes.key} if notes.table else {})
            if table.group:
                out["group"] = {"field": table.group.field, "title": table.group.title, "heads": table.group.heads}
            if table.at_level:
                out["atLevel"] = {"name": table.at_level.name, "label": table.at_level.label,
                                  "least": table.at_level.least,
                                  "outputs": [list(one) for one in table.at_level.outputs]}
            out["columns"] = [part.declaration(reader, rows) for part in table.columns]
        out["rows"] = [self.publish_row(table, row, at) for at, row in enumerate(rows, 1)]
        return out

    def notes_of(self, table: Table) -> Notes | None:
        if table.notes is False:
            return None
        if isinstance(table.notes, Notes):
            return table.notes
        return Notes(page=table.notes if isinstance(table.notes, str) else self.notes_page())

    def reader_at(self, position: int) -> Reader:
        """`read`, with ``position`` the row's place in its table, from 1 (a picture's number)."""
        def read(one: Any, name: str) -> Any:
            return position if name == "position" else self.read(one, name)

        return read

    def publish_row(self, table: Table | Board, row: Any, position: int) -> dict[str, Any]:
        """One row's values: its key, every field its parts read, and its place."""
        read = self.reader_at(position)
        out: dict[str, Any] = {table.key: said(read(row, table.key))}
        for name in _row_fields(table):
            out[name] = said(read(row, name))
        for part in table.parts():
            part.publish(read, row, out)
        return out

    def empty_columns(self) -> list[str]:
        """``<table>.<column>`` for each declared column no row has a value in.

        On the build the subject is published from, a column with nothing in
        any row is a declaration naming the wrong field, or a field the build
        never fills; either way the table would draw an empty column.
        """
        empty = []
        for name, table in self.tables().items():
            rows = self.rows_of(table)
            for part in table.parts():
                found = False
                for at, row in enumerate(rows, 1):
                    published: dict[str, Any] = {}
                    part.publish(self.reader_at(at), row, published)
                    if any(value not in (None, "", [], {}) for value in published.values()):
                        found = True
                        break
                if not found and (part.field or list(part.parts())):
                    empty.append(f"{name}.{part.id}")
        return empty


def _row_fields(table: Table | Board) -> list[str]:
    """The fields a table's own options read from each row, beside its columns'."""
    if isinstance(table, Board):
        named = [table.row, table.column, table.half, table.label, table.style]
        if table.level_box:
            named += [table.level_box.name, table.level_box.max]
    else:
        named = [table.max_level, table.min_level if isinstance(table.min_level, str) else None]
        if table.group:
            named.append(table.group.field)
    return [one for one in named if one]


def _board(board: Board) -> dict[str, Any]:
    out: dict[str, Any] = {"board": True, "id": board.id, "row": board.row, "column": board.column}
    for name in ("half", "label", "style", "columns"):
        if getattr(board, name) is not None:
            out[name] = getattr(board, name)
    if board.compact:
        out["compact"] = True
    if board.level_box:
        out["levelBox"] = {"name": board.level_box.name, "max": board.level_box.max} | (
            {"parts": board.level_box.parts} if board.level_box.parts else {})
    return out


def discover(package: ModuleType) -> list[type[Subject]]:
    """Every `Subject` subclass defined in a module under ``package``, by module name.

    Only a class defined in the module it is found in counts, so a subject
    imported by another module is published once.
    """
    found: list[type[Subject]] = []
    for info in sorted(pkgutil.walk_packages(package.__path__, package.__name__ + "."), key=lambda i: i.name):
        module = importlib.import_module(info.name)
        for value in vars(module).values():
            if (isinstance(value, type) and issubclass(value, Subject) and value is not Subject
                    and value.__module__ == module.__name__):
                found.append(value)
    return found


__all__ = ["AtLevel", "Board", "Group", "LevelBox", "Notes", "Subject", "Table", "discover"]
