"""A subject as a draft: the choices a person makes, as JSON, and what they make.

A draft names a subject, its tables (each a repository, a key and options) and
each table's columns (a kind, a heading, a field and the kind's options, typed
by :mod:`core.wiki.draft_schema`). Two things are made from one draft, and
from nothing else:

- :func:`subject_class`, the live subject, whose data page the preview renders;
- ``draft_source.module_source``, the Python ``new-subject`` writes.

**Both read the same decoded draft**, so what the preview drew is what the
written file publishes; a test builds both from one draft and compares their
data pages.

**A field may be a record's sub-field**, written ``scaling.x1``. It is
published under ``scaling_x1`` with ``value=lambda row: None if row.scaling is
None else row.scaling.x1``, so a record no kind can publish as it stands is
drawn without a hand method, and a row without the record has no value there.
Inside a ``list_of``'s ``each`` a field names the entry's own field.

A table over a fact's own repository (``<Model>Facts``, a
``repos._core.published.OneRowFacts``) names its class like any other.

**A draft refuses what it cannot make**: an unknown kind or option, a missing
required option, a value of the wrong type, each a ``ValueError`` naming the
table and column. Nothing is guessed.
"""

from __future__ import annotations

import dataclasses
import json
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.draft_rows import live_row
from idleonwikibot.core.wiki.draft_schema import KINDS, TABLE, Option, options_of
from idleonwikibot.core.wiki.part import Field, Noted, Part
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core import registry
from idleonwikibot.repos._core.base import Repository


@dataclass
class ColumnDraft:
    """One drafted column, or a part inside one: a kind, a heading, a field, options."""

    kind: str
    head: str | None = None
    field: str | None = None
    options: dict[str, Any] = dataclasses.field(default_factory=dict)
    #: Row 0's value, written beside the column in the file.
    sample: str = ""

    @classmethod
    def of(cls, data: Mapping[str, Any]) -> ColumnDraft:
        return cls(str(data["kind"]), data.get("head"), data.get("field"),
                   dict(data.get("options") or {}), str(data.get("sample") or ""))

    def as_json(self) -> dict[str, Any]:
        out: dict[str, Any] = {"kind": self.kind, "head": self.head, "field": self.field}
        if self.options:
            out["options"] = self.options
        if self.sample:
            out["sample"] = self.sample
        return out


@dataclass
class TableDraft:
    """One drafted table: its name on the data page, repository, key, columns, options."""

    name: str
    repo: str
    key: str
    columns: list[ColumnDraft]
    options: dict[str, Any] = dataclasses.field(default_factory=dict)
    #: Fields no kind draws as they stand (a mapping of records), named in the file.
    left_out: list[str] = dataclasses.field(default_factory=list)

    @classmethod
    def of(cls, data: Mapping[str, Any]) -> TableDraft:
        return cls(str(data["name"]), str(data["repo"]), str(data["key"]),
                   [ColumnDraft.of(one) for one in data.get("columns") or []],
                   dict(data.get("options") or {}), [str(one) for one in data.get("left_out") or []])

    def as_json(self) -> dict[str, Any]:
        out = {"name": self.name, "repo": self.repo, "key": self.key,
               "options": self.options, "columns": [one.as_json() for one in self.columns]}
        if self.left_out:
            out["left_out"] = self.left_out
        return out


@dataclass
class SubjectDraft:
    """A whole draft: the subject's class name, the build it was drafted on, its tables."""

    name: str
    build: str
    tables: list[TableDraft]

    @classmethod
    def of(cls, data: Mapping[str, Any]) -> SubjectDraft:
        name = str(data.get("name") or "")
        if not name.isidentifier() or not name[0].isupper():
            raise ValueError(f"{name!r} is not a class name; give it in CamelCase, as the wiki's module is named")
        tables = [TableDraft.of(one) for one in data.get("tables") or []]
        if not tables:
            raise ValueError(f"{name}: a subject needs a table")
        return cls(name, str(data.get("build") or ""), tables)

    @classmethod
    def read(cls, path: Path) -> SubjectDraft:
        return cls.of(json.loads(path.read_text(encoding="utf-8")))

    def as_json(self) -> dict[str, Any]:
        return {"name": self.name, "build": self.build, "tables": [one.as_json() for one in self.tables]}

    def write(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.as_json(), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    def repositories(self) -> list[type[Repository[Any]]]:
        """Each table's repository, by name.

        Raises:
            ValueError: Naming a repository the registry does not hold.
        """
        found = []
        for table in self.tables:
            try:
                found.append(registry.by_name(table.repo))
            except KeyError as error:
                raise ValueError(f"{self.name}.{table.name}: no repository {table.repo!r}") from error
        return found


# ----------------------------------------------------------------------
# a draft's values, decoded and written


def published_as(path: str) -> str:
    """The field a sub-field path is published under: ``scaling.x1`` is ``scaling_x1``."""
    return path.replace(".", "_")


def _reader(path: str) -> Callable[[Any], Any]:
    names = path.split(".")

    def read(row: Any) -> Any:
        for name in names:
            if row is None:
                return None
            row = getattr(row, name)
        return row

    return read


def _where(where: str, name: str, option: Option, value: Any) -> ValueError:
    return ValueError(f"{where}: {name} takes a {option.type}, not {value!r}")


def decode(where: str, name: str, option: Option, value: Any) -> Any:
    """One option's JSON as the kind or table takes it."""
    kind = option.type
    if kind in ("part", "parts", "part_map"):
        if kind == "part":
            return build_part(ColumnDraft.of(value), f"{where}.{name}")
        if kind == "parts":
            return [build_part(ColumnDraft.of(one), f"{where}.{name}") for one in value]
        return {k: build_part(ColumnDraft.of(v), f"{where}.{name}") if isinstance(v, Mapping) else v
                for k, v in value.items()}
    if isinstance(value, Mapping) and kind in ("value", "target") and set(value) == {"field"}:
        return Field(str(value["field"]))
    if isinstance(value, Mapping) and kind in ("target", "noted"):
        return Noted(**{"arg": value.get("noted"), **{k: v for k, v in value.items() if k != "noted"}})
    if kind == "record" and isinstance(value, Mapping):
        assert option.record is not None
        made = {k: tuple(tuple(one) for one in v) if k == "outputs" and isinstance(v, list) else v
                for k, v in value.items()}
        try:
            return option.record(**made)
        except TypeError as error:
            raise ValueError(f"{where}: {name}: {error}") from error
    if kind == "rows":
        return [list(one) for one in value]
    if kind in ("field", "text") and not isinstance(value, (str, bool)):
        raise _where(where, name, option, value)
    if kind == "bool" and not isinstance(value, bool):
        raise _where(where, name, option, value)
    if kind == "int" and (isinstance(value, bool) or not isinstance(value, int)):
        raise _where(where, name, option, value)
    return value


def split_options(draft: ColumnDraft, where: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """A column's options, checked: those its call takes positionally, and the rest."""
    try:
        known = options_of(draft.kind)
    except KeyError as error:
        raise ValueError(f"{where}: {error.args[0]}") from error
    unknown = set(draft.options) - set(known)
    if unknown:
        raise ValueError(f"{where}: {draft.kind} takes no option {', '.join(sorted(unknown))}")
    missing = [name for name, one in known.items() if one.required and name not in draft.options]
    if missing:
        raise ValueError(f"{where}: {draft.kind} needs {', '.join(missing)}")
    positional = {"template": ("template", "args"), "list_of": ("each",)}.get(draft.kind, ())
    return ({k: draft.options[k] for k in positional if k in draft.options},
            {k: v for k, v in draft.options.items() if k not in positional})


def build_part(draft: ColumnDraft, where: str) -> Part:
    """The live part a drafted column makes.

    Raises:
        ValueError: Naming ``where``, for a kind, option or value the draft cannot make.
    """
    first, rest = split_options(draft, where)
    known = options_of(draft.kind)
    kw = {name: decode(where, name, known[name], value) for name, value in rest.items()}
    path = draft.field
    if path and "." in path:
        kw["value"] = _reader(path)
        path = published_as(path)
    make = getattr(col, draft.kind)
    named = kw.pop("named", None) or {}
    try:
        made: Part
        if draft.kind == "picture":
            made = make(draft.head, **kw)
        elif draft.kind == "note":
            made = make(draft.head if draft.head is not None else "Notes", **kw)
        elif draft.kind == "template":
            made = make(draft.head, first["template"], *(first.get("args") or []), field=path, **kw, **named)
        elif draft.kind == "list_of":
            made = make(draft.head, path or "", decode(where, "each", known["each"], first["each"]), **kw)
        elif draft.kind == "spread":
            made = make(path or "", **kw)
        else:
            made = make(draft.head, path, **kw)
    except TypeError as error:
        raise ValueError(f"{where}: {error}") from error
    return made


def table_options(table: TableDraft, where: str) -> dict[str, Option]:
    unknown = set(table.options) - set(TABLE)
    if unknown:
        raise ValueError(f"{where}: a table takes no option {', '.join(sorted(unknown))}")
    return {name: TABLE[name] for name in table.options}


def subject_class(draft: SubjectDraft) -> type[Subject]:
    """The live subject a draft makes, named as the draft names it.

    Raises:
        ValueError: Naming the table and column, for anything the draft cannot make.
    """
    body: dict[str, Any] = {"__module__": __name__, "__doc__": f"{draft.name}, from a draft."}
    for table, repo in zip(draft.tables, draft.repositories(), strict=True):
        where = f"{draft.name}.{table.name}"
        known = table_options(table, where)
        options = {name: decode(where, name, known[name], value) for name, value in table.options.items()}
        if not table.columns:
            raise ValueError(f"{where}: a drafted table needs a column")
        columns = [build_part(one, f"{where}[{at}]") for at, one in enumerate(table.columns)]
        try:
            row = live_row(draft.name, table.name, repo.model_class())
            body[table.name] = Table(repo, key=table.key, row=row, columns=columns, **options)
        except TypeError as error:
            raise ValueError(f"{where}: {error}") from error
    return type(draft.name, (Subject,), body)


def kinds() -> Sequence[str]:
    """The kinds a draft may name, in the guide's order."""
    return list(KINDS)


__all__ = [
    "ColumnDraft", "SubjectDraft", "TableDraft", "build_part", "decode", "kinds", "published_as",
    "split_options", "subject_class", "table_options",
]
