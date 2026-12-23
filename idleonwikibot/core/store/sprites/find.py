"""Which sprite sheets a build ships, by the monster, world and folder each belongs to."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, monster_worlds
from idleonwikibot.core.store.rederive import CannotRederive, rederive
from idleonwikibot.models._core.exported_data import ExportedData, whole_in
from idleonwikibot.repos._core.places import key_of


@dataclass(frozen=True, slots=True)
class Sheet:
    """One sprite sheet, and everything known about the monster on it."""

    path: str
    monster: str
    display_name: str
    frames: int
    moving_frame: int
    death_frame: int
    #: The game's own figure. Only ever breaks a tie between grids -- it gives
    #: the right frame height for 140 of 223 sheets and fails quietly on the
    #: rest, so it sits below the pixel evidence (`sprites.grid`).
    height_of_monster: int
    world: str
    #: Whether `CompanionRepo` holds this monster. 167 of 219 sheets, 94 of them
    #: world monsters as well -- which is why it decides a folder only after the
    #: world has had its turn.
    companion: bool = False


def sheets(version: ArchivedVersion, archive: Archive | None = None) -> list[Sheet]:
    """Every sprite sheet in a capture that is a monster's, from the archive.

    See :func:`find_sheets` for the sheets left out and why.
    """
    return find_sheets(version, archive)[0]


def find_sheets(
    version: ArchivedVersion, archive: Archive | None = None
) -> tuple[list[Sheet], dict[str, str]]:
    """The sheets to cut, and the sheets refused with the reason.

    **A sheet is cut by its own monster.** ``AssetRepo.monster`` is the key of
    the animation the sheet holds. Where it is absent the display name stands in
    only if exactly one monster has that name: several share one (two Ghosts,
    three Trench Fish), and the first match is another monster's
    ``movingFrame`` and ``deathFrame`` on the sheet. An ambiguous name is
    refused, never guessed.

    A sheet whose monster the export does not hold is left out rather than
    animated with a guessed frame layout: ``movingFrame`` and ``deathFrame`` are
    what divide the strip, and without them the three animations would be one.

    Args:
        archive: Where the capture's bundle lives. Given, a capture whose
            ``AssetRepo`` predates ``monster`` is read from its re-derivation
            instead; the archived ``data.json`` is never rewritten.
    """
    data = data_with(version, archive, _names_monsters)
    assets = data.rows(key_of("AssetRepo"))
    monsters = data.rows(key_of("MonsterRepo"))
    worlds = monster_worlds(data)
    companions = set(data.rows(key_of("CompanionRepo")))
    found: list[Sheet] = []
    refused: dict[str, str] = {}
    for path, row in assets.items():
        if row.get("namedBy") != "Sprite":
            continue
        display = str(row.get("displayName") or "")
        key = row.get("monster")
        monster = str(key) if key in monsters else None
        if monster is None:
            holders = _monsters_named(monsters, display)
            if len(holders) > 1:
                refused[str(path)] = (
                    f"{display!r} is shared by {len(holders)} monsters "
                    f"({', '.join(holders)}) and the sheet names none of them"
                )
                continue
            monster = holders[0] if holders else None
        if monster is None or not row.get("frames"):
            continue
        found.append(
            Sheet(
                path=str(path),
                monster=monster,
                display_name=display,
                frames=whole_in(row, "frames"),
                moving_frame=whole_in(monsters[monster], "movingFrame"),
                death_frame=whole_in(monsters[monster], "deathFrame"),
                height_of_monster=whole_in(monsters[monster], "heightOfMonster"),
                world=worlds.get(display, ""),
                companion=monster in companions,
            )
        )
    return found, refused


def _names_monsters(data: ExportedData) -> bool:
    """Whether the sheets carry their monster's key."""
    return any("monster" in row for row in data.rows(key_of("AssetRepo")).values())


def data_with(
    version: ArchivedVersion, archive: Archive | None, holds: Callable[[ExportedData], bool]
) -> ExportedData:
    """The capture's data, or its re-derivation where it lacks what the sheets are cut by.

    ``rebuild=True``: the cache cannot see a model that changed today, and what
    the capture lacks is exactly that.

    Args:
        archive: Where the capture's bundle lives; None reads the capture as it stands.
        holds: Whether the data has what the caller cuts its sheets by.
    """
    data = version.data()
    if archive is None or holds(data):
        return data
    try:
        rebuilt = rederive(archive, version.entry, rebuild=True)
    except CannotRederive:
        return data
    return rebuilt.version.data()


def _monsters_named(monsters: dict[str, Any], display: str) -> list[str]:
    """Every registration key behind a display name, from the export."""
    return [
        str(key)
        for key, row in monsters.items()
        if isinstance(row, dict) and row.get("name") == display
    ]


