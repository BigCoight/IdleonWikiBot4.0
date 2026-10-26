"""Which sprite sheets a build ships, by the monster, world and folder each belongs to."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.rederive import CannotRederive, rederive
from idleonwikibot.repos.places import key_of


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
    data = _sheet_data(version, archive)
    assets = data.get(key_of("AssetRepo"), {})
    monsters = data.get(key_of("MonsterRepo"), {})
    worlds = _worlds(data)
    companions = set(data.get(key_of("CompanionRepo"), {}))
    found: list[Sheet] = []
    refused: dict[str, str] = {}
    for path, row in assets.items():
        if not isinstance(row, dict) or row.get("namedBy") != "Sprite":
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
                frames=int(row["frames"]),
                moving_frame=int(monsters[monster].get("movingFrame") or 0),
                death_frame=int(monsters[monster].get("deathFrame") or 0),
                height_of_monster=int(monsters[monster].get("heightOfMonster") or 0),
                world=worlds.get(display, ""),
                companion=monster in companions,
            )
        )
    return found, refused


def _sheet_data(version: ArchivedVersion, archive: Archive | None) -> dict[str, Any]:
    """The capture's data, or its re-derivation if the sheets carry no key.

    ``rebuild=True``: the cache cannot see a model that changed today, and the
    key is exactly that.
    """
    data: dict[str, Any] = version.read(Artefact.DATA)
    rows = data.get(key_of("AssetRepo"), {})
    if archive is None or any(
        isinstance(row, dict) and "monster" in row for row in rows.values()
    ):
        return data
    try:
        rebuilt = rederive(archive, version.entry, rebuild=True)
    except CannotRederive:
        return data
    again: dict[str, Any] = rebuilt.version.read(Artefact.DATA)
    return again


def _monsters_named(monsters: dict[str, Any], display: str) -> list[str]:
    """Every registration key behind a display name, from the export."""
    return [
        str(key)
        for key, row in monsters.items()
        if isinstance(row, dict) and row.get("name") == display
    ]


def _worlds(data: dict[str, Any]) -> dict[str, str]:
    rows = data.get(key_of("MonsterMapRepo"), {})
    if not isinstance(rows, dict):
        return {}
    return {
        row["displayName"]: row["world"]
        for row in rows.values()
        if isinstance(row, dict) and row.get("displayName") and row.get("world")
    }
