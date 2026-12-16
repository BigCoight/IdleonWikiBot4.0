"""The wiki's names for rows the game names nowhere (the reef's corals), by their place.

``overrides/wiki/bonus_systems.toml`` holds them under ``[names]``, one list per
repository in the rows' order; a bonus list and the system's own page read the same.
"""

from __future__ import annotations

from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.repos._core.overrides.files import override_file


def row_names(repository: str) -> tuple[str, ...]:
    """The wiki's names for ``repository``'s rows, by place from 0; none where the game names them."""
    return tuple(override_file(BonusSystemsFile).names.get(repository, ()))


def row_name(repository: str, place: int | None) -> str:
    """The wiki's name for the row at ``place``, or "" where it has none."""
    names = row_names(repository)
    return names[place] if place is not None and 0 <= place < len(names) else ""
