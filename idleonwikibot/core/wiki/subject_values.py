"""What a subject's tables publish beside their rows: computed and formula values, a row's
fields, notes, boards and pictures, and text repeated across rows published once."""

from __future__ import annotations

import functools
import json
import re
from collections.abc import Iterator, Mapping, Sequence
from typing import TYPE_CHECKING, Any

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.curves import PerLevel, fitted_curve
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import (
    Part,
    Reader,
    said,
)
from idleonwikibot.core.wiki.table import (
    Board,
    Declared,
    Notes,
    PageRow,
    Table,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.repos._core.overrides import load

if TYPE_CHECKING:
    from idleonwikibot.core.wiki.subject_declare import _Declaring


def computed_values(subject: _Declaring, table: Table[PageRow], rows: Sequence[Any]) -> dict[str, Any]:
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


def published_value(value: Any) -> Any:
    """A data-only row's value as the data page carries it: a fitted curve as its
    data, the game's text as ``said`` reads it, a whole float as an integer.
    **A plain string stays as the subject wrote it**: a row's text is already
    cleaned, and an identifier (``Gallery.PodiumsOwned_Lv2``) keeps its underscores."""
    if isinstance(value, str):
        return value
    if isinstance(value, Mapping):
        return {str(key): published_value(one) for key, one in value.items()}
    if isinstance(value, (list, tuple)):
        return [published_value(one) for one in value]
    if isinstance(value, PerLevel):
        return value.published()
    if isinstance(value, LevelCurve):
        drawn = fitted_curve(value)
        return None if drawn is None else drawn.published()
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


def _row_fields(table: Declared) -> list[str]:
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


def _publish_once(table: Table[PageRow], out: dict[str, Any]) -> None:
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


def _board(board: Board[PageRow]) -> dict[str, Any]:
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


def _pictured(subject: str, name: str, table: Table[PageRow], rows: list[dict[str, Any]]) -> None:
    """Sets each row's file the picture override names for it."""
    for row in rows:
        row.update(_table_pictures().get((subject, name, str(row.get(table.key))), {}))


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
