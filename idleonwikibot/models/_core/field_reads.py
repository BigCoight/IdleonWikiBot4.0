"""Reads by a name held in data: the one place a field, a declared type or a class attribute is read untyped.

A combined repository's row is a declared model (its primary's fields and its joined fields written
out). It is built by pydantic from :class:`JoinedParts`, a view of the primary row and the joined
rows under the row's field names, so pydantic checks every value against the row's declared type.
Nothing here is read by a repository or a subject: they read the typed row.
"""

from __future__ import annotations

import types
import typing
from collections.abc import Mapping

from pydantic import BaseModel
from pydantic.fields import FieldInfo


def field_value(model: BaseModel, name: str) -> object:
    """``model``'s field ``name``, as it holds it.

    Raises:
        AttributeError: If the model has no such field.
    """
    held = vars(model)
    if name not in held:
        raise AttributeError(f"{type(model).__name__} has no field {name!r}")
    found: object = held[name]
    return found


#: The forms a union takes: ``X | None`` and ``Optional[X]``.
UNIONS: frozenset[object] = frozenset({types.UnionType, typing.Union})
#: The form a type with metadata takes (``Annotated[int, ...]``).
ANNOTATED: frozenset[object] = frozenset({typing.Annotated})


def defaults_to_none(info: FieldInfo) -> bool:
    """Whether a field's default is ``None``, as a joined field's is."""
    return info.default is None


def field_types(info: FieldInfo) -> frozenset[object]:
    """A field's declared types, ``None`` and wrapping metadata aside: what a joined field is checked against."""
    held = info.annotation
    found = typing.get_args(held) if typing.get_origin(held) in UNIONS else (held,)
    return frozenset(typing.get_args(one)[0] if typing.get_origin(one) in ANNOTATED else one
                     for one in found if one is not type(None))


class JoinedParts:
    """A primary row and its joined rows, read as one row, as ``model_validate(from_attributes=True)`` reads it.

    Args:
        primary: The primary's row: every field not joined.
        joined: The row's field -> the joined row holding it (``None`` where the source has none) and
            the field's name there.
        held: The row's field -> a joined row held whole under it.
    """

    def __init__(self, primary: BaseModel, joined: Mapping[str, tuple[BaseModel | None, str]],
                 held: Mapping[str, BaseModel | None]) -> None:
        self._primary = primary
        self._joined = joined
        self._held = held

    def __getattr__(self, name: str) -> object:
        if name in self._held:
            return self._held[name]
        if name in self._joined:
            part, field = self._joined[name]
            return None if part is None else field_value(part, field)
        return field_value(self._primary, name)


def dumped(model: BaseModel) -> dict[str, object]:
    """``model``'s fields as pydantic dumps them (a held model as its own fields), for a one-line rendering."""
    found: dict[str, object] = model.model_dump()
    return found


def class_attributes(klass: type) -> dict[str, object]:
    """The attributes a plain class declares (a model's ``Meta``), its bases' first; dunder names aside."""
    found: dict[str, object] = {}
    for one in reversed(klass.__mro__):
        found.update({name: value for name, value in vars(one).items() if not name.startswith("__")})
    return found


def nearest_meta(model: type) -> type | None:
    """The ``Meta`` block a model class declares or inherits, as attribute lookup finds it."""
    for one in model.__mro__:
        found = vars(one).get("Meta")
        if isinstance(found, type):
            return found
    return None
