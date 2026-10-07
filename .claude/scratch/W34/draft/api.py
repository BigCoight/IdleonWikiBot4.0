"""DRAFT for the survey stop, not the framework: the smallest Subject, Table and
column kinds that publish Divinity's two declared tables, so the shape can be
drawn through a draft generic entry and compared with the live render."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from dataclasses import field as default
from typing import Any


@dataclass
class Column:
    """One column: its head, the Lua kind that draws it, and where its value comes from.

    `field` reads a model field by name; `value` computes one from the row
    (published under the column's id). Extra keyword options travel to the Lua
    kind as they are."""

    kind: str
    head: str
    field: str | None = None
    value: Callable[[Any], Any] | None = None
    id: str | None = None
    options: dict[str, Any] = default(default_factory=dict)
    #: Applied to a model field's value before it is published (the game's underscores).
    transform: Callable[[Any], Any] | None = None

    def column_id(self) -> str:
        return self.id or self.field or self.head.lower().replace(" ", "_")

    def prepare(self, row: Any) -> Any:
        """The value the data page carries for this column."""
        if self.value is not None:
            return self.value(row)
        found = getattr(row, self.field) if self.field else None
        return self.transform(found) if self.transform else found

    def declaration(self) -> dict[str, Any]:
        out: dict[str, Any] = {"id": self.column_id(), "head": self.head, "kind": self.kind}
        out["field"] = self.column_id() if self.value is not None else self.field
        return out | self.options


def _text(value: Any) -> str:
    return str(value or "").replace("_", " ")


class col:  # noqa: N801 -- read as a namespace: col.amount(...)
    @staticmethod
    def amount(head: str, field: str, id: str | None = None, **options: Any) -> Column:
        return Column("amount", head, field, id=id, options=options)

    @staticmethod
    def number(head: str, field: str, id: str | None = None, **options: Any) -> Column:
        return Column("exact", head, field, id=id, options=options)

    @staticmethod
    def text(head: str, field: str, id: str | None = None, **options: Any) -> Column:
        return Column("text", head, field, id=id, options=options, transform=_text)

    @staticmethod
    def picture(head: str, file: str | Callable[[Any], str], size: int | None = None, **options: Any) -> Column:
        rule = file if callable(file) else (lambda row: file.format(**{k: _text(v) for k, v in vars_of(row).items()}))
        if size:
            options["size"] = size
        return Column("picture", head, None, value=rule, id=options.pop("id", head.lower()), options=options)

    @staticmethod
    def spread(field: str, heads: str, head: Callable[[Any], str], kind: Callable[..., Column],
               id: str = "c") -> Column:
        """One column per entry of the list `field`, headed by the list `heads`."""
        inner = kind("", "")
        return Column("spread", "", field, id=id, options={"heads_from": heads, "head": head,
                                                            "each": {"kind": inner.kind}})


def vars_of(row: Any) -> dict[str, Any]:
    return {name: getattr(row, name) for name in type(row).model_fields} if hasattr(type(row), "model_fields") \
        else dict(vars(row))


@dataclass
class Table:
    repo: type
    key: str
    caption: str
    columns: list[Column]
    collapsible: bool = False

    def publish(self, source: Any) -> tuple[dict[str, Any], list[dict[str, Any]]]:
        rows_in = source.repo(self.repo).as_list
        declaration: dict[str, Any] = {"key": self.key, "caption": self.caption}
        if self.collapsible:
            declaration["collapsible"] = True
        columns = []
        for one in self.columns:
            d = one.declaration()
            if one.kind == "spread":
                first = rows_in[0] if rows_in else None
                heads = list(getattr(first, d.pop("heads_from"))) if first is not None else []
                name_head = d.pop("head")
                d["heads"] = [name_head(h) for h in heads]
            columns.append(d)
        declaration["columns"] = columns
        rows = []
        for row in rows_in:
            out: dict[str, Any] = {self.key: getattr(row, self.key)}
            for one in self.columns:
                value = one.prepare(row)
                if isinstance(value, tuple):
                    value = list(value)
                out[one.declaration()["field"]] = value
            rows.append(out)
        return declaration, rows


class Subject:
    """A wiki subject: its declared tables, published to Module:<name>/data.json."""

    @classmethod
    def tables(cls) -> dict[str, Table]:
        return {name: value for name, value in vars(cls).items() if isinstance(value, Table)}

    @classmethod
    def publish(cls, source: Any, version: str) -> dict[str, Any]:
        payload: dict[str, Any] = {"_generated": {"by": "IdleonWikiBot", "from": version}, "_tables": {}}
        for name, table in cls.tables().items():
            declaration, rows = table.publish(source)
            payload["_tables"][name] = declaration
            payload[name] = rows
        return payload
