"""Turning one capture's sprite sheets into animations.

Sits where :mod:`store.images` sits and for the same reason: :mod:`sprites`
knows how to cut a sheet and write a GIF, and knows nothing about where a
capture's bytes live. That answer is the messy half -- an archived pak, the
frozen blob store, the cache -- and it is already solved once, so this reuses
it rather than re-deriving it.

Everything a monster's animation needs comes out of the **archive**, which is
what lets this run for a capture whose sections are long gone:

======================  ====================================================
which sheet, what it is ``AssetRepo``: ``namedBy: Sprite`` and its display name
how many frames         ``AssetRepo.frames``, from the resource table
where walking starts    ``MonsterRepo``: ``movingFrame`` and ``deathFrame``
which world             ``MapDataRepo``, for 112 of 223; the rest go to
                        ``_other``
the grid                nowhere -- detected, or overridden by hand
======================  ====================================================
"""

from __future__ import annotations

import io
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from PIL import Image

from idleonwikibot import paths
from idleonwikibot.export.images import IMAGES_DIR
from idleonwikibot.extract.images import NotAnImage
from idleonwikibot.extract.manifest import Asset
from idleonwikibot.extract.pak import Pak
from idleonwikibot.repos.overrides import sprite_grids
from idleonwikibot.sprites import animate
from idleonwikibot.sprites.audit import Audit, Verdict, audit, choose
from idleonwikibot.sprites.grid import Grid
from idleonwikibot.sprites.grouping import sprite_folder
from idleonwikibot.store.archive import Archive, ArchivedVersion
from idleonwikibot.store.blobs import ImageCache
from idleonwikibot.store.entry import Artefact
from idleonwikibot.store.images import picture_source

#: ``sprite-2-158`` -- a sprite id and the sheet's place among that sprite's
#: files. The same shape `repos.misc.asset_repo` names by; here it is only used
#: to ask which sprite a sheet belongs to.
SHEET = re.compile(r"sprite-(\d+)-\d+$")

#: How a sheet was cut, for the report. The distinction is the point: a grid a
#: person wrote down and a grid worked out from the pixels are not the same
#: claim, and the report must not read as though they were.
DETECTED, OVERRIDDEN, UNRESOLVED = "detected", "overridden", "unresolved"

#: Where the grid report goes. Prose for a human, beside the other reports.
REPORT = paths.DOCS_ROOT / "sprite-grids.md"


class Overwritten(Exception):
    """Two sheets want one filename, so one animation would replace another."""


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


@dataclass
class SpriteExport:
    """What one run cut, and what it could not."""

    root: Path
    written: int = 0
    monsters: int = 0
    detected: int = 0
    overridden: int = 0
    #: Cuts that were made and not written, because they do not look like the
    #: cuts known to be right. Counted, never silent.
    withheld: int = 0
    #: ``sheet path -> why``. Never silent: a monster absent from the output
    #: with no reason beside it reads as one the game ships no sprites for.
    unresolved: dict[str, str] = field(default_factory=dict)
    #: ``sheet path -> (columns, rows, how)``, for the report.
    grids: dict[str, tuple[int, int, str]] = field(default_factory=dict)
    #: ``sheet path -> how many frames its animation has``, for the report.
    frames: dict[str, int] = field(default_factory=dict)
    #: ``sheet path -> what the cut measured``. A wrong grid does not fail -- it
    #: writes files that open and monsters sliced down the middle -- so every
    #: cut is measured against the ones known to be right (`sprites.audit`).
    audits: dict[str, Audit] = field(default_factory=dict)

    #: Everything above is keyed by the **sheet**, not by the monster. Two
    #: monsters have more than one sheet, and keying by monster silently dropped
    #: one of each -- the same overwrite this module raises `Overwritten` for
    #: when it happens to a file.

    #: ``asset path -> the name its GIFs were written under``, so a monster
    #: with more than one sheet can be told apart. Two do on 1.20a.
    named: dict[str, str] = field(default_factory=dict)
    #: ``asset path -> the monster's registration key``. Both are wanted in the
    #: report and they answer different questions: the name says which monster,
    #: and the key is what an override entry is written against.
    keys: dict[str, str] = field(default_factory=dict)
    #: How many sheets the sprites this could name ship altogether. The
    #: difference between this and what was cut is the sheets the name ran out
    #: on, and it belongs in the report: a worklist that quietly omitted them
    #: would read as if every sheet were accounted for.
    shipped: int = 0

    def render(self) -> str:
        lines = [f"sprites -> {self.root}"]
        lines.append(f"  sheets cut     : {self.monsters:,}")
        lines.append(f"    grid detected: {self.detected:,}")
        lines.append(f"    grid by hand : {self.overridden:,}")
        lines.append(f"  gifs written   : {self.written:,}")
        lines.append(f"  cuts clean     : {self.clean:,}")
        lines.append(f"  cuts withheld  : {self.withheld:,}")
        lines.append(f"  cuts to check  : {len(self.suspect):,}")
        lines.append(f"  unresolved     : {len(self.unresolved):,}")
        # By name, not by path. `sprite-2-183.png` says nothing about which
        # monster needs looking at, and the path is in the report beside it.
        for path, reason in list(self.unresolved.items())[:10]:
            lines.append(f"    {self.named.get(path, path)}: {reason}")
        if len(self.unresolved) > 10:
            lines.append(f"    ... and {len(self.unresolved) - 10} more")
        for path in self.suspect[:5]:
            lines.append(
                f"    {self.named.get(path, path)}: "
                f"{'; '.join(self.audits[path].reasons)}"
            )
        if len(self.suspect) > 5:
            lines.append(f"    ... and {len(self.suspect) - 5} more")
        lines.append(
            "  a sheet with no grid is cut into nothing rather than guessed at, "
            "and a cut that does not look like the ones known to be right is "
            "not written -- write its grid into overrides/sprite_grids.toml, or "
            "pass --include-suspect to look at what the detector did"
        )
        return "\n".join(lines)

    @property
    def clean(self) -> int:
        return sum(1 for a in self.audits.values() if a.verdict is Verdict.Clean)

    @property
    def suspect(self) -> list[str]:
        """Sheets whose cut fell outside the envelope, worst first."""
        return sorted(
            (p for p, a in self.audits.items() if a.verdict is Verdict.Suspect),
            key=lambda p: -self.audits[p].distance,
        )


def sheets(version: ArchivedVersion) -> list[Sheet]:
    """Every sprite sheet in a capture that is a monster's, from the archive.

    A sheet whose monster the export does not hold is left out rather than
    animated with a guessed frame layout: ``movingFrame`` and ``deathFrame`` are
    what divide the strip, and without them the three animations would be one.
    """
    data = version.read(Artefact.DATA)
    assets = data.get("Misc/AssetRepo", {})
    monsters = data.get("Enemies/MonsterRepo", {})
    worlds = _worlds(data)
    companions = set(data.get("Misc/CompanionRepo", {}))
    found: list[Sheet] = []
    for path, row in assets.items():
        if not isinstance(row, dict) or row.get("namedBy") != "Sprite":
            continue
        display = str(row.get("displayName") or "")
        monster = _monster(monsters, display)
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
    return found


def export_version_sprites(
    archive: Archive,
    version: ArchivedVersion,
    destination: Path,
    cache: ImageCache,
    pak: Pak | None = None,
    manifest: list[Asset] | None = None,
    include_suspect: bool = False,
) -> SpriteExport:
    """Cut every monster sheet in a capture into its animations.

    Args:
        archive: Where the pictures and the archived export live.
        version: The capture to cut.
        destination: The version's ``exported/<v>/`` root.
        cache: Warmed on the way past, as the image export does.
        pak: An explicit pak, for a build not yet captured.
        manifest: The packed layout that goes with ``pak``.
        include_suspect: Write the cuts that do not look like the ones known to
            be right, as well as the ones that do. Off by default: a monster
            sliced down the middle is a plausible-looking file in place of a
            real one, which is the thing this project refuses everywhere else,
            and it is indistinguishable from a good one until somebody opens it.
            On, for looking at what the detector did.

    Raises:
        NoPictures: If nothing on this machine holds this version's art.
        Overwritten: If two sheets still want one filename after
            disambiguation. It cannot happen from the data -- the sheet's
            internal name is unique -- so it would mean the disambiguation
            itself is broken, and writing one monster's animation over
            another's is not something to find out from a wrong picture on a
            wiki.
    """
    entry = version.entry
    assets = version.read(Artefact.ASSETS)
    source = picture_source(archive, entry, assets, cache, pak, manifest)
    overrides = sprite_grids()
    root = destination / IMAGES_DIR
    result = SpriteExport(root=root)
    found = sheets(version)
    result.shipped = _shipped(version, found)
    names = _names(found)
    claimed: dict[Path, str] = {}

    for sheet in found:
        result.named[sheet.path] = names[sheet.path]
        result.keys[sheet.path] = sheet.monster
        try:
            picture = Image.open(io.BytesIO(source.read(sheet.path))).convert("RGBA")
        except (OSError, KeyError, FileNotFoundError, NotAnImage) as error:
            result.unresolved[sheet.path] = f"{type(error).__name__}: {error}"
            continue
        grid, how = _grid_for(sheet, picture, overrides)
        if grid is None:
            width, height = picture.size
            result.unresolved[sheet.path] = (
                f"no grid divides {width}x{height} into {sheet.frames} frames"
            )
            continue
        result.grids[sheet.path] = (grid.columns, grid.rows, how)
        result.audits[sheet.path] = audit(picture, grid, sheet.frames)
        result.frames[sheet.path] = sheet.frames
        result.detected += how == DETECTED
        result.overridden += how == OVERRIDDEN
        measured = result.audits[sheet.path]
        if measured.verdict is Verdict.Suspect and not include_suspect:
            result.withheld += 1
            continue
        parts = animate.split(
            animate.cut(picture, grid, sheet.frames),
            sheet.moving_frame,
            sheet.death_frame,
        )
        if not parts:
            result.unresolved[sheet.path] = "the sheet cuts into no frames"
            continue
        folder = _folder(root, sheet)
        name = names[sheet.path]
        written = animate.write(parts, folder, name)
        for target in written.written:
            if target in claimed:
                raise Overwritten(
                    f"{claimed[target]} and {sheet.path} both want "
                    f"{target.name!r}. One animation would silently replace the "
                    f"other, and a monster missing from the output looks exactly "
                    f"like a monster the game ships no sprites for."
                )
            claimed[target] = sheet.path
        result.written += len(written.written)
        result.monsters += 1
    return result


def _shipped(version: ArchivedVersion, found: list[Sheet]) -> int:
    """How many sheets the sprites represented in `found` ship in total.

    Counted per sprite id rather than across the whole catalogue, because most
    numbered sprites are scenery: the question the report has to answer is "of
    the sheets belonging to the actors we can name at all, how many did we
    name", and every other sprite would only pad the denominator.
    """
    rows = version.read(Artefact.DATA).get("Misc/AssetRepo", {})
    cut = {sheet.path for sheet in found}
    sprites = {
        match.group(1)
        for path, row in rows.items()
        if path in cut
        and isinstance(row, dict)
        and (match := SHEET.match(str(row.get("name") or ""))) is not None
    }
    return sum(
        1
        for row in rows.values()
        if isinstance(row, dict)
        and (match := SHEET.match(str(row.get("name") or ""))) is not None
        and match.group(1) in sprites
    )


def _names(found: list[Sheet]) -> dict[str, str]:
    """What each sheet's GIFs are called, made unique before anything is written.

    A monster can have more than one sheet -- two do on 1.20a, both called
    `Ghost` -- and the game's own animation list is where that comes from, so it
    is a fact rather than a fault. The second one takes the sheet's internal
    name after it, which is decision 99's rule for a shared display name, in the
    one other place a shared display name can arise.
    """
    shared = {
        name
        for name, count in Counter(
            (sheet.world, sheet.display_name) for sheet in found
        ).items()
        if count > 1
    }
    return {
        sheet.path: (
            f"{sheet.display_name} ({_stem(sheet.path)})"
            if (sheet.world, sheet.display_name) in shared
            else sheet.display_name
        )
        for sheet in found
    }


def _stem(path: str) -> str:
    """``assets/graphics/1x/sprite-2-63.png`` -> ``sprite-2-63``."""
    return path.rsplit("/", 1)[-1].rsplit(".", 1)[0]


def _grid_for(
    sheet: Sheet, picture: Image.Image, overrides: dict[str, tuple[int, int]]
) -> tuple[Grid | None, str]:
    """The grid to cut on, and whether a person or the pixels decided it.

    An override that does not divide the sheet is **refused rather than used**.
    A hand-written grid is the more trusted of the two, so a wrong one would
    otherwise be the hardest kind of mistake to see -- and the sheet is not
    available where the file is read, so this is the first place the check can
    happen.
    """
    written = overrides.get(sheet.monster)
    if written is not None:
        columns, rows = written
        width, height = picture.size
        if width % columns == 0 and height % rows == 0 and columns * rows >= sheet.frames:
            return Grid(columns, rows), OVERRIDDEN
        return None, UNRESOLVED
    detected = choose(picture, sheet.frames, sheet.height_of_monster)
    return (detected, DETECTED) if detected is not None else (None, UNRESOLVED)


def _folder(root: Path, sheet: Sheet) -> Path:
    """Where one monster's animations go, beside its sheet.

    The same ``Enemies/Sprites/<group>/`` the image export files the sheet
    itself under, so the strip and what was cut out of it are in one place.
    Both go through :func:`sprites.grouping.sprite_folder`, which is the only
    copy of the rule.
    """
    from idleonwikibot.store.archive import ENEMY_CATEGORY, SPRITES

    folder = sprite_folder(sheet.monster, sheet.world, sheet.companion)
    return root / ENEMY_CATEGORY / SPRITES / folder


def _monster(monsters: dict[str, Any], display: str) -> str | None:
    """The registration key behind a display name, from the archived export."""
    for key, row in monsters.items():
        if isinstance(row, dict) and row.get("name") == display:
            return str(key)
    return None


def _worlds(data: dict[str, Any]) -> dict[str, str]:
    rows = data.get("Enemies/MapDataRepo", {})
    if not isinstance(rows, dict):
        return {}
    return {
        row["displayName"]: row["world"]
        for row in rows.values()
        if isinstance(row, dict) and row.get("displayName") and row.get("world")
    }


def write_report(version: str, result: SpriteExport, path: Path | None = None) -> Path:
    """Write the grid report: what was cut on what, and what could not be.

    The unresolved half is the half that matters. Those sheets need a human to
    count the grid off the picture and write it into
    ``overrides/sprite_grids.toml``, and a report that only listed successes
    would leave them invisible -- which is the whole reason the export refuses
    to guess at them rather than cutting them badly.

    The sheets that are not named at all are counted too, and separately. They
    are a different kind of missing -- nobody can write their grid down, because
    what is missing is the monster -- and a report that let them blend into the
    worklist would send somebody counting frames on a picture that no override
    can help.
    """
    target = path or REPORT
    detected = sorted(p for p, (_c, _r, how) in result.grids.items() if how == DETECTED)
    by_hand = sorted(p for p, (_c, _r, how) in result.grids.items() if how == OVERRIDDEN)
    name_of = result.named
    lines = [
        "# How each sprite sheet is cut",
        "",
        f"Generated from `{version}` by "
        "`python -m idleonwikibot sprites --report`.",
        "",
        f"**{len(result.grids):,} sheets have a grid** -- {len(detected):,} worked "
        f"out from the picture, {len(by_hand):,} written down by hand in "
        "`overrides/sprite_grids.toml`. **"
        f"{len(result.unresolved):,} do not**, and those are cut into nothing "
        "rather than cut wrongly.",
        "",
        f"Of the ones that were cut, **{result.clean:,} came out clean** and "
        f"**{len(result.suspect):,} did not look like the cuts known to be "
        "right**. Those are listed below, worst first.",
        "",
        "The game does not ship the grid. It ships the sheet and the frame "
        "count, and the rest is worked out from the picture: the cells past the "
        "last frame have to be empty, which refuses almost every wrong answer. "
        "Checked against the twenty grids somebody had previously counted by "
        "hand for these same sheets -- 20 of 20.",
        "",
    ]
    missing = result.shipped - len(result.named)
    if missing > 0:
        lines += [
            "## Sheets that are not here",
            "",
            f"**{missing:,} of {result.shipped:,}.** Those sprites ship the "
            "picture and nothing can say whose it is, so they are not cut and "
            "not listed below. **They are a different worklist**: what is "
            "missing is the monster, not the grid, so no entry in "
            "`overrides/sprite_grids.toml` will help.",
            "",
            "A monster is tied to its sheet by *position* -- the kth animation "
            "in the game's resource table belongs to the kth sheet that ships. "
            "`extract.resources` reads every animation but stops vouching for "
            "the positions at the first record whose shape it cannot hold, "
            "because from there it cannot say which sheet it is against "
            "(decision 139). Past that point a sheet is named only where "
            "somebody has written the pairing into "
            "`overrides/sprite_sheets.toml`, and these are the ones nobody "
            "has. Some never will be: a few are plain copies of the sheet "
            "next door, and that file's header names the ones already "
            "identified.",
            "",
        ]
    lines += [
        "## Still to work out",
        "",
    ]
    if result.unresolved:
        lines += [
            "Open the sheet, count the frames across and down, and add an entry "
            "to `overrides/sprite_grids.toml` under the **key** -- that is what "
            "an override is written against, and it survives the renames a "
            "display name goes through. An entry always wins.",
            "",
            "| Monster | Key | Sheet | Why not |",
            "| --- | --- | --- | --- |",
        ]
        lines += [
            f"| {name_of.get(sheet_path, '--')} | "
            f"`{result.keys.get(sheet_path, '?')}` | "
            f"`{sheet_path.rsplit('/', 1)[-1]}` | {reason} |"
            for sheet_path, reason in sorted(
                result.unresolved.items(),
                key=lambda pair: name_of.get(pair[0], ""),
            )
        ]
    else:
        lines.append("Nothing. Every sheet has a grid.")
    lines += [
        "",
        "## Cuts that do not look like the ones known to be right",
        "",
        f"**{len(result.suspect):,} of {len(result.audits):,}.** Four things are "
        "measured against the envelope of the twenty cuts a human had already "
        "worked out by hand -- art running off the sides or top of a cell, empty "
        "frames, a frame's shape, and one frame far bigger than its neighbours. "
        "A cut outside that envelope is worth looking at; it is **not** proof it "
        "is wrong, because twenty samples are a narrow base and a genuinely long "
        "monster sits outside the shape band while being cut perfectly.",
        "",
        "**These are not written.** A monster sliced down the middle looks "
        "exactly like a good animation until somebody opens it, so the GIFs "
        "are withheld until the cut is vouched for. Look at the sheet, and "
        "write its grid into `overrides/sprite_grids.toml` under the key -- or "
        "pass `--include-suspect` to see what the detector did.",
        "",
        "| Monster | Key | Grid | Frames | Off the edges | Empty | Shape | "
        "Spread | What is odd |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for sheet_path in result.suspect:
        columns, rows, _how = result.grids[sheet_path]
        found = result.audits[sheet_path]
        lines.append(
            f"| {name_of.get(sheet_path, sheet_path)} | "
            f"`{result.keys.get(sheet_path, '?')}` | {columns} x {rows} | "
            f"{result.frames.get(sheet_path, 0)} | {found.edges:.2f} | "
            f"{found.blank:.0%} | {found.aspect:.2f} | {found.spread:.1f} | "
            f"{'; '.join(found.reasons)} |"
        )
    lines += ["", "## Cut by hand", ""]
    if by_hand:
        lines += ["| Monster | Key | Grid |", "| --- | --- | --- |"]
        lines += [
            f"| {name_of.get(q, q)} | `{result.keys.get(q, '?')}` | "
            f"{result.grids[q][0]} x {result.grids[q][1]} |"
            for q in by_hand
        ]
    else:
        lines.append("Nothing yet -- every grid so far came out of the picture.")
    lines += [
        "",
        f"## Cut automatically ({len(detected):,})",
        "",
        "| Monster | Key | Grid |",
        "| --- | --- | --- |",
    ]
    lines += [
        f"| {name_of.get(q, q)} | `{result.keys.get(q, '?')}` | "
        f"{result.grids[q][0]} x {result.grids[q][1]} |"
        for q in sorted(detected, key=lambda q: name_of.get(q, ""))
    ]
    lines.append("")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return target
