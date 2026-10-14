"""A subject's first draft, guessed from its repositories: a column per field, row 0 beside each.

**A column's kind is a first guess, from the field's type**, and marked as one:
a count or a number is an amount, a text the game writes is game text, a list a
list. Whether an amount is a chance, a price written in full or a level is
read off the value beside it, which is the part only a person can do.

**A record is opened, never published as it stands.** A field holding a
record becomes one column per sub-field (``scaling.x1``, published as
``scaling_x1``); a list of records one ``list_of`` drawing each entry's
fields in turn. A field no kind draws as it stands (a mapping of records, a
list of lists of records, a model holding itself past :data:`DEPTH`) has no
column and is named in the table's ``left_out``.

**A key is a plain field**: never a list of records or a record, which a note
cannot name. A repository whose every field is a record is refused.
"""

from __future__ import annotations

import re
import types
import typing
from collections.abc import Sequence
from typing import Any

from pydantic import BaseModel

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_draft import ColumnDraft, TableDraft
from idleonwikibot.repos.base import Repository


def snake(name: str) -> str:
    """``GuildBonus`` as a module or table name: ``guild_bonus``."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def spaced(name: str) -> str:
    """``GuildBonus`` as words: ``Guild Bonus``."""
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)


#: How many characters of row 0's value the comment beside a column shows.
CELL_LIMIT = 40


#: Field names whose text is a description: drawn as game text, not a plain word.
PROSE = ("desc", "description", "text", "bonus", "effect", "info", "hint")


#: How deep records inside records are opened; a model that holds itself stops here.
DEPTH = 3


def kind_of(annotation: Any, field: str) -> str:
    """The first guess at a field's column kind, from its type."""
    names = {getattr(one, "__name__", str(one)) for one in _flat(annotation)}
    if names & {"list", "tuple", "Sequence"}:
        return "list_of"
    if "LevelCurve" in names:
        return "per_level"
    if names & {"int", "float"}:
        return "amount"
    if names & {"bool"}:
        return "plain"
    return "text" if field in PROSE or field.endswith(PROSE) else "plain"


def _flat(annotation: Any) -> list[Any]:
    """An annotation's types, unions and ``Annotated`` unwrapped."""
    origin = typing.get_origin(annotation)
    if origin is typing.Annotated:
        return _flat(typing.get_args(annotation)[0])
    if origin in (typing.Union, types.UnionType):
        return [one for arg in typing.get_args(annotation) for one in _flat(arg)]
    if origin is not None:
        return [origin]
    return [annotation]


def sample(value: Any) -> str:
    text = str(getattr(value, "raw", value)).replace("\n", " ")
    return text if len(text) <= CELL_LIMIT else text[: CELL_LIMIT - 1] + "…"


def _bare(annotation: Any) -> Any:
    """An annotation without ``Annotated`` and without ``None`` in a union."""
    origin = typing.get_origin(annotation)
    if origin is typing.Annotated:
        return _bare(typing.get_args(annotation)[0])
    if origin in (typing.Union, types.UnionType):
        left = [one for one in typing.get_args(annotation) if one is not type(None)]
        return _bare(left[0]) if len(left) == 1 else annotation
    return annotation


def _element(annotation: Any) -> Any:
    """A list's entry type, or None for a type that is not a list."""
    bare = _bare(annotation)
    if typing.get_origin(bare) in (list, tuple, Sequence) and typing.get_args(bare):
        return typing.get_args(bare)[0]
    return None


def _record(annotation: Any) -> type[BaseModel] | None:
    """The record a type is, where it is one; a level curve is a kind of its own."""
    bare = _bare(annotation)
    if isinstance(bare, type) and issubclass(bare, BaseModel) and bare.__name__ != "LevelCurve":
        return bare
    return None


def _holds_record(annotation: Any) -> bool:
    """Whether a type holds a record anywhere, a level curve included."""
    bare = _bare(annotation)
    return (isinstance(bare, type) and issubclass(bare, BaseModel)) or any(
        _holds_record(one) for one in typing.get_args(bare))


def _guess(name: str, annotation: Any, value: Any, head: str | None, depth: int = 0) -> list[ColumnDraft]:
    """The first-guess columns for one field: one, or one per sub-field of a record, at any depth.

    A list of plain values draws each as it stands; a list of records draws
    each entry's fields in turn, a space between them. A field no kind draws
    as it stands (a mapping of records, a list of lists of records, a model
    holding itself) has no column.
    """
    element = _element(annotation)
    if element is not None:
        first = value[0] if value else None
        each = _each(element, first, depth)
        if each is None:
            return []
        return [ColumnDraft("list_of", head, name, {"each": each}, sample(first if first is not None else value))]
    record = _record(annotation)
    if record is None:
        if _holds_record(annotation) and kind_of(annotation, name) != "per_level":
            return []
        kind = kind_of(annotation, name.rsplit(".", 1)[-1])
        # A union holding a list among plain types: the value is drawn as it stands.
        return [ColumnDraft("plain" if kind == "list_of" else kind, head, name, sample=sample(value))]
    if depth >= DEPTH:
        return []
    return [one for sub, info in _subs(record)
            for one in _guess(f"{name}.{sub}", info.annotation, getattr(value, sub, None),
                              f"{head} {sub.replace('_', ' ').title()}" if head else None, depth + 1)]


def _subs(record: type[BaseModel]) -> list[tuple[str, Any]]:
    return [(sub, info) for sub, info in record.model_fields.items() if not sub.startswith("_")]


def _each(element: Any, first: Any, depth: int) -> dict[str, Any] | None:
    """How a list draws each entry (a part's JSON); None where no kind can."""
    if _element(element) is not None:
        return None
    record = _record(element)
    if record is None:
        return None if _holds_record(element) else {"kind": kind_of(element, "")}
    if depth >= DEPTH:
        return None
    parts = [one.as_json() for sub, info in _subs(record)
             for one in _guess(sub, info.annotation, getattr(first, sub, None), None, depth + 1)]
    if not parts:
        return None
    for one in parts[1:]:
        one["options"] = {"before": " ", **one.get("options", {})}
    if parts[1:]:
        return {**parts[0], "options": {**parts[0].get("options", {}), "then": parts[1:]}}
    return parts[0]


def draft_table(subject: str, repo: type[Repository[Any]], source: Source) -> TableDraft:
    """One table over one repository: a column per model field, row 0 beside each.

    Raises:
        ValueError: For a repository with no rows on the build, or no plain
            field to key them by (every field a record).
    """
    model = repo.model_class()
    rows = [one for _key, one in source.repo(repo).items()]
    if not rows:
        raise ValueError(f"{repo.__name__} has no rows on this build; declare it by hand")
    first = rows[0]
    fields = {name: info for name, info in model.model_fields.items() if not name.startswith("_")}
    # A key names a row, so it is a plain value: never a list or a record.
    free = [name for name, info in fields.items() if not _holds_record(info.annotation)]
    plain = [name for name in free if kind_of(fields[name].annotation, name) in ("plain", "amount", "text")] or free
    if not plain:
        raise ValueError(f"{repo.__name__} has no plain field to key its rows by; declare it by hand")
    key = "name" if "name" in plain else plain[0]
    # The key first: it names the row, and a card leads with its name.
    ordered = [key, *(name for name in fields if name != key)]
    columns, left_out = [], []
    for name in ordered:
        if name.startswith(("filler", "unread_")):
            continue
        guessed = _guess(name, fields[name].annotation, getattr(first, name), name.replace("_", " ").title())
        columns += guessed
        if not guessed:
            left_out.append(name)
    thing = model.__name__.removeprefix(subject) or model.__name__
    table = snake(thing)
    table = table if table.isidentifier() else "rows"
    return TableDraft(table, repo.__name__, key, columns,
                      {"caption": spaced(table.title().replace("_", ""))}, left_out)


__all__ = ["CELL_LIMIT", "DEPTH", "PROSE", "draft_table", "kind_of", "sample", "snake", "spaced"]
