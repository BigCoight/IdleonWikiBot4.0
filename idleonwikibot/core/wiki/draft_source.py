"""A draft as the Python ``new-subject`` writes: the same choices :func:`subject_class` builds.

Every function here mirrors one in :mod:`core.wiki.subject_draft` that builds
the live object, and reads the draft through the same checks (``split_options``,
``table_options``), so a draft the builder previews is a file that publishes
the same data page. A test writes the file for a draft, runs it, and compares
the two pages.

Strings are written in double quotes, as the subjects write them; a value
read from each row is ``col.Field(...)``; a sub-field is a lambda that is None
where a record on the way is.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.text import snake
from idleonwikibot.core.wiki.draft_rows import (
    row_name,
    row_source,
    view_name,
    view_source,
)
from idleonwikibot.core.wiki.draft_schema import TABLE, Option, options_of
from idleonwikibot.core.wiki.subject_draft import (
    ColumnDraft,
    SubjectDraft,
    TableDraft,
    published_as,
    split_options,
    subject_class,
    table_options,
)
from idleonwikibot.repos._core.base import Repository


def reader_source(path: str) -> str:
    """The lambda :func:`_reader` is, as the file writes it: None where a record on the way is."""
    names = path.split(".")
    steps = [".".join(["row", *names[:at]]) for at in range(1, len(names))]
    guard = " or ".join(f"{one} is None" for one in steps)
    return f"lambda row: None if {guard} else row.{path}"


def repo_reference(repo: type[Repository[Any]]) -> tuple[str, list[str]]:
    """How the file names a repository, and the imports that takes."""
    return repo.__name__, [f"from {repo.__module__} import {repo.__name__}"]


def py(value: Any) -> str:
    """A JSON value as Python source, strings in double quotes as the subjects write them."""
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "[" + ", ".join(py(one) for one in value) + "]"
    if isinstance(value, tuple):
        return "(" + "".join(f"{py(one)}, " for one in value).rstrip() + ")"
    if isinstance(value, Mapping):
        return "{" + ", ".join(f"{py(k)}: {py(v)}" for k, v in value.items()) + "}"
    return repr(value)


def source_of(option: Option, value: Any) -> str:
    """One option's JSON as the written Python says it."""
    kind = option.type
    if kind == "part":
        return part_source(ColumnDraft.of(value))
    if kind == "parts":
        return "[" + ", ".join(part_source(ColumnDraft.of(one)) for one in value) + "]"
    if kind == "part_map":
        return "{" + ", ".join(
            f"{py(k)}: {part_source(ColumnDraft.of(v)) if isinstance(v, Mapping) else py(v)}"
            for k, v in value.items()) + "}"
    if isinstance(value, Mapping) and kind in ("value", "target") and set(value) == {"field"}:
        return f"col.Field({py(str(value['field']))})"
    if isinstance(value, Mapping) and kind in ("target", "noted"):
        rest = "".join(f", {k}={py(v)}" for k, v in value.items() if k != "noted")
        return f"col.Noted({py(value.get('noted'))}{rest})"
    if kind == "record" and isinstance(value, Mapping):
        assert option.record is not None
        args = ", ".join(
            f"{k}={py(tuple(tuple(one) for one in v))}" if k == "outputs" and isinstance(v, list)
            else f"{k}={py(v)}"
            for k, v in value.items())
        return f"{option.record.__name__}({args})"
    return py(value)


def part_source(draft: ColumnDraft) -> str:
    """The Python that makes the same part as :func:`build_part`."""
    first, rest = split_options(draft, draft.kind)
    known = options_of(draft.kind)
    head = py(draft.head)
    path = draft.field
    reads = ""
    if path and "." in path:
        reads = f", value={reader_source(path)}"
        path = published_as(path)
    named = rest.pop("named", None) or {}
    kw = "".join(f", {name}={source_of(known[name], value)}" for name, value in rest.items()) + reads
    kw += "".join(f", {name}={py(value)}" for name, value in named.items())
    if draft.kind == "picture":
        return f"col.picture({head}{kw})"
    if draft.kind == "note":
        return f"col.note({head if draft.head is not None else py("Notes")}{kw})"
    if draft.kind == "template":
        args = "".join(f", {py(one)}" for one in first.get("args") or [])
        named = f", field={py(path)}" if path else ""
        return f"col.template({head}, {py(first['template'])}{args}{named}{kw})"
    if draft.kind == "list_of":
        return f"col.list_of({head}, {py(path or '')}, {source_of(known['each'], first['each'])}{kw})"
    if draft.kind == "spread":
        return f"col.spread({py(path or '')}{kw})"
    if path is None:
        return f"col.{draft.kind}({head}{kw})"
    return f"col.{draft.kind}({head}, {py(path)}{kw})"


def table_source(subject: str, table: TableDraft) -> str:
    """One table's declaration as the subject's module writes it: over its View, with its row model."""
    known = table_options(table, table.name)
    options = "".join(f", {name}={source_of(known[name], value)}" for name, value in table.options.items())
    lines = []
    if table.left_out:
        lines.append(f"            # Left out, no kind draws them as they stand: {', '.join(table.left_out)}")
    for one in table.columns:
        if one.sample:
            lines.append(f"            # Row 0: {one.sample!r}")
        lines.append(f"            {part_source(one)},")
    columns = "\n".join(lines)
    return (f"    {table.name} = Table(\n"
            f"        {view_name(subject, table.name)}, row={row_name(subject, table.name)}, key={py(table.key)}{options},\n"
            f"        columns=[\n{columns}\n        ],\n    )")


def records_used(draft: SubjectDraft) -> list[str]:
    """The table helpers (``Group``, ``Tabs``, ...) the written module imports."""
    used = {record.__name__
            for table in draft.tables for name, value in table.options.items()
            if isinstance(value, Mapping) and (record := TABLE[name].record if name in TABLE else None)}
    return sorted(used)


def module_source(draft: SubjectDraft, docstring: str, class_doc: str) -> str:
    """The subject's module: its row models at the top, then its tables over its Views.

    Raises:
        ValueError: As :func:`subject_class`, so nothing is written that would not build.
    """
    subject_class(draft)
    repos = draft.repositories()
    rows = [row_source(draft.name, table.name, repo.model_class()) for table, repo in zip(draft.tables, repos, strict=True)]
    imports = {line for _text, needed in rows for line in needed} | {"from idleonwikibot.core.wiki.row import Row"}
    imports.add(f"from {views_module(draft.name)} import {', '.join(view_name(draft.name, t.name) for t in draft.tables)}")
    helpers = records_used(draft)
    if helpers:
        imports.add(f"from idleonwikibot.core.wiki.table import {', '.join(helpers)}")
    body = "\n\n".join(table_source(draft.name, table) for table in draft.tables)
    written_rows = "\n\n".join(text for text, _needed in rows)
    return (f'"""{docstring}\n"""\n\nfrom __future__ import annotations\n\n'
            "from idleonwikibot.core.wiki import columns as col\n"
            "from idleonwikibot.core.wiki.subject import Subject, Table\n"
            + "\n".join(sorted(imports))
            + f'\n\n\n{written_rows}\n\nclass {draft.name}(Subject):\n    """{class_doc}"""\n\n{body}\n')


def views_module(subject: str) -> str:
    """Where a drafted subject's Views are written: ``idleonwikibot.repos.<subject>_page_views``."""
    return f"idleonwikibot.repos.{snake(subject)}_page_views"


def views_source(draft: SubjectDraft) -> str:
    """The drafted subject's View module."""
    pairs = [(table.name, repo) for table, repo in zip(draft.tables, draft.repositories(), strict=True)]
    return view_source(draft.name, pairs)


__all__ = ["module_source", "part_source", "py", "reader_source", "records_used", "repo_reference",
           "source_of", "table_source", "views_module", "views_source"]
