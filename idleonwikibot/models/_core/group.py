"""One group of a grouped section: its position in the section and its rows, each already a model."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value


@dataclass(frozen=True)
class Group[M: Model]:
    """A group of rows, as :class:`~idleonwikibot.repos._core.declared_sections.GroupedSection` reads it.

    ``rows`` maps each row's position in the group to its model; a row that did not fit is absent.
    """

    position: int
    rows: dict[int, M]


def group_row[G: Model](model: type[G], by: str, value: object, into: str, rows: Sequence[Model]) -> G:
    """One ``model`` row of a grouping: ``value`` under ``by`` and its ``rows`` under ``into``, as the model
    types them."""
    fields: dict[str, object] = {by: value, into: list(rows)}
    return model.model_validate(fields)


def tagged_row[M: Model](model: type[M], entry: Model, field: str, value: object) -> M:
    """``entry``'s fields (nested records as their fields) with ``value`` under ``field`` (the group or key it was
    read under), as ``model``.

    Raises:
        pydantic.ValidationError: If the entry does not fit ``model``.
    """
    fields: dict[str, object] = {name: field_value(entry, name) for name in type(entry).model_fields}
    fields[field] = value
    return model.model_validate(fields, from_attributes=True)
