"""How a subject declares its tables on its data page: each row published once, as data or as drawn cells, with its values, notes and level."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import fields
from typing import TYPE_CHECKING, Any, ClassVar

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.part import (
    Reader,
    RowFields,
    _declared,
    entries_of,
    entry_reader,
    said,
)
from idleonwikibot.core.wiki.subject_values import (
    _board,
    _fields_of,
    _notes,
    _pictured,
    _publish_once,
    _row_fields,
    computed_values,
    formula_values,
    published_value,
)
from idleonwikibot.core.wiki.table import (
    AtLevel,
    Board,
    Declared,
    Drawn,
    Notes,
    PageRow,
    Table,
)


class _Declaring:
    """Declares a subject's tables, row by row."""

    #: Whether a table with no ``notes`` of its own takes the subject's notes page.
    table_notes: ClassVar[bool] = True

    if TYPE_CHECKING:

        @classmethod
        def wiki_name(cls) -> str: ...

        @classmethod
        def notes_page(cls) -> str: ...

        def read(self, row: Drawn, name: str) -> object: ...

        def rows_of(self, table: Declared) -> list[Drawn]: ...


    def declare(self, name: str, table: Declared) -> dict[str, Json]:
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

    def _declare_data(self, table: Table[PageRow], rows: list[Any]) -> dict[str, Any]:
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
            out["values"] = self._values(table, rows, published_value)
        # Its at-level box, which the module's layout draws as a declared table's.
        if table.at_level and (box := self._at_level(table.at_level)):
            out["atLevel"] = box
            out["values"] = out.get("values", {}) | formula_values(box)
        out["rows"] = [self._data_row(table, row, at) for at, row in enumerate(rows, 1)]
        _publish_once(table, out)
        return out

    def _values(self, table: Table[PageRow], rows: list[Any],
                publish: Callable[[Any], Any] = said) -> dict[str, Any]:
        """A table's values: its method's, or each by its name, worked out from the rows.
        A data-only table's are published as its rows are (`published_value`)."""
        if isinstance(table.values, str):
            return dict(publish(getattr(self, table.values)()))
        out = {}
        for name, how in (table.values or {}).items():
            found: object = how
            if callable(how):
                found = how(rows)
            elif isinstance(how, str) and callable(getattr(type(self), how, None)):
                found = getattr(self, how)(rows)
            out[name] = publish(found)
        return out

    def _data_row(self, table: Table[PageRow], row: Any, position: int) -> dict[str, Any]:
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
            out[one] = ([published_value({name: entry_reader(entry, name) for name in fields}) for entry in entries_of(value, one)]
                        if fields else published_value(value))
        for one, how in table.computed.items():
            out[one] = published_value(how(row))
        for one, rule in table.files.items():
            out[one] = rule(row) if callable(rule) else rule.format_map(RowFields(read, row))
        return out

    def _declare_drawn(self, table: Declared, rows: list[Any]) -> dict[str, Any]:
        """A table drawn from the data page's own layout."""
        reader: Reader = self.read
        out: dict[str, Any] = {"key": table.key}
        if table.caption:
            out["caption"] = table.caption
        if isinstance(table, Board):
            out |= self._drawn_board(table, rows, reader)
        else:
            out |= self._drawn_table(table, rows, reader)
        out["rows"] = [self.publish_row(table, row, at) for at, row in enumerate(rows, 1)]
        if isinstance(table, Table):
            _publish_once(table, out)
        return out

    def _drawn_board(self, table: Board[PageRow], rows: list[Any], reader: Reader) -> dict[str, Any]:
        """A board's layout: its cards, the level box and the notes page."""
        out: dict[str, Any] = {}
        out |= _board(table)
        if table.at_level and (box := self._at_level(table.at_level)):
            out["atLevel"] = box
            out["values"] = formula_values(box)
        out["body"] = [part.declaration(reader, rows) for part in table.body]
        if table.notes:
            out["notes"] = {"page": self.notes_page(), "template": "TableNote"}
        return out

    def _drawn_table(self, table: Table[PageRow], rows: list[Any], reader: Reader) -> dict[str, Any]:
        """A table's layout: the options it changes, its values and notes, and its columns."""
        out: dict[str, Any] = {}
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

    def notes_of(self, table: Table[PageRow]) -> Notes | None:
        if table.notes is False or (table.notes is None and not self.table_notes):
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

    def publish_row(self, table: Declared, row: Any, position: int) -> dict[str, Any]:
        """One row's values: its key, every field its parts read, and its place."""
        read = self.reader_at(position)
        out: dict[str, Any] = {table.key: said(read(row, table.key))}
        for name in _row_fields(table):
            out[name] = said(read(row, name))
        for part in table.parts():
            part.publish(read, row, out)
        return out
