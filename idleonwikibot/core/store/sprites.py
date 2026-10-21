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
which world             ``MonsterMapRepo``, for 112 of 223; the rest go to
                        ``_other``
the grid                nowhere -- detected, or overridden by hand
======================  ====================================================
"""

from __future__ import annotations

import io
import json
import os
import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import quote

from PIL import Image

from idleonwikibot import paths
from idleonwikibot.core.export.images import IMAGES_DIR, INDEX, Progress
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.sprites import animate
from idleonwikibot.core.sprites.audit import Audit, Verdict, audit, choose
from idleonwikibot.core.sprites.grid import Grid, candidates
from idleonwikibot.core.sprites.grouping import sprite_folder
from idleonwikibot.core.store.archive import Archive, ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import Pictures, picture_source
from idleonwikibot.core.store.rederive import CannotRederive, rederive
from idleonwikibot.repos.overrides import sprite_grids, unfilled_grids
from idleonwikibot.repos.places import key_of

#: ``sprite-2-158`` -- a sprite id and the sheet's place among that sprite's
#: files. The same shape `repos.misc.asset_repo` names by; here it is only used
#: to ask which sprite a sheet belongs to.
SHEET = re.compile(r"sprite-(\d+)-\d+$")

#: How a sheet was cut, for the report. The distinction is the point: a grid a
#: person wrote down and a grid worked out from the pixels are not the same
#: claim, and the report must not read as though they were.
DETECTED, OVERRIDDEN, UNRESOLVED = "detected", "overridden", "unresolved"

#: Where the grid report goes. Prose for a human, beside the other reports.
REPORT = paths.REPORTS_ROOT / "sprite-grids.md"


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
    #: ``asset path -> (width, height)``. In the report so a grid can be worked
    #: out without opening anything: the columns have to divide the width.
    sizes: dict[str, tuple[int, int]] = field(default_factory=dict)
    #: ``asset path -> every grid that could hold these frames``. Somebody
    #: checking a cut is choosing from this list, not solving for it, and the
    #: list is usually two or three long.
    options: dict[str, list[Grid]] = field(default_factory=dict)
    #: ``asset path -> where the image export wrote the sheet``, relative to
    #: ``images/``. Read from its ``_index.json`` rather than worked out again,
    #: so the report links the file that is actually there.
    pictures: dict[str, str] = field(default_factory=dict)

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
        waiting = len(unfilled_grids())
        if waiting:
            lines.append(
                f"  {waiting:,} sheets are waiting for somebody to say how they "
                f"divide. Look at them and type the grid:"
            )
            lines.append(
                "    python -m idleonwikibot.core.tools.assets.grid_check --version <v>"
            )
        lines.append(
            "  a sheet with no grid is cut into nothing rather than guessed at"
            + (
                "; every cut that fell outside the envelope has an entry "
                "vouching for it in overrides/sprites/sprite_grids.toml"
                if not self.withheld
                else ", and a cut that does not look like the ones known to be "
                "right is not written -- an entry in overrides/sprites/sprite_grids.toml "
                "is the vouching that releases it, or pass --include-suspect to "
                "look at what the detector did"
            )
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


def _record_cut(
    result: SpriteExport, sheet: Sheet, picture: Image.Image, grid: Grid, how: str
) -> Audit:
    """Put everything the report wants to say about one cut into the result.

    Recorded before the cut is judged, so a sheet that is withheld is still
    fully described: the report's whole purpose is that a withheld sheet can be
    checked without opening anything.
    """
    result.grids[sheet.path] = (grid.columns, grid.rows, how)
    result.audits[sheet.path] = audit(picture, grid, sheet.frames)
    result.frames[sheet.path] = sheet.frames
    result.sizes[sheet.path] = picture.size
    result.options[sheet.path] = candidates(picture, sheet.frames)
    result.detected += how == DETECTED
    result.overridden += how == OVERRIDDEN
    return result.audits[sheet.path]


def _withhold(measured: Audit, how: str, include_suspect: bool) -> bool:
    """Whether a cut is kept back rather than written.

    A grid somebody wrote down is not re-judged. The envelope is measured from
    twenty samples and a genuinely long monster falls outside it, so holding a
    hand-counted grid to it withheld the very cuts an override exists to rescue
    -- the entry is the vouching. Still audited, and still listed in the report,
    so an entry that has gone stale is visible rather than silent.
    """
    return (
        measured.verdict is Verdict.Suspect
        and how != OVERRIDDEN
        and not include_suspect
    )


def _claim(written: Iterable[Path], claimed: dict[Path, str], sheet: Sheet) -> None:
    """Record which sheet each written file belongs to, refusing a collision.

    Raises:
        Overwritten: If two sheets still want one filename after
            disambiguation. It cannot happen from the data -- the sheet's
            internal name is unique -- so it would mean the disambiguation
            itself is broken, and writing one monster's animation over
            another's is not something to find out from a wrong picture on a
            wiki.
    """
    for target in written:
        if target in claimed:
            raise Overwritten(
                f"{claimed[target]} and {sheet.path} both want "
                f"{target.name!r}. One animation would silently replace the "
                f"other, and a monster missing from the output looks exactly "
                f"like a monster the game ships no sprites for."
            )
        claimed[target] = sheet.path


def export_version_sprites(
    pictures: Pictures,
    version: ArchivedVersion,
    destination: Path,
    include_suspect: bool = False,
    progress: Progress | None = None,
    archive: Archive | None = None,
) -> SpriteExport:
    """Cut every monster sheet in a capture into its animations.

    Args:
        pictures: Where art can be found on this machine. Its cache is warmed on
            the way past, as the image export does.
        version: The capture to cut.
        destination: The version's ``exported/<v>/`` root.
        include_suspect: Write the cuts that do not look like the ones known to
            be right, as well as the ones that do. Off by default: a monster
            sliced down the middle is a plausible-looking file in place of a
            real one, which is the thing this project refuses everywhere else,
            and it is indistinguishable from a good one until somebody opens it.
            On, for looking at what the detector did.
        archive: Lets a capture whose sheets carry no monster key be read from
            its re-derivation. See :func:`find_sheets`.

    Raises:
        NoPictures: If nothing on this machine holds this version's art.
        Overwritten: If two sheets still want one filename after
            disambiguation. See `_claim`.
    """
    entry = version.entry
    assets = version.read(Artefact.ASSETS)
    source = picture_source(pictures, entry, assets)
    overrides = sprite_grids()
    root = destination / IMAGES_DIR
    result = SpriteExport(root=root)
    found, refused = find_sheets(version, archive)
    result.unresolved.update(refused)
    result.shipped = _shipped(version, found)
    result.pictures = _pictures(root)
    names = _names(found)
    claimed: dict[Path, str] = {}

    # `found` is the sheet list, enumerated before anything is cut, so the
    # denominator is real -- 219 on the current build.
    total = len(found)
    for index, sheet in enumerate(found, start=1):
        if progress is not None:
            progress(index, total, sheet.monster)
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
        measured = _record_cut(result, sheet, picture, grid, how)
        if _withhold(measured, how, include_suspect):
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
        written = animate.write(parts, _folder(root, sheet), names[sheet.path])
        _claim(written.written, claimed, sheet)
        result.written += len(written.written)
        result.monsters += 1
    return result


def _pictures(root: Path) -> dict[str, str]:
    """``asset path -> where the image export wrote it``, from ``_index.json``.

    Read rather than recomputed. The two exports name a file the same way by
    construction, and **"by construction" is not evidence that a file is there**:
    the index is the image export's own record of what it wrote, so a link built
    from it points at a file that exists. Empty where the images have not
    been exported, which only costs the report its links.
    """
    index = root / INDEX
    if not index.is_file():
        return {}
    written = json.loads(index.read_text(encoding="utf-8")).get("written", {})
    return {str(k): str(v) for k, v in written.items()} if isinstance(written, dict) else {}


def _shipped(version: ArchivedVersion, found: list[Sheet]) -> int:
    """How many sheets the sprites represented in `found` ship in total.

    Counted per sprite id rather than across the whole catalogue, because most
    numbered sprites are scenery: the question the report has to answer is "of
    the sheets belonging to the actors that can be named at all, how many are
    named", and every other sprite would only pad the denominator.
    """
    rows = version.read(Artefact.DATA).get(key_of("AssetRepo"), {})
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

    A monster can have more than one sheet -- two do, both called `Ghost` -- and
    the game's own animation list is where that comes from, so it is a fact
    rather than a fault. The second one takes the sheet's internal name after it,
    which is the same rule a shared display name takes everywhere else.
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
    sheet: Sheet, picture: Image.Image, overrides: dict[tuple[str, str], tuple[int, int]]
) -> tuple[Grid | None, str]:
    """The grid to cut on, and whether a person or the pixels decided it.

    An entry naming this sheet outright wins over one naming only the monster,
    so a monster with two sheets can have a grid for each and one with a single
    sheet needs no stem at all.

    An override that does not divide the sheet is **refused rather than used**.
    A hand-written grid is the more trusted of the two, so a wrong one would
    otherwise be the hardest kind of mistake to see -- and the sheet is not
    available where the file is read, so this is the first place the check can
    happen.
    """
    stem = _stem(sheet.path)
    written = overrides.get((sheet.monster, stem)) or overrides.get((sheet.monster, ""))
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
    from idleonwikibot.core.store.archive import ENEMY_CATEGORY, SPRITES

    folder = sprite_folder(sheet.monster, sheet.world, sheet.companion)
    return root / ENEMY_CATEGORY / SPRITES / folder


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


def _embed(result: SpriteExport, sheet_path: str, report: Path) -> str:
    """The sheet itself, so a page of these reads as a contact sheet."""
    placed = result.pictures.get(sheet_path)
    if not placed:
        return "_(the images have not been exported, so there is nothing to show)_"
    where = os.path.relpath(result.root / placed, report.parent).replace("\\", "/")
    return f"![{result.named.get(sheet_path, sheet_path)}]({quote(where)})"


def _still_blank(result: SpriteExport) -> str:
    """How many stubs are waiting, phrased for the middle of a paragraph."""
    waiting = len(unfilled_grids())
    if not waiting:
        return "None are still blank."
    return f"**{waiting:,} are still blank.**"


def _vouching(result: SpriteExport) -> list[str]:
    """What the suspect list means today: a worklist, or a page of receipts.

    The same sheets are listed either way, because the audit goes on measuring a
    hand-written grid even though it no longer overrules one -- that is how an
    entry that has gone stale stays visible. What changes is whether anything is
    being withheld, and saying "these are not written" over a page of written
    animations is the kind of stale sentence that costs a reader their trust in
    the rest of it.
    """
    if not result.withheld:
        return [
            "**All of these are written.** Every one has an entry in "
            "`overrides/sprites/sprite_grids.toml`, which is a vouching as well as a "
            "grid: somebody looked at the sheet and said how it divides, so the "
            "envelope no longer gets a say.",
            "",
            "They stay listed because the audit still measures them. An entry "
            "that has gone stale -- a sheet redrawn in a patch, a grid typed "
            "wrong -- shows up here rather than nowhere.",
        ]
    return [
        f"**{result.withheld:,} of these are not written.** A monster sliced "
        "down the middle looks exactly like a good animation until somebody "
        "opens it, so the GIFs are withheld until the cut is vouched for.",
        "",
        f"**Every one is already written out in `overrides/sprites/sprite_grids.toml` "
        f"as a stub**, grid left at `0 x 0`, in this order. Filling one in is "
        f"typing two numbers over the zeros, and the entry releases the GIFs. "
        f"{_still_blank(result)}",
        "",
        "**Do not fill them in by hand.** `python -m "
        "idleonwikibot.core.tools.assets.grid_check --version <v>` shows each sheet with "
        "the grid drawn on it, redraws as you type, refuses one that does not "
        "divide the picture, and writes the entry for you. `--include-suspect` "
        "writes every cut as it stands, for looking at.",
    ]


def _link(result: SpriteExport, sheet_path: str, report: Path) -> str:
    """A link from the report to the sheet, so checking one is a click.

    Falls back to the file's own name where the images have not been exported.
    A name in backticks is still enough to find it; a link to a file that is
    not there is worse than no link.
    """
    placed = result.pictures.get(sheet_path)
    if not placed:
        return f"`{sheet_path.rsplit('/', 1)[-1]}`"
    where = os.path.relpath(result.root / placed, report.parent).replace("\\", "/")
    return f"[open]({quote(where)})"


def _others(result: SpriteExport, sheet_path: str) -> str:
    """The grids that also fit, so a person picks rather than solves.

    The chosen one is left out -- it is in its own column -- and the rest are
    every division of the sheet that holds the frames with nothing drawn past
    the last one. Usually one or two, which is a short enough list to look at.
    """
    columns, rows, _how = result.grids[sheet_path]
    rest = [
        f"{grid.columns}x{grid.rows}"
        for grid in result.options.get(sheet_path, [])
        if (grid.columns, grid.rows) != (columns, rows)
    ]
    return ", ".join(rest) if rest else "none -- no other grid divides it"


def _header(
    version: str, result: SpriteExport, detected: list[str], by_hand: list[str]
) -> list[str]:
    """The counts the rest of the page is a breakdown of."""
    return [
        "# How each sprite sheet is cut",
        "",
        f"Generated from `{version}` by "
        "`python -m idleonwikibot sprites --report`.",
        "",
        f"**{len(result.grids):,} sheets have a grid** -- {len(detected):,} worked "
        f"out from the picture, {len(by_hand):,} written down by hand in "
        "`overrides/sprites/sprite_grids.toml`. **"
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


def _sheets_not_here(result: SpriteExport) -> list[str]:
    """The sheets nothing can name, which are a different worklist.

    Empty where every shipped sheet is named. What is missing for these is the
    monster rather than the grid, so no entry in
    ``overrides/sprites/sprite_grids.toml`` will help, and letting them blend
    into the worklist above would send somebody counting frames on a picture no
    override can rescue.
    """
    missing = result.shipped - len(result.named)
    if missing <= 0:
        return []
    return [
        "## Sheets that are not here",
        "",
        f"**{missing:,} of {result.shipped:,}.** Those sprites ship the "
        "picture and nothing can say whose it is, so they are not cut and "
        "not listed below. **They are a different worklist**: what is "
        "missing is the monster, not the grid, so no entry in "
        "`overrides/sprites/sprite_grids.toml` will help.",
        "",
        "A monster is tied to its sheet by the animation's **own id**, which "
        "is the number in the filename, so a sheet here is not one the "
        "reader lost -- it is one the game's resource table ties to no "
        "monster this export holds. Six of them have no animation at all "
        "and are spare art; the rest carry an animation name that is not a "
        "monster's registration key.",
        "",
    ]


def _still_to_work_out(result: SpriteExport) -> list[str]:
    """The sheets with no grid: the half of the page that is a worklist.

    This is the half that matters. A report that only listed successes would
    leave these invisible, which is the whole reason the export refuses to guess
    at a grid rather than cutting a sheet badly.
    """
    heading = ["## Still to work out", ""]
    if not result.unresolved:
        return [*heading, "Nothing. Every sheet has a grid."]
    name_of = result.named
    return [
        *heading,
        "Open the sheet, count the frames across and down, and add an entry "
        "to `overrides/sprites/sprite_grids.toml` under the **key** -- that is what "
        "an override is written against, and it survives the renames a "
        "display name goes through. An entry always wins.",
        "",
        "| Monster | Key | Sheet | Why not |",
        "| --- | --- | --- | --- |",
        *(
            f"| {name_of.get(sheet_path, '--')} | "
            f"`{result.keys.get(sheet_path, '?')}` | "
            f"`{sheet_path.rsplit('/', 1)[-1]}` | {reason} |"
            for sheet_path, reason in sorted(
                result.unresolved.items(),
                key=lambda pair: name_of.get(pair[0], ""),
            )
        ),
    ]


def _suspect_cuts(result: SpriteExport, target: Path) -> list[str]:
    """The cuts outside the envelope the twenty hand-counted grids describe.

    Being outside it is worth looking at and is **not** proof the cut is wrong:
    twenty samples are a narrow base, and a genuinely long monster sits outside
    the shape band while being cut perfectly.
    """
    name_of = result.named
    lines = [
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
        *_vouching(result),
        "",
        "Most of the time there is nothing to choose. Of these "
        f"{len(result.suspect):,}, **{sum(1 for p in result.suspect if len(result.options.get(p, [])) < 2):,} "
        "have exactly one grid that divides the sheet at all**, so the only "
        "question is whether that grid is right. Every sheet is shown at the "
        "bottom of this page, in the same order.",
        "",
        "| Monster | Key | Sheet | Size | Grid | Frames | Other grids that "
        "fit | What is odd |",
        "| --- | --- | --- | --- | --- | ---: | --- | --- |",
    ]
    for sheet_path in result.suspect:
        columns, rows, _how = result.grids[sheet_path]
        width, height = result.sizes.get(sheet_path, (0, 0))
        lines.append(
            f"| {name_of.get(sheet_path, sheet_path)} | "
            f"`{result.keys.get(sheet_path, '?')}` | "
            f"{_link(result, sheet_path, target)} | "
            f"{width}x{height} | **{columns} x {rows}** | "
            f"{result.frames.get(sheet_path, 0)} | "
            f"{_others(result, sheet_path)} | "
            f"{'; '.join(result.audits[sheet_path].reasons)} |"
        )
    return lines


def _withheld_gallery(result: SpriteExport, target: Path) -> list[str]:
    """The same suspect list again as pictures, so checking one is scrolling."""
    if not result.suspect:
        return []
    name_of = result.named
    lines = [
        "",
        "## Every withheld sheet, in order",
        "",
        "The same list again as pictures, so checking one is scrolling "
        "rather than opening. Each is captioned with what the detector "
        "chose and what else would fit.",
        "",
    ]
    for sheet_path in result.suspect:
        columns, rows, _how = result.grids[sheet_path]
        width, height = result.sizes.get(sheet_path, (0, 0))
        others = _others(result, sheet_path)
        lines += [
            f"**{name_of.get(sheet_path, sheet_path)}** "
            f"`{result.keys.get(sheet_path, '?')}` -- {width}x{height}, "
            f"{result.frames.get(sheet_path, 0)} frames, detector chose "
            f"**{columns} x {rows}**"
            + (f", also fits {others}" if "none" not in others else ""),
            "",
            _embed(result, sheet_path, target),
            "",
        ]
    return lines


def _cut_by_hand(result: SpriteExport, by_hand: list[str]) -> list[str]:
    """The grids somebody counted off the picture and wrote down."""
    name_of = result.named
    heading = ["", "## Cut by hand", ""]
    if not by_hand:
        return [*heading, "Nothing yet -- every grid so far came out of the picture."]
    return [
        *heading,
        "| Monster | Key | Grid |",
        "| --- | --- | --- |",
        *(
            f"| {name_of.get(q, q)} | `{result.keys.get(q, '?')}` | "
            f"{result.grids[q][0]} x {result.grids[q][1]} |"
            for q in by_hand
        ),
    ]


def _cut_automatically(result: SpriteExport, detected: list[str]) -> list[str]:
    """The grids worked out from the picture, which is most of them."""
    name_of = result.named
    return [
        "",
        f"## Cut automatically ({len(detected):,})",
        "",
        "| Monster | Key | Grid |",
        "| --- | --- | --- |",
        *(
            f"| {name_of.get(q, q)} | `{result.keys.get(q, '?')}` | "
            f"{result.grids[q][0]} x {result.grids[q][1]} |"
            for q in sorted(detected, key=lambda q: name_of.get(q, ""))
        ),
        "",
    ]


def write_report(version: str, result: SpriteExport, path: Path | None = None) -> Path:
    """Write the grid report: what was cut on what, and what could not be.

    The page is these sections in this order, and each says in its own docstring
    what it is for and what it refuses. The unresolved half is the half that
    matters: those sheets need a human to count the grid off the picture and
    write it into ``overrides/sprites/sprite_grids.toml``.
    """
    target = path or REPORT
    detected = sorted(p for p, (_c, _r, how) in result.grids.items() if how == DETECTED)
    by_hand = sorted(p for p, (_c, _r, how) in result.grids.items() if how == OVERRIDDEN)
    lines = [
        *_header(version, result, detected, by_hand),
        *_sheets_not_here(result),
        *_still_to_work_out(result),
        *_suspect_cuts(result, target),
        *_withheld_gallery(result, target),
        *_cut_by_hand(result, by_hand),
        *_cut_automatically(result, detected),
    ]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return target
