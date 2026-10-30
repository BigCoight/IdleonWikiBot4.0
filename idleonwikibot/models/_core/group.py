"""One group of a grouped section: its position in the section and its rows, each already a model."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.models._core.base import Model


@dataclass(frozen=True)
class Group[M: Model]:
    """A group of rows, as :class:`~idleonwikibot.repos._core.declared_sections.GroupedSection` reads it.

    ``rows`` maps each row's position in the group to its model; a row that did not fit is absent.
    """

    position: int
    rows: dict[int, M]
