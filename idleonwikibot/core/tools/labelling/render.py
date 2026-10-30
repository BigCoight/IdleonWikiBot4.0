"""The source of a new table's model, repository and test, from its labels.

The repository's ``build()`` is the one its shape generates (:mod:`.builds`),
so reopening it later finds that shape and offers its key again. Each level of
the shape is a field of the model, filled by ``from_row``. The test carries the
smallest section that holds row 0 of the real one, as a literal, and asserts
each field's value on it, written out from the row rather than computed by the
model under test.
"""

from __future__ import annotations

import json
import textwrap
from typing import Any

from idleonwikibot.core.text import snake
from idleonwikibot.core.tools.labelling import shapes
from idleonwikibot.core.tools.labelling.builds import build
from idleonwikibot.core.tools.labelling.labels import ColumnLabel, TableLabels

#: The project's line length, which every rendered line respects.
WIDTH = 90

#: The types `models.types` declares; ``str`` needs no import.
IMPORTED_TYPES = ("Count", "DisplayText", "Flag", "Numeric")


def comment(text: str, indent: str = "    ") -> list[str]:
    """A ``#:`` comment, wrapped to the line length."""
    return textwrap.wrap(
        text, WIDTH, initial_indent=f"{indent}#: ", subsequent_indent=f"{indent}#: "
    )


def docstring(text: str, indent: str = "    ") -> str:
    """A one-paragraph docstring, wrapped to the line length."""
    lines = textwrap.wrap(f'"""{text}', WIDTH - len(indent))
    if len(lines[-1]) + 3 <= WIDTH - len(indent):
        lines[-1] += '"""'
    else:
        lines.append('"""')
    return "\n".join(f"{indent}{line}" for line in lines)


def field_line(one: ColumnLabel) -> str:
    """The declaration of one column: ``name: Type = column(n, ...)``."""
    arguments = [str(one.index)]
    if one.asked:
        arguments.append("asked=True")
    if one.refers:
        arguments.append(f'refers="{one.refers}"')
    return f"    {one.name}: {one.type} = column({', '.join(arguments)})"


def model_source(labels: TableLabels) -> str:
    """The model module."""
    used = sorted({one.type for one in labels.exported()} & set(IMPORTED_TYPES))
    imports = (
        f"from idleonwikibot.models._core.types import {', '.join(used)}\n" if used else ""
    )
    fields = level_lines(labels)
    for one in labels.exported():
        fields.extend(comment(one.comment))
        fields.append(field_line(one))
    meta = [f"        width = {labels.width}"]
    if labels.key:
        meta.append(f'        match_on = "{labels.key}"')
    return (
        f'"""One row of `{labels.section}`."""\n\n'
        "from __future__ import annotations\n\n"
        "from idleonwikibot.models._core.base import Model\n"
        "from idleonwikibot.models._core.columns import column\n"
        f"{imports}\n\n"
        f"class {labels.name}(Model):\n"
        f"{docstring(labels.about)}\n\n"
        + "\n".join(fields)
        + "\n\n    class Meta:\n"
        + "\n".join(meta)
        + "\n"
    )


def level_lines(labels: TableLabels) -> list[str]:
    """The fields the shape's levels fill: a position, or a dict's key."""
    shape = labels.shape
    if shape.preset == "dict":
        return [*comment(f"The row's key in `{labels.section}`."), f"    {shape.levels[0]}: str"]
    if shape.preset != "nested":
        return []
    lines = []
    for depth, name in enumerate(shape.levels, 1):
        lines.extend(comment(f"The row's position at level {depth} of {len(shape.levels)}."))
        lines.append(f"    {name}: int")
    return lines


def never_shown_block(labels: TableLabels) -> list[str]:
    """The repository's ``never_shown`` declaration; empty where there is none."""
    if not labels.never_shown:
        return []
    lines = ["    never_shown = ("]
    for row in labels.never_shown:
        lines.append(
            f"        NeverShown({json.dumps(row.field)}, {json.dumps(row.value)}, "
            f"{json.dumps(row.reason)}),"
        )
    lines.append("    )")
    return lines


def repository_source(labels: TableLabels) -> str:
    """The repository module, with the ``build()`` its shape generates."""
    module = snake(labels.name)
    made = build(labels)
    imports = [
        *_import(f"idleonwikibot.models.{labels.area}.{module}", labels.name),
        "from idleonwikibot.repos._core.base import Repository",
        "from idleonwikibot.repos._core.places import Place",
        *made.imports,
    ]
    if labels.never_shown:
        imports.append("from idleonwikibot.repos._core.never_shown import NeverShown")
    body = [
        f"class {labels.repository}(Repository[{labels.name}]):",
        *([] if made.declares else [f'    sections = ("{labels.section}",)']),
        f'    place = Place("{labels.system}")',
        *made.attributes,
        *never_shown_block(labels),
        *(["", *made.method] if made.method else []),
    ]
    constants = "\n".join(made.constants) + "\n\n\n" if made.constants else ""
    return (
        f'"""Every row of `{labels.section}`."""\n\n'
        "from __future__ import annotations\n\n"
        + "\n".join(imports)
        + "\n\n"
        + ("\n" + constants if constants else "\n")
        + "\n".join(_fit(line) for line in body)
        + "\n"
    )


def expected(one: ColumnLabel, value: Any) -> str:
    """The assertion's right-hand side for one field on row 0, written from the cell."""
    raw = str(value)
    if one.type == "Count":
        return str(int(float(raw)))
    if one.type == "Numeric":
        return repr(float(raw))
    if one.type == "Flag":
        return "True" if raw == "1" else "False"
    return json.dumps(raw, ensure_ascii=False)


def test_source(labels: TableLabels, data: Any) -> str:
    """The test module: the smallest section holding row 0, and every field read from it."""
    module = snake(labels.name)
    held = shapes.fixture(data, labels.shape)
    first = shapes.rows(held, labels.shape)[0]
    asserts = [
        f"    assert row.{name} == {json.dumps(place, ensure_ascii=False)}"
        for name, place in zip(labels.shape.levels, first.place, strict=False)
    ]
    for one in labels.exported():
        target = f"row.{one.name}.raw" if one.type == "DisplayText" else f"row.{one.name}"
        operator = "is" if one.type == "Flag" else "=="
        asserts.append(f"    assert {target} {operator} {expected(one, first.cells[one.index])}")
    lines = [
        f'"""What `{labels.section}` rows mean."""',
        "",
        "from __future__ import annotations",
        "",
        "import json",
        "from pathlib import Path",
        "",
        *_import(f"idleonwikibot.repos.{labels.area}.{module}_repo", labels.repository),
        "from idleonwikibot.repos._core.version import Version",
        "",
        "#: The smallest section holding row 0 of the real one, verbatim.",
        f"SECTION = {json.dumps(held, ensure_ascii=False)}",
        "",
        "",
        "def test_row_0_reads_as_labelled(tmp_path: Path) -> None:",
        '    directory = tmp_path / "1.00"',
        "    directory.mkdir(parents=True)",
        f'    (directory / "{labels.section}.json").write_text(json.dumps(SECTION), encoding="utf-8")',
        "",
        f'    rows = {labels.repository}.load(Version("1.00", tmp_path)).as_list',
        "",
        "    assert len(rows) == 1",
        "    row = rows[0]",
        *asserts,
    ]
    return "\n".join(_fit(line) for line in lines) + "\n"


def _import(module: str, name: str) -> list[str]:
    """One import, wrapped in parentheses where it would pass the line length."""
    line = f"from {module} import {name}"
    return [line] if len(line) <= WIDTH else [f"from {module} import (", f"    {name},", ")"]


def _fit(line: str) -> str:
    """A rendered line too long for the project's width, marked for ruff to allow."""
    return line if len(line) <= WIDTH else f"{line}  # noqa: E501"


__all__ = [
    "comment",
    "field_line",
    "model_source",
    "repository_source",
    "snake",
    "test_source",
]
