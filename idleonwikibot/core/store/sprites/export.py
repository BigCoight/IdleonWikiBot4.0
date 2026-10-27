"""One build's sprite sheets cut into pictures: by hand where a grid is recorded, automatically otherwise, with what was withheld and overwritten."""

from __future__ import annotations

import io
import json
import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image

from idleonwikibot.core.export.images import IMAGES_DIR, INDEX, Progress
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.sprites import animate
from idleonwikibot.core.sprites.audit import Audit, Verdict, audit, choose
from idleonwikibot.core.sprites.grid import Grid, candidates
from idleonwikibot.core.sprites.grouping import sprite_folder
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import Pictures, PictureSource, picture_source
from idleonwikibot.core.store.sprites.find import Sheet, find_sheets
from idleonwikibot.core.text import file_stem
from idleonwikibot.repos._core.overrides import sprite_grids, unfilled_grids
from idleonwikibot.repos._core.places import key_of

#: ``sprite-2-158`` -- a sprite id and the sheet's place among that sprite's
#: files. The same shape `repos.misc.asset_repo` names by; here it is only used
#: to ask which sprite a sheet belongs to.
SHEET = re.compile(r"sprite-(\d+)-\d+$")


#: How a sheet was cut, for the report. The distinction is the point: a grid a
#: person wrote down and a grid worked out from the pixels are not the same
#: claim, and the report must not read as though they were.
DETECTED, OVERRIDDEN, UNRESOLVED = "detected", "overridden", "unresolved"


class Overwritten(Exception):
    """Two sheets want one filename, so one animation would replace another."""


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
        _cut_one(result, sheet, source, overrides, include_suspect, claimed)
    return result


def _cut_one(
    result: SpriteExport,
    sheet: Sheet,
    source: PictureSource,
    overrides: dict[tuple[str, str], tuple[int, int]],
    include_suspect: bool,
    claimed: dict[Path, str],
) -> None:
    """Cut one sheet into its animations and write them, or record why it was not."""
    try:
        picture = Image.open(io.BytesIO(source.read(sheet.path))).convert("RGBA")
    except (OSError, KeyError, FileNotFoundError, NotAnImage) as error:
        result.unresolved[sheet.path] = f"{type(error).__name__}: {error}"
        return
    grid, how = _grid_for(sheet, picture, overrides)
    if grid is None:
        width, height = picture.size
        result.unresolved[sheet.path] = (
            f"no grid divides {width}x{height} into {sheet.frames} frames"
        )
        return
    measured = _record_cut(result, sheet, picture, grid, how)
    if _withhold(measured, how, include_suspect):
        result.withheld += 1
        return
    parts = animate.split(
        animate.cut(picture, grid, sheet.frames),
        sheet.moving_frame,
        sheet.death_frame,
    )
    if not parts:
        result.unresolved[sheet.path] = "the sheet cuts into no frames"
        return
    written = animate.write(parts, _folder(result.root, sheet), result.named[sheet.path])
    _claim(written.written, claimed, sheet)
    result.written += len(written.written)
    result.monsters += 1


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
            f"{sheet.display_name} ({file_stem(sheet.path)})"
            if (sheet.world, sheet.display_name) in shared
            else sheet.display_name
        )
        for sheet in found
    }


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
    stem = file_stem(sheet.path)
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
    from idleonwikibot.core.store.archived_version import ENEMY_CATEGORY, SPRITES

    folder = sprite_folder(sheet.monster, sheet.world, sheet.companion)
    return root / ENEMY_CATEGORY / SPRITES / folder
