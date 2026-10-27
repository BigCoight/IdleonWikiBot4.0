"""Readers of ``sprites/``: monster sheet groups, grids and sheets."""

from __future__ import annotations

from functools import lru_cache

from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides.loader import load


@lru_cache(maxsize=1)
def sprite_groups() -> dict[str, str]:
    """Monster key (or ``key*``) to the folder its animations belong in.

    112 of 219 sprite sheets get their folder from the map table, which says
    which world a monster is fought in. This is for the rest, and it **wins over
    the world** where both apply -- the same order `asset_groups` uses against
    the automatic clustering, and for the same reason: the entries worth writing
    are the ones the automatic answer gets wrong.

    Needs no evidence, because a grouping cannot be wrong about the game, only
    about what is useful. And it has to be hand-written --
    `CompanionRepo` lists 73 ordinary monsters that happen to be available as
    companions, so keying on it would file every rift monster under Companion.

    Raises:
        ValueError: If an entry is missing a field, or two groups claim one
            pattern. Two claims on one monster means the folder depends on file
            order, which is right until somebody re-saves the file.
    """
    groups: dict[str, str] = {}
    for entry in load("sprite_groups").get("group", []):
        try:
            name, monsters = str(entry["name"]), entry["monsters"]
        except KeyError as missing:
            raise ValueError(f"A sprite group has no {missing} field: {entry}") from None
        for pattern in monsters:
            if str(pattern) in groups:
                raise ValueError(
                    f"Two sprite groups claim {pattern!r}: "
                    f"{groups[str(pattern)]!r} and {name!r}."
                )
            groups[str(pattern)] = name
    return groups


#: A grid of ``0x0`` is a **stub**: an entry written out for a sheet somebody
#: still has to look at, so filling it in is typing two numbers rather than
#: composing an entry. Zero columns is not a grid anyone could mean, which is
#: what makes it safe to spell "not yet" with.
BLANK = bot_parameter((0, 0), why="the stub grid of sprite_grids.toml, this project's own file format")


def _grid_entries() -> list[tuple[tuple[str, str], int, int]]:
    """Every ``[[grid]]`` in the file, stubs included, checked as it is read.

    Keyed by ``(monster, sheet)``, where ``sheet`` is the optional file stem and
    ``""`` means "whichever sheet this monster has". **A monster can have more
    than one** -- `ghost` ships two on 1.20a, and the filenames already handle
    that -- so an entry without a stem covers a monster with one
    sheet and would be ambiguous for a monster with two.

    Raises:
        ValueError: If an entry is missing a field, names one sheet twice, or
            gives a dimension that is neither a real one nor half of
            :data:`BLANK`. A half-filled stub -- five columns and no rows -- is
            refused rather than guessed at: it is somebody interrupted, and the
            grid it would produce is not one they chose.
    """
    found: list[tuple[tuple[str, str], int, int]] = []
    seen: set[tuple[str, str]] = set()
    for entry in load("sprite_grids").get("grid", []):
        try:
            monster = str(entry["monster"])
            columns, rows = int(entry["columns"]), int(entry["rows"])
        except KeyError as missing:
            raise ValueError(f"A sprite grid has no {missing} field: {entry}") from None
        sheet = str(entry.get("sheet", ""))
        if (columns, rows) != BLANK and (columns < 1 or rows < 1):
            raise ValueError(
                f"The sprite grid for {monster!r} is {columns}x{rows}, which is "
                f"neither a grid nor the {BLANK[0]}x{BLANK[1]} that means "
                f"nobody has looked yet."
            )
        if (monster, sheet) in seen:
            where = f" on {sheet!r}" if sheet else ""
            raise ValueError(
                f"Two sprite grids for {monster!r}{where}. Where a monster has "
                f"more than one sheet, give each entry a `sheet` as well."
            )
        seen.add((monster, sheet))
        found.append(((monster, sheet), columns, rows))
    return found


@lru_cache(maxsize=1)
def sprite_grids() -> dict[tuple[str, str], tuple[int, int]]:
    """``(monster, sheet)`` -> the ``(columns, rows)`` that sheet is cut on.

    The one thing about the sprite sheets the game does not ship. Detection
    handles 210 of 231 and is right on all twenty grids worked out by hand;
    this is for the rest, and it **wins wherever it is written** rather
    than filling gaps -- a file that could only fill gaps could never correct a
    wrong answer.

    Stubs are left out, because a grid nobody has filled in is not an answer.
    :func:`unfilled_grids` is what counts them.

    Raises:
        ValueError: Through :func:`_grid_entries`.
    """
    return {
        key: (columns, rows)
        for key, columns, rows in _grid_entries()
        if (columns, rows) != BLANK
    }


@lru_cache(maxsize=1)
def unfilled_grids() -> tuple[str, ...]:
    """The monsters whose grid is written out but not yet filled in.

    Counted in the sprite report, so a file of stubs reads as a worklist with a
    number on it rather than as a file that does nothing.
    """
    return tuple(
        key[1] or key[0]
        for key, columns, rows in _grid_entries()
        if (columns, rows) == BLANK
    )


@lru_cache(maxsize=1)
def sprite_sheets() -> dict[str, str]:
    """Monster registration key -> the sheet it is drawn on, ``sprite-2-246``.

    **The game says it, so the file is empty.** Every animation in
    ``resources.mbs`` carries its own id and the id is the number in the shipped
    filename, which `extract.mbs_resources` reads. Nothing is counted, so
    nothing can lose count, and there is no pairing left for a person to work
    out. The route survives for a build that breaks that rule.

    **An entry always wins**, the same rule as `sprite_grids` beside it. The
    entries worth writing are the ones the derived answer gets wrong, and a file
    that could only fill gaps could never correct anything.

    Raises:
        ValueError: If an entry is missing a field, names a monster twice, or
            claims a sheet another entry has already claimed. Two monsters on
            one sheet is the shape of the bug this file exists to undo, so it is
            refused here rather than found later in a wrong picture.
    """
    sheets: dict[str, str] = {}
    claimed: dict[str, str] = {}
    for entry in load("sprite_sheets").get("sheet", []):
        try:
            monster, sheet = str(entry["monster"]), str(entry["sheet"])
        except KeyError as missing:
            raise ValueError(
                f"A sprite sheet binding has no {missing} field: {entry}"
            ) from None
        if monster in sheets:
            raise ValueError(f"Two sheets for {monster!r}.")
        if sheet in claimed:
            raise ValueError(
                f"{claimed[sheet]!r} and {monster!r} both claim {sheet!r}. One "
                f"monster would be drawn as the other, which is the mistake "
                f"this file was written to undo."
            )
        sheets[monster] = sheet
        claimed[sheet] = monster
    return sheets
