"""A subject module's first version: its tables' layouts, written from the subject's declaration.

``Module:<Subject>`` lays out the tables its data page holds: a Lua table of
layouts handed to ``T.subject`` (``Module:GameTable/doc``). **The bot writes a
module once, from the declaration the subject has now, and never rewrites it**:
the wiki maintains it after. What the declaration holds that is data (the rows,
the key, the filters, the fields, the notes, the values) stays on the data page.

``module_source`` returns the module's text; ``wiki-module`` writes it.
"""

from __future__ import annotations

import math
import re
from collections.abc import Mapping, Sequence
from typing import Any

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.part import Part
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.subject_values import value_name

#: What a declaration holds that is data: kept on the data page, out of the layout.
DATA = frozenset({"key", "rows", "filters", "range", "fields", "constant", "shared", "notes", "values"})

#: Options the data page names in camel case, which a layout writes in snake case.
SNAKE = {"atLevel": "at_level", "pageInput": "page_input", "levelBox": "level_box"}

#: A line's length past which a table is written over several lines.
WIDTH = 110

IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
RESERVED = frozenset({
    "and", "break", "do", "else", "elseif", "end", "false", "for", "function", "goto", "if", "in", "local", "nil",
    "not", "or", "repeat", "return", "then", "true", "until", "while",
})


def layouts(built: Subject) -> dict[str, dict[str, Json]]:
    """Each table's layout: its declaration without the data, in the module's names.

    A box's formulas are data: each output reads its formula from the table's
    values (``{ value = 'exp_to_next_lv' }``), which the data page publishes.
    """
    out: dict[str, dict[str, Json]] = {}
    for name, table in built.tables().items():
        declared = built.declare(name, table)
        layout: dict[str, Json] = {SNAKE.get(key, key): value for key, value in declared.items() if key not in DATA}
        box = layout.get("at_level")
        if isinstance(box, dict) and box:
            outputs: list[Json] = [_reading_its_formula(one) for one in _items(box.get("outputs"))]
            merged: dict[str, Json] = {**box, "outputs": outputs}
            layout["at_level"] = merged
        # What the declaration works out from the rows is read from the values.
        values = declared.get("values")
        computed = values if isinstance(values, dict) else {}
        for column in _items(layout.get("columns")):
            if not isinstance(column, dict):
                continue
            if f"{column.get('id')}_head" in computed:
                column["head"] = {"value": f"{column.get('id')}_head"}
            if column.get("kind") == "spread" and f"{column.get('id')}_heads" in computed:
                column["heads"] = {"value": f"{column.get('id')}_heads"}
        for option in ("head_rows", "intro", "footer"):
            if option in computed and option in layout:
                layout[option] = {"value": option}
        out[name] = layout
    return out


def _items(value: Json) -> list[Json]:
    """A declaration's list, or none where it holds none."""
    return value if isinstance(value, list) else []


def _reading_its_formula(output: Json) -> Json:
    """A box's output with its formula read from the table's values, by the output's name."""
    if not isinstance(output, list) or not output or not isinstance(output[0], str):
        return output
    return [output[0], {"value": value_name(output[0])}, *output[2:]]


def headings_from_data(table: Any) -> list[str]:
    """The ids of a table's columns whose heading the subject computes from its
    rows: written into a first version as the build had it, to be read from
    the table's values instead."""
    if not isinstance(table, Table):
        return []
    return [str(part.id) for part in table.columns if isinstance(part, Part) and callable(part.head)]


def module_source(built: Subject) -> str:
    """The text of ``Module:<Subject>``'s first version."""
    name = built.wiki_name()
    found = layouts(built)
    lines = [
        f"-- Module:{name}: lays out the tables of Module:{name}/data.json.",
        "--",
        "-- IdleonWikiBot writes the data page from the game's own files: the rows, and",
        "-- nothing about how they look. This module is the wiki's: it says how each",
        "-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how",
        "-- to change a table, with worked examples; Module:GameTable/doc lists every",
        "-- option.",
        "--",
        f"-- An article draws a table with {{{{#invoke:{name}|<table>}}}}. The tables: "
        f"{', '.join(found)}.",
        "",
        "local T = require('Module:GameTable')",
        "",
        "local layout = {}",
    ]
    declared = built.tables()
    for table, layout in found.items():
        lines.append("")
        computed = headings_from_data(declared[table])
        if computed:
            lines.append(f"-- The headings of {', '.join(computed)} were computed from the data: read them "
                         "from T.values.")
        lines.append(f"{_target(table)} = {lua(layout)}")
    lines += ["", f"return T.subject({_string(name)}, layout)", ""]
    return "\n".join(lines)


def module_doc(built: Subject) -> str:
    """The text of ``Module:<Subject>/doc``, shown above the module's code: what the
    module is, and links to the help, the reference and the notes page."""
    name = built.wiki_name()
    rows = [f"|-\n| {table} || <code><nowiki>{{{{#invoke:{name}|{table}}}}}</nowiki></code>" for table in built.tables()]
    return "\n".join([
        f"This module lays out the tables of [[Module:{name}/data.json]], which IdleonWikiBot writes from the "
        "game's files. The module is the wiki's: edit it to change how a table looks.",
        "",
        "* How to change a table, with worked examples: [[Help:Bot Data/Modules]]",
        "* Every option and helper: [[Module:GameTable/doc]]",
        f"* Notes on single rows: [[{built.notes_page()}]]",
        "",
        '{| class="wikitable"',
        "! Table !! On a page",
        *rows,
        "|}",
        "",
    ])


def _target(name: str) -> str:
    return f"layout.{name}" if _is_name(name) else f"layout[{_string(name)}]"


def _is_name(key: str) -> bool:
    return bool(IDENTIFIER.match(key)) and key not in RESERVED


def _string(text: str) -> str:
    """A Lua string literal: quoted where the text allows, a long bracket otherwise."""
    if "\n" not in text and "\r" not in text:
        if "'" not in text:
            return "'" + text.replace("\\", "\\\\") + "'"
        if '"' not in text:
            return '"' + text.replace("\\", "\\\\") + '"'
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    marks = "=" * level
    # A newline straight after the opening bracket is dropped by Lua: write it twice.
    return f"[{marks}[" + ("\n" if text.startswith("\n") else "") + text + f"]{marks}]"


def _scalar(value: Any) -> str:
    if value is None:
        return "nil"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError(f"{value!r} cannot be written in a layout")
        return repr(value)
    if isinstance(value, str):
        return _string(value)
    raise TypeError(f"{type(value).__name__} cannot be written in a layout")


def lua(value: Any, indent: int = 0) -> str:
    """A value as a Lua literal, a table on one line where it fits, else one entry a line."""
    if isinstance(value, Mapping):
        entries = [f"{key if _is_name(key) else '[' + _string(key) + ']'} = {lua(one, indent + 1)}"
                   for key, one in value.items() if one is not None]
    elif isinstance(value, Sequence) and not isinstance(value, str):
        entries = [lua(one, indent + 1) for one in value]
    else:
        return _scalar(value)
    if not entries:
        return "{}"
    inline = "{ " + ", ".join(entries) + " }"
    if "\n" not in inline and len(inline) + 4 * indent <= WIDTH:
        return inline
    pad = "    " * (indent + 1)
    return "{\n" + "".join(f"{pad}{entry},\n" for entry in entries) + "    " * indent + "}"


__all__ = ["DATA", "SNAKE", "layouts", "lua", "module_doc", "module_source"]
