"""Reads by a name held in data: the one place a field, a declared type or a class attribute is read untyped.

A combined repository's row is a declared model (its primary's fields and its joined fields written
out). It is built by pydantic from :class:`JoinedParts`, a view of the primary row and the joined
rows under the row's field names, so pydantic checks every value against the row's declared type.
Nothing here is read by a repository or a subject: they read the typed row.
"""

from __future__ import annotations

import inspect
import types
import typing
from collections.abc import Collection, Mapping
from typing import NamedTuple, TypeIs

from pydantic import BaseModel
from pydantic.fields import FieldInfo


def field_value(model: BaseModel, name: str) -> object:
    """``model``'s field ``name``, as it holds it.

    Raises:
        AttributeError: If the model has no such field.
    """
    held = own_attributes(model)
    if name not in held:
        raise AttributeError(f"{type(model).__name__} has no field {name!r}")
    return held[name]


def is_class(value: object) -> TypeIs[type[object]]:
    """Whether ``value`` is a class."""
    found: bool = inspect.isclass(value)
    return found


def is_map(value: object) -> TypeIs[Mapping[object, object]]:
    """Whether ``value`` is a mapping, its keys and values read as objects: a bare ``isinstance`` leaves them unknown."""
    return isinstance(value, Mapping)


def is_listing(value: object) -> TypeIs[list[object] | tuple[object, ...]]:
    """Whether ``value`` is a list or a tuple, its entries read as objects; text is neither."""
    return isinstance(value, (list, tuple))


def is_list(value: object) -> TypeIs[list[object]]:
    """Whether ``value`` is a list, its entries read as objects: a bare ``isinstance`` leaves them unknown."""
    return isinstance(value, list)


def is_items(value: object) -> TypeIs[list[object] | tuple[object, ...]]:
    """Whether ``value`` is a list or a tuple, its entries read as objects."""
    return isinstance(value, list | tuple)


def is_model(value: object) -> TypeIs[BaseModel]:
    """Whether ``value`` is a pydantic model; the class read bare carries its constructor's ``**data: Any``."""
    model: type[BaseModel] = BaseModel
    return isinstance(value, model)


def own_attributes(holder: object) -> dict[str, object]:
    """The attributes ``holder`` (an instance, a class or a module) holds itself, by name: inherited ones aside."""
    found: dict[str, object] = vars(holder)
    return found


#: The forms a union takes: ``X | None`` and ``Optional[X]``.
UNIONS: frozenset[object] = frozenset({types.UnionType, typing.Union})
#: The form a type with metadata takes (``Annotated[int, ...]``).
ANNOTATED: frozenset[object] = frozenset({typing.Annotated})


def defaults_to_none(info: FieldInfo) -> bool:
    """Whether a field's default is ``None``, as a joined field's is."""
    default: object = info.default
    return default is None


def field_types(info: FieldInfo) -> frozenset[object]:
    """A field's declared types, ``None`` and wrapping metadata aside: what a joined field is checked against."""
    held: object = info.annotation
    found = _args(held) if _origin(held) in UNIONS else (held,)
    return frozenset(_args(one)[0] if _origin(one) in ANNOTATED else one for one in found if one is not type(None))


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


def fields_of(record: BaseModel, without: Collection[str] = ()) -> dict[str, object]:
    """A record's fields by name, as a model's ``from_record`` takes them as ``given``, but those ``without``
    names: one row's fields laid over another record."""
    return {name: field_value(record, name) for name in type(record).model_fields if name not in without}


class RecordParts:
    """A record read with further values, as ``model_validate(from_attributes=True)`` reads it: each of
    ``given`` by its name, else the record's own field.

    Args:
        record: The record whose fields a model declares.
        given: Values for fields the record does not hold, or holds under another name, by name.
    """

    def __init__(self, record: BaseModel, given: Mapping[str, object]) -> None:
        self._record = record
        self._given = given

    def __getattr__(self, name: str) -> object:
        if name in self._given:
            return self._given[name]
        return field_value(self._record, name)


class RowParts:
    """A source row read under a published row's field names, as ``model_validate(from_attributes=True)``
    reads it: each of ``names`` the source holds, through ``made`` (a nested row made by its own ``of``).

    Args:
        source: The row a table draws.
        names: The published row's fields; any other name is absent.
        made: The field's name and the source's value -> the value the published row takes.
        given: Values for fields the source does not hold, by name.
    """

    def __init__(self, source: BaseModel, names: Collection[str], made: Made,
                 given: Mapping[str, object] | None = None) -> None:
        self._source = source
        self._names = names
        self._made = made
        self._given = given or {}

    def __getattr__(self, name: str) -> object:
        if name not in self._names:
            raise AttributeError(name)
        if name in self._given:
            return self._given[name]
        return self._made(name, field_value(self._source, name))


class Made(typing.Protocol):
    """What :class:`RowParts` makes of a source's value for one field."""

    def __call__(self, name: str, value: object, /) -> object: ...


def held_types(info: FieldInfo) -> tuple[object, ...]:
    """A field's declared type and the types it is made of (``list[Row]``: ``list[Row]`` and ``Row``)."""
    held: object = info.annotation
    return (held, *_args(held))


def dumped_as_written(model: BaseModel) -> dict[str, object]:
    """``model`` as the game's facts write it: by its keys, nothing written where it holds nothing, in JSON's own values."""
    found: dict[str, object] = model.model_dump(by_alias=True, exclude_none=True, mode="json")
    return found


def dumped(model: BaseModel) -> dict[str, object]:
    """``model``'s fields as pydantic dumps them (a held model as its own fields), for a one-line rendering."""
    found: dict[str, object] = model.model_dump()
    return found


class FieldShape(NamedTuple):
    """What a field's declared type takes: nothing or not, its core type, and the metadata it carries."""

    allows_none: bool
    #: The core type, wrapping metadata aside; ``list`` for any list.
    kind: object
    metadata: tuple[object, ...]


def field_shape(info: FieldInfo) -> FieldShape:
    """``info``'s declared type as :class:`FieldShape` reads it (``Count | None``: nothing allowed, ``int``)."""
    held: object = info.annotation
    metadata: list[object] = info.metadata
    return _shape(held, tuple(metadata))


def _origin(held: object) -> object:
    found: object = typing.get_origin(held)
    return found


def _args(held: object) -> tuple[object, ...]:
    found: tuple[object, ...] = typing.get_args(held)
    return found


def _shape(held: object, metadata: tuple[object, ...]) -> FieldShape:
    origin, args = _origin(held), _args(held)
    if origin in ANNOTATED:
        return _shape(args[0], (*metadata, *args[1:]))
    if origin in UNIONS:
        kept = [one for one in args if one is not type(None)]
        inner = _shape(kept[0], metadata) if len(kept) == 1 else FieldShape(False, tuple(kept), metadata)
        return FieldShape(inner.allows_none or len(kept) < len(args), inner.kind, inner.metadata)
    return FieldShape(False, list if origin is list else held, metadata)


def marks_of(alias: object) -> tuple[object, ...]:
    """The metadata an ``Annotated`` alias adds (``MaybeNumeric``'s validator and serialiser)."""
    return _args(alias)[1:] if _origin(alias) in ANNOTATED else ()


def class_attributes(klass: type[object]) -> dict[str, object]:
    """The attributes a plain class declares (a model's ``Meta``), its bases' first; dunder names aside."""
    found: dict[str, object] = {}
    for one in reversed(klass.__mro__):
        found.update({name: value for name, value in own_attributes(one).items() if not name.startswith("__")})
    return found


def nearest_meta(model: type[object]) -> type[object] | None:
    """The ``Meta`` block a model class declares or inherits, as attribute lookup finds it."""
    for one in model.__mro__:
        found = own_attributes(one).get("Meta")
        if is_class(found):
            return found
    return None
