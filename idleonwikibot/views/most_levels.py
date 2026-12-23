"""The most levels a row of a repository reaches, with what other things raise them by."""

from __future__ import annotations

from idleonwikibot.models._core.most_levels import held_levels, raised
from idleonwikibot.repos._core.base import AnyRepository


def most_levels(repository: AnyRepository, key: str) -> int | None:
    """The most levels row ``key`` of ``repository`` can reach, or None where it names none."""
    row = repository.get(key)
    held = None if row is None else held_levels(row)
    return None if held is None else held + raised(repository, key)
