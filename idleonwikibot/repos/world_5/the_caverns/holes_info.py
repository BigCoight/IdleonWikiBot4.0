"""`HolesInfo`, the Caverns' catch-all list, and how its repositories reach it.

`HolesInfo` is a list of 77 lists, each a different thing, read by position.
Every repository of the Caverns that reads it names its entries once, at module
level, and reaches them through :func:`entries`, which refuses a section too
short to hold them rather than handing back whatever sits there now.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.overrides import section_index

#: The section every Caverns list lives in.
SECTION = "HolesInfo"

#: The monuments' names, in monument order (0 Bravery, 1 Justice, 2 Wisdom).
MONUMENT_NAMES = section_index("HolesInfo", "MonumentNames")


def entries(repo: AnyRepository, *indexes: int) -> list[list[Any]] | None:
    """The `HolesInfo` entries at ``indexes``, in that order.

    Returns ``None``, with a problem recorded against the version, when the
    section does not reach the highest of them: the list's layout has changed,
    and reading the entries now there would publish another table's values.
    """
    section: list[list[Any]] = repo.section(SECTION)
    if len(section) <= max(indexes):
        repo.version.problem(
            f"{type(repo).__name__}: HolesInfo has {len(section)} entries and this "
            f"reads {sorted(indexes)}. The list's layout may have changed."
        )
        return None
    return [section[index] for index in indexes]


def at(values: list[Any], index: int) -> Any:
    """``values[index]``, or ``None`` past the end of the list."""
    return values[index] if index < len(values) else None
