"""One group of a grouped section: its position in the section and its rows, each already a model."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from idleonwikibot.models._core.base import Model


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
    return model.model_validate({by: value, into: list(rows)})
