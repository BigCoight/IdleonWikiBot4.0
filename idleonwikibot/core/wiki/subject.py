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

**A value repeated on rows is published once.** A field the same on every row
of a table goes under ``constant``, one the same on every row a call draws
together (the rows sharing the table's filter values) under ``shared``, and a
list entry that is one value is written as that value; Module:GameTable fills
them back in, and `expanded` reads a declared table's rows as it does.

**Rows sit beside their declaration.** ``_tables.<table>.rows`` cannot clash
with a key an unconverted module still reads from the same page, so a subject's
keys a module of its own still reads (``module_keys``) stay published beside
them: while its articles move to the generic call, or for good where the
module draws what no declaration can say (``Module:Stamps`` reads the item
sources while the page renders).
"""

from __future__ import annotations

import functools
import importlib
import json
import pkgutil
import re
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import fields
from enum import Enum
from types import ModuleType
from typing import Any, ClassVar

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.columns import Picture
from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.notes import audit, note_calls
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import (
    Part,
    Reader,
    RowFields,
    UnknownField,
    _declared,
    entry_reader,
    said,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.table import (
    AtLevel,
    Board,
    Group,
    Highlight,
    LevelBox,
    Notes,
    PageInput,
    Sections,
    Table,
    Tabs,
)
from idleonwikibot.repos.overrides import load


class FactMissing(LookupError):
    """A page cannot be built because a code fact (or a rule) it needs is missing from the build.

    The page is refused and named, and every other page still builds; nothing is built
    from a missing fact, and the message says which one and how to read it.
    """


def needs[T](value: T | None, what: str) -> T:
    """``value``, or ``FactMissing`` naming ``what`` when the build holds none (None or an empty list).

    Raises:
        FactMissing: Naming the fact. Never ``assert``: a missing fact skips its own pages only.
    """
    if value is None or (isinstance(value, (list, tuple, dict, set)) and not value):
        raise FactMissing(f"{what} is missing from this build: run extract --facts-only")
    return value


class Subject:
    """A wiki subject: its declared tables, published to ``Module:<name>/data.json``.

    Attributes a subclass may set:
        name: The wiki's name for it, the module's (``ZenithMarket``); the class name by default.
        notes: Its notes page; ``Data:<Name, spaced> Notes`` by default.
        on_request: Built only when a run names its page (``--only``): a page
            read from builds a checkout may not hold.
    """

    name: ClassVar[str] = ""
    notes: ClassVar[str] = ""
    on_request: ClassVar[bool] = False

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

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """The declared table, and its arguments, an article's call of the old
        module's ``function`` with ``args`` (``|group=talents``) on ``page`` becomes.
        Most keep both; a subject whose module drew several tables through one
        function says which here, from the build where it must (a column's place),
        and from the page where the old module read its title."""
        return function, args

    @classmethod
    def tables(cls) -> dict[str, Table | Board]:
        """Every table and board the subject declares, in the order written."""
        found: dict[str, Table | Board] = {}
        for klass in reversed(cls.__mro__):
            for name, value in vars(klass).items():
                if isinstance(value, (Table, Board)):
                    found[name] = value
        return found

    def module_keys(self) -> dict[str, Any]:
        """Keys a module of the subject's own reads from the same page; none by default."""
        return {}

    def payload(self) -> dict[str, Any]:
        """The data page's content."""
        out: dict[str, Any] = {"_generated": {"by": "IdleonWikiBot", "from": self.version, "notice": NOTICE}}
        out |= self.module_keys()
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
        """One table's declaration and its published rows, with ``fields``: every
        field a row holds, for Module:GameTable to check a layout against."""
        rows = self.rows_of(table)
        if isinstance(table, Table) and not table.columns:
            out = self._declare_data(table, rows)
            _pictured(self.wiki_name(), name, table, out["rows"])
        else:
            out = self._declare_drawn(table, rows)
        out["fields"] = _fields_of(out)
        return out

    def _declare_data(self, table: Table, rows: list[Any]) -> dict[str, Any]:
        """A data-only table: its key, filters, notes, values and rows; its
        module lays it out."""
        out: dict[str, Any] = {"key": table.key}
        if table.filters:
            out["filters"] = list(table.filters)
        if table.range:
            out["range"] = table.range
        notes = self.notes_of(table)
        if notes is not None:
            out["notes"] = _notes(notes)
        if table.values:
            out["values"] = self._values(table, rows, _published)
        # Its at-level box, which the module's layout draws as a declared table's.
        if table.at_level and (box := self._at_level(table.at_level)):
            out["atLevel"] = box
            out["values"] = out.get("values", {}) | formula_values(box)
        out["rows"] = [self._data_row(table, row, at) for at, row in enumerate(rows, 1)]
        _publish_once(table, out)
        return out

    def _values(self, table: Table, rows: list[Any],
                publish: Callable[[Any], Any] = said) -> dict[str, Any]:
        """A table's values: its method's, or each by its name, worked out from the rows.
        A data-only table's are published as its rows are (`_published`)."""
        if isinstance(table.values, str):
            return dict(publish(getattr(self, table.values)()))
        out = {}
        for name, how in (table.values or {}).items():
            if callable(how):
                how = how(rows)
            elif isinstance(how, str) and callable(getattr(type(self), how, None)):
                how = getattr(self, how)(rows)
            out[name] = publish(how)
        return out

    def _data_row(self, table: Table, row: Any, position: int) -> dict[str, Any]:
        """A data-only table's row: a mapping's own fields and the named ones, the
        computed ones, and each file's name by its rule."""
        read = self.reader_at(position)
        names = [table.key, *table.filters, *([table.range] if table.range else [])]
        if isinstance(row, Mapping):
            names += list(row)
        elif not (table.fields or table.computed or table.files):
            raise TypeError(f"{type(self).__name__}: a data-only table of {type(row).__name__} rows needs fields=")
        names += [one for one in table.fields if one not in table.computed and one not in table.files]
        out = {}
        for one in dict.fromkeys(names):
            # A mapping's own field as it stands; a named one as a column reads it.
            own = isinstance(row, Mapping) and one in row and one not in table.fields
            value = row[one] if own else read(row, one)
            fields = table.records.get(one)
            out[one] = ([_published({name: entry_reader(entry, name) for name in fields}) for entry in value or []]
                        if fields else _published(value))
        for one, how in table.computed.items():
            out[one] = _published(how(row))
        for one, rule in table.files.items():
            out[one] = rule(row) if callable(rule) else rule.format_map(RowFields(read, row))
        return out

    def _declare_drawn(self, table: Table | Board, rows: list[Any]) -> dict[str, Any]:
        """A table drawn from the data page's own layout."""
        reader: Reader = self.read
        out: dict[str, Any] = {"key": table.key}
        if table.caption:
            out["caption"] = table.caption
        if isinstance(table, Board):
            out |= _board(table)
            if table.at_level and (box := self._at_level(table.at_level)):
                out["atLevel"] = box
                out["values"] = formula_values(box)
            out["body"] = [part.declaration(reader, rows) for part in table.body]
            if table.notes:
                out["notes"] = {"page": self.notes_page(), "template": "TableNote"}
        else:
            defaults = {one.name: one.default for one in fields(Table) if one.name != "_"}
            out |= {option: list(value) if isinstance(value, tuple) else value for option in Table.PASSED
                    if (value := getattr(table, option)) != defaults[option] and value != []}
            notes = self.notes_of(table)
            if notes is not None:
                out["notes"] = _notes(notes)
            if table.values:
                out["values"] = self._values(table, rows)
            computed = computed_values(self, table, rows)
            if computed:
                out["values"] = out.get("values", {}) | computed
            if table.group:
                out["group"] = {"field": table.group.field, "title": table.group.title, "heads": table.group.heads} | (
                    {"style": table.group.style} if table.group.style else {})
            if table.at_level and (box := self._at_level(table.at_level)):
                out["atLevel"] = box
                out["values"] = out.get("values", {}) | formula_values(box)
            if table.last_row:
                out["last_row"] = _declared(table.last_row, reader, rows)
            if table.tabs:
                out["tabs"] = {"field": table.tabs.field, "title": table.tabs.title}
            if table.sections:
                sections = table.sections
                out["sections"] = {"field": sections.field, "level": sections.level, "sep": sections.sep} | {
                    name: getattr(sections, name)
                    for name in ("heading", "intro", "outro", "picker", "title", "image", "count", "anchor",
                                 "collapsed", "stack")
                    if getattr(sections, name)}
            if table.head_rows:
                heads = table.head_rows
                out["head_rows"] = list(getattr(self, heads)(rows) if isinstance(heads, str) else heads)
            if table.highlight:
                out["highlight"] = {"field": table.highlight.field,
                                    "styles": {str(said(key)): style for key, style in table.highlight.styles.items()}}
            if table.page_input:
                found = table.page_input
                out["pageInput"] = {"name": found.name, "label": found.label, "least": found.least} | (
                    {"most": found.most} if found.most is not None else {})
            for name in ("intro", "footer"):
                line = getattr(table, name)
                if isinstance(line, str) and callable(getattr(type(self), line, None)):
                    line = getattr(self, line)
                drawn = line(rows) if callable(line) else line
                if drawn is not None:
                    out[name] = drawn
            out["columns"] = [part.declaration(reader, rows) for part in table.columns]
        out["rows"] = [self.publish_row(table, row, at) for at, row in enumerate(rows, 1)]
        if isinstance(table, Table):
            _publish_once(table, out)
        return out

    def _at_level(self, box: AtLevel) -> dict[str, Any] | None:
        """A box over a table, its outputs from the subject's method where it names
        one (formulas of the build's own numbers); none where it gives no output."""
        outputs = getattr(self, box.outputs)() if isinstance(box.outputs, str) else box.outputs
        if not outputs:
            return None
        out: dict[str, Any] = {"name": box.name, "label": box.label, "least": box.least,
                               "outputs": [list(one) for one in outputs]}
        for option in ("page", "inside", "intro", "hint"):
            if getattr(box, option):
                out[option] = getattr(box, option)
        if box.word:
            # Each output's formula as a reader reads it, shown until a number is typed;
            # an output another one sums is named, not written out again.
            named = {formula: f"the {label}" for label, formula in outputs}
            out["notes"] = [notation(formula, named, box.word) for _label, formula in outputs]
        return out

    def notes_of(self, table: Table) -> Notes | None:
        if table.notes is False:
            return None
        if isinstance(table.notes, Notes):
            return table.notes
        return Notes(page=table.notes if isinstance(table.notes, str) else self.notes_page())

    def reader_at(self, position: int) -> Reader:
        """`read`, with ``position`` the row's place in its table, from 1 (a picture's
        number), where the row has no field of that name."""
        def read(one: Any, name: str) -> Any:
            if name == "position" and not (one.get("position") is not None if isinstance(one, dict)
                                           else hasattr(one, "position")):
                return position
            return self.read(one, name)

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

    def pictures(self, optional: bool = False) -> list[str]:
        """Every file a declared picture names, on every row, in order and once each.

        ``optional`` lists instead the files of pictures drawn only where they
        exist (``if_exists``), which a missing file does not stop.
        """
        found: dict[str, None] = {}
        for name, table in self.tables().items():
            if isinstance(table, Table) and not table.columns:
                named = set(table.optional_pictures) if optional else {*table.pictures, *table.files}
                for row in expanded(self.declare(name, table)):
                    _collect(row, named, found)
                continue
            fields = {part.field for part in _every_part(table.parts()) if isinstance(part, Picture) and part.field
                      and bool(part.settings.get("if_exists")) == optional}
            for row in expanded(self.declare(name, table)):
                _collect(row, fields, found)
        return list(found)

    def notes_problems(self, read_page: Callable[[str], str | None]) -> list[str]:
        """The notes on this subject's ``TableNote`` pages that break the notes rule (``notes.audit``).

        Args:
            read_page: A page's text by its title, None where it does not exist.
        """
        by_page: dict[str, dict[str, Any]] = {}
        for name, table in self.tables().items():
            if isinstance(table, Table):
                notes = self.notes_of(table)
                if notes is not None and notes.template == "TableNote":
                    declared = self.declare(name, table)
                    by_page.setdefault(notes.page, {})[name] = declared | {"rows": expanded(declared)}
        found: list[str] = []
        for page, tables in by_page.items():
            text = read_page(page)
            if text is None:
                continue
            calls, unreadable = note_calls(text)
            found += [f"{page}: {one}" for one in unreadable]
            found += audit(tables, calls, page)
        return found

    def empty_columns(self) -> list[str]:
        """``<table>.<column>`` for each declared column no row has a value in.

        On the build the subject is published from, a column with nothing in
        any row is a declaration naming the wrong field, or a field the build
        never fills; either way the table would draw an empty column. A column
        whose value is a note's argument (``noted=``) is the notes page's to fill.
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
                # A column the notes fill, or one left out where no row fills it, may be empty.
                if (not found and (part.field or list(part.parts())) and part.common.get("noted") is None
                        and not part.common.get("trim")):
                    empty.append(f"{name}.{part.id}")
        return empty


def computed_values(subject: Subject, table: Table, rows: Sequence[Any]) -> dict[str, Any]:
    """What a drawn table's declaration works out from its rows, as the table's
    values, by the names a module's layout reads them by: a column's heading
    (``<id>_head``), a spread's headings (``<id>_heads``), the heading rows
    (``head_rows``), the intro and the footer. A first version of the module
    reads these from the data page, never as the build wrote them."""
    out: dict[str, Any] = {}
    reader: Reader = subject.read
    for part in table.columns:
        if callable(part.head):
            out[f"{part.id}_head"] = said(part.head(rows))
        heads = getattr(part, "heads", None)
        if part.kind == "spread" and (callable(heads) or isinstance(heads, str)):
            out[f"{part.id}_heads"] = part.declaration(reader, rows).get("heads")
    if isinstance(table.head_rows, str):
        out["head_rows"] = list(getattr(subject, table.head_rows)(rows))
    for name in ("intro", "footer"):
        line = getattr(table, name)
        if callable(line) or (isinstance(line, str) and callable(getattr(type(subject), line, None))):
            found = (line if callable(line) else getattr(subject, line))(rows)
            if found is not None:
                out[name] = found
    return out


def value_name(label: str) -> str:
    """A box output's name among a table's values: its label in lower case,
    words joined by underscores (``EXP to Next LV`` is ``exp_to_next_lv``)."""
    return re.sub(r"[^0-9a-z]+", "_", label.lower()).strip("_")


def formula_values(box: dict[str, Any]) -> dict[str, str]:
    """A box's formulas as the table's values, by each output's `value_name`: data
    a module's layout reads as ``{ value = 'exp_to_next_lv' }``."""
    return {value_name(one[0]): one[1] for one in box["outputs"]}


def _notes(notes: Notes) -> dict[str, Any]:
    """Where a table's notes are, as the data page declares it."""
    return {"page": notes.page, "template": notes.template} | (
        {"table": notes.table, "key": notes.key} if notes.table else {}) | (
        {"keys": list(notes.keys)} if notes.keys else {})


def _published(value: Any) -> Any:
    """A data-only row's value as the data page carries it: a fitted curve as its
    data, the game's text as ``said`` reads it, a whole float as an integer.
    **A plain string stays as the subject wrote it**: a row's text is already
    cleaned, and an identifier (``Gallery.PodiumsOwned_Lv2``) keeps its underscores."""
    if isinstance(value, str):
        return value
    if isinstance(value, Mapping):
        return {str(key): _published(one) for key, one in value.items()}
    if isinstance(value, (list, tuple)):
        return [_published(one) for one in value]
    if hasattr(value, "kind") and not isinstance(value, Enum):
        return fitted_curve(value)
    return said(value)


def _fields_of(declared: dict[str, Any]) -> list[str]:
    """Every field a declared table's rows hold, those published once included."""
    found: dict[str, None] = {}
    for row in declared.get("rows", []):
        found |= dict.fromkeys(row)
    found |= dict.fromkeys(declared.get("constant", {}))
    for values in (declared.get("shared") or {}).get("values", {}).values():
        found |= dict.fromkeys(values)
    return sorted(found)


def _every_part(parts: Iterator[Part]) -> Iterator[Part]:
    for part in parts:
        yield part
        yield from _every_part(part.parts())


def _collect(value: Any, fields: set[str], found: dict[str, None]) -> None:
    """The values under ``fields`` anywhere in a published row, a list's entries included."""
    if isinstance(value, dict):
        for key, one in value.items():
            if key in fields and isinstance(one, str) and one:
                found[one] = None
            else:
                _collect(one, fields, found)
    elif isinstance(value, list):
        for one in value:
            _collect(one, fields, found)


def _row_fields(table: Table | Board) -> list[str]:
    """The fields a table's own options read from each row, beside its columns'."""
    if isinstance(table, Board):
        named = [table.row, table.column, table.half, table.label, table.style, *table.filters]
        if table.level_box:
            named += [table.level_box.name, table.level_box.max]
    else:
        named = [table.max_level, table.min_level if isinstance(table.min_level, str) else None]
        if table.group:
            named.append(table.group.field)
            named += re.findall(r"\{(\w+)\}", table.group.title.replace("{value}", ""))
        if table.highlight:
            named.append(table.highlight.field)
        named += list(table.filters)
        if isinstance(table.notes, Notes):
            named += list(table.notes.keys)
        for split in (table.tabs, table.sections):
            if split is not None:
                named.append(split.field)
                for line in (getattr(split, "title", None), getattr(split, "heading", None),
                             getattr(split, "intro", None), getattr(split, "outro", None),
                             getattr(split, "image", None), getattr(split, "count", None),
                             getattr(split, "anchor", None)):
                    # {n} in a section's count line is its number of rows, no field.
                    named += re.findall(r"(?<!\{)\{(\w+)\}(?!\})", (line or "").replace("{value}", "").replace("{n}", ""))
        if table.range:
            named.append(table.range)
        # A column heading's {field} is filled from the first row drawn.
        for part in table.columns:
            if isinstance(part.head, str):
                named += re.findall(r"(?<!\{)\{(\w+)\}(?!\})", part.head)
    # A template in the caption ({{PAGENAME}}) names no field.
    named += re.findall(r"(?<!\{)\{(\w+)\}(?!\})", table.caption)
    # An intro's or footer's {field} is filled from the first row drawn.
    for line in (getattr(table, "intro", None), getattr(table, "footer", None)):
        if isinstance(line, str):
            named += re.findall(r"(?<!\{)\{(\w+)\}(?!\})", line)
    return [one for one in named if one]


def _lua_text(value: Any) -> str:
    """A value as Lua's ``tostring`` writes it: a shared group's key, matched in Module:GameTable."""
    if value is None:
        return "nil"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        return f"{figure(value, 14)}"
    return str(value)


def _group_key(row: dict[str, Any], by: Sequence[str]) -> str:
    """A shared group's key: the row's values of ``by`` as Lua writes them, joined
    by ``|`` after an ``=``, so that no key reads back as a number (a JSON object
    keyed 0 to 6 would load in Lua as a list counted from 1)."""
    return "=" + "|".join(_lua_text(row.get(one)) for one in by)


def _same(one: Any, other: Any) -> bool:
    return json.dumps(one, sort_keys=True) == json.dumps(other, sort_keys=True)


def _publish_once(table: Table, out: dict[str, Any]) -> None:
    """Fields published once, out of the rows: those the same on every row
    (``constant``), and those the same on every row sharing the table's filter
    values, the rows one call draws together (``shared``, keyed by `_group_key`);
    a group's fields move where the groups hold
    two rows on average. The key, the filters and the range stay on each row.
    Module:GameTable fills them back in as it draws."""
    rows = out["rows"]
    if len(rows) < 2:
        return
    kept = {table.key, *table.filters, table.range} - {None}
    fields = [one for one in rows[0] if one not in kept and all(one in row for row in rows)]
    constant = {one: rows[0][one] for one in fields if all(_same(row[one], rows[0][one]) for row in rows)}
    shared: dict[str, dict[str, Any]] = {}
    if table.filters:
        groups: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            groups.setdefault(_group_key(row, table.filters), []).append(row)
        if len(rows) >= 2 * len(groups):
            moving = [one for one in fields if one not in constant
                      and all(_same(row[one], group[0][one]) for group in groups.values() for row in group)]
            if moving:
                shared = {key: {one: group[0][one] for one in moving} for key, group in groups.items()}
    moved = set(constant) | {one for values in shared.values() for one in values}
    if not moved:
        return
    if constant:
        out["constant"] = constant
    if shared:
        out["shared"] = {"by": list(table.filters), "values": shared}
    out["rows"] = [{key: value for key, value in row.items() if key not in moved} for row in rows]


def expanded(declared: dict[str, Any]) -> list[dict[str, Any]]:
    """A declared table's rows with the fields published once filled back in, as
    Module:GameTable reads them."""
    constant, shared = declared.get("constant", {}), declared.get("shared")
    out = []
    for row in declared["rows"]:
        group = shared["values"].get(_group_key(row, shared["by"]), {}) if shared else {}
        out.append(constant | group | row)
    return out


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


__all__ = ["AtLevel", "Board", "Group", "Highlight", "LevelBox", "Notes", "PageInput", "Sections", "Subject", "Table",
           "Tabs", "discover", "expanded"]


@functools.cache
def _table_pictures() -> dict[tuple[str, str, str], dict[str, str]]:
    """Each row's wiki file where it is not its table's rule's (`overrides/wiki/table_pictures.toml`),
    by subject, table and row key: the file field and the file."""
    found: dict[tuple[str, str, str], dict[str, str]] = {}
    for entry in load("table_pictures").get("picture", []):
        key = (str(entry["subject"]), str(entry["table"]), str(entry["row"]))
        # An entry names the wiki's file, or the game's asset whose file the asset map finds.
        named = str(entry["file"]) if "file" in entry else asset_file(str(entry["asset"]))
        if named is not None:
            found.setdefault(key, {})[str(entry["field"])] = named
    return found


def _pictured(subject: str, name: str, table: Table, rows: list[dict[str, Any]]) -> None:
    """Sets each row's file the picture override names for it."""
    for row in rows:
        row.update(_table_pictures().get((subject, name, str(row.get(table.key))), {}))
