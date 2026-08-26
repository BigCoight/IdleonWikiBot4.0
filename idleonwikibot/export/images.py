"""The game's art, written out under names a person can read.

Decision 92 asks for two different things and the difference between them is the
reason neither replaces the other:

============  ================  ==============  ====================================
              keyed by          deduplicated    for
============  ================  ==============  ====================================
the store     content hash      across versions keeping art a patch has since redrawn
the export    the asset's name  no, one per     looking at, and the wiki
                                version
============  ================  ==============  ====================================

A hash-named file is unusable by a person; a name-keyed directory cannot
deduplicate and does not survive a rename. This module is the second one.

**How a file is named** (decision 99, measured on 1.20 rather than assumed):

* a display name where the catalogue has one -- ``Owlio Card.png``;
* **disambiguated by the internal name when the display name is shared**, because
  a display name is *not* unique: 352 of them cover 1,566 images, and ``DONTFILL``
  alone covers 278. So those become ``DONTFILL (Ccards27).png``;
* the internal name alone for the 76.1% with no display name. It is unique --
  0 collisions across all 17,440 images -- it is what the game's own code calls
  the file, and decision 22 forbids inventing something that reads better.

Mirroring the pak path was the obvious alternative and buys nothing: 16,477 of
17,440 images live in ``assets/data``, so it is one flat directory either way.

**Where a file goes** (the maintainer, 2026-08-26): into a directory named for
its family, so ``UISkillIcon0.png`` through ``UISkillIcon689.png`` are one
folder rather than 690 files loose among 17,000 others -- and inside a group
above that where one applies, so ``aBrewBar`` and ``aBrewBox`` sit together
under ``aBrew/``. :mod:`export.image_groups` works out which; a family with no
group keeps its directory at the top level.

A family of *one* is not a family, and 2,377 of the 3,284 are exactly that, so
the threshold is two -- 907 directories holding 13,118 images. That is
deliberately not :data:`tools.asset_families.MIN_MEMBERS`, which is 8: that
number answers "is this family a rendered table worth binding?", and this one
answers "is this a useful folder?". Reusing it would be a false economy, and it
would leave 6,441 images -- 37% -- still in one flat directory.

Everything else goes to :data:`LOOSE`. The leading underscore is this project's
existing mark for a name that is not one of the game's own, and it keeps
``images/`` to directories rather than mixing 4,322 loose files among 907
folders.

**Filenames are unchanged**, and uniqueness stays global rather than becoming
per-directory. Scoping it per directory would drop most of the 1,566
disambiguating suffixes and read better -- but the same picture would then be
named differently depending on where the threshold happened to put it, and a
file's name should not depend on how many siblings it has.

This module imports :mod:`extract.pak`, which crosses a stage boundary the other
way round from usual. It is deliberate and it is narrow: the pictures exist only
inside ``default.pak``, no intermediate JSON carries them, and the alternative --
having the extractor write into ``exported/`` -- would put a stage-3 destination
inside stage 1.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.export.image_groups import group_families
from idleonwikibot.extract.errors import ExtractionError
from idleonwikibot.extract.images import NotAnImage, png_dimensions, unpack
from idleonwikibot.extract.manifest import Asset
from idleonwikibot.extract.pak import Pak
from idleonwikibot.models.misc.asset import split_family

#: Where the exported images go, under ``exported/<version>/``. Gitignored with
#: the rest of that tree.
IMAGES_DIR = "images"

#: Images with no family, and families too small to be worth a directory.
#: Underscored like ``_assets.json``: not one of the game's own names.
LOOSE = "_loose"

#: How many members a family needs before it gets its own directory. Two: a
#: family of one is not a family. See the module docstring for why this is not
#: the family tool's 8.
MIN_FOR_DIRECTORY = 2

#: The one kind exported. Sounds and music are 51 MB between them and nothing
#: looks at a ``.mp3`` to see what changed.
IMAGE_KIND = "IMAGE"

#: The suffix on the game's second, 1x-scale copy of a picture it already ships.
#: 2,244 images carry it. The maintainer, 2026-08-26: *"we can ignore the 1x, we
#: only care about the standard"* -- so they are left out of the export, which is
#: for looking at.
#:
#: They stay in the **catalogue**, and that difference is the point. `_assets.json`
#: and `AssetRepo` are the complete inventory of what the game ships, and the
#: asset diff reads them to say what a patch redrew; dropping a file there would
#: make a redrawn 1x copy invisible. Dropping it *here* only means nobody has to
#: scroll past a second copy of every picture.
SCALE_SUFFIX = "_x1"

#: Characters Windows will not put in a filename, plus the control range.
#: Measured on 1.20: exactly one display name contains any of these, and it is
#: the single character ``"``.
_ILLEGAL = re.compile(r'[<>:"/\\|?*\x00-\x1f]')

#: Device names Windows still reserves, whatever the extension. None of 1.20's
#: display names is one, but a name that silently became unopenable would be
#: exactly the plausible-looking output this project refuses to emit.
_RESERVED = frozenset(
    ["con", "prn", "aux", "nul"]
    + [f"com{n}" for n in range(1, 10)]
    + [f"lpt{n}" for n in range(1, 10)]
)

#: Reads one asset's *unpacked* bytes, given its id.
Source = Callable[[str], bytes]


@dataclass
class ImageExport:
    """What one image export wrote."""

    root: Path
    written: int = 0
    #: Assets whose name had to carry the internal name to stay unique.
    disambiguated: int = 0
    #: Family directories written, not counting :data:`LOOSE`.
    directories: int = 0
    #: Images that went to :data:`LOOSE` -- no family, or a family of one.
    loose: int = 0
    #: Group directories -- the folder above a family, where one applies.
    groups: int = 0
    #: 1x-scale copies left out on purpose. Counted, not silent: an image absent
    #: from the export with no number beside it reads as one the game does not
    #: ship.
    scale_copies: int = 0
    #: ``id -> why``, for anything that could not be written. Never silent: an
    #: image missing from the export with no reason given is indistinguishable
    #: from one the game does not ship.
    skipped: dict[str, str] = field(default_factory=dict)

    def render(self) -> str:
        lines = [f"images -> {self.root}"]
        lines.append(f"  written        : {self.written:,}")
        lines.append(f"  disambiguated  : {self.disambiguated:,}")
        lines.append(f"  directories    : {self.directories:,}")
        lines.append(f"  groups         : {self.groups:,}")
        lines.append(f"  loose          : {self.loose:,} -> {LOOSE}/")
        lines.append(f"  1x copies left : {self.scale_copies:,}")
        lines.append(f"  skipped        : {len(self.skipped):,}")
        for identifier, reason in list(self.skipped.items())[:10]:
            lines.append(f"    {identifier}: {reason}")
        if len(self.skipped) > 10:
            lines.append(f"    ... and {len(self.skipped) - 10} more")
        return "\n".join(lines)


def from_pak(pak: Pak, manifest: list[Asset]) -> Source:
    """Read pictures straight out of a packed asset blob.

    Raises:
        KeyError: If asked for an asset the manifest does not list. Looked up by
            id rather than indexed, because the manifest's order is the game's
            and an asset that moved should read as absent rather than as whatever
            now sits where it used to.
    """
    packed = {asset.id: asset for asset in manifest}

    def read(identifier: str) -> bytes:
        return unpack(pak.read(packed[identifier]))

    return read


def from_store(
    hashes: dict[str, str], read_blob: Callable[[str, str], bytes]
) -> Source:
    """Read pictures out of a blob store, by the hash the asset list recorded.

    This is what answers for a version whose pak no longer exists. 1.19 is the
    only one that will ever need it -- its inputs were never archived and Steam
    has overwritten them -- but that is precisely the version whose art is
    otherwise unreachable.
    """

    def read(identifier: str) -> bytes:
        return read_blob(hashes[identifier], Path(identifier).suffix)

    return read


def export_images(
    assets: list[dict[str, Any]],
    names: dict[str, str],
    source: Source,
    destination: Path,
    categories: dict[str, str] | None = None,
) -> ImageExport:
    """Write every image out under the name a person would call it.

    Args:
        assets: The rows of ``_assets.json``.
        names: ``asset path -> display name``, from ``AssetRepo``.
        source: Where the picture bytes come from.
        destination: The version's ``exported/<v>/`` root; images go beneath it.
        categories: ``asset path -> repository category``, from
            ``VersionEntry.asset_categories``. Where a repository accounts for a
            picture, that is the folder it goes in; the rest fall back to the
            family clustering. Optional so a test can exercise the naming
            without building an archive.

    Every file written is checked by **decoding its dimensions**, not by looking
    at its first eight bytes. The bug this replaces produced 16,232 files whose
    first bytes were exactly the tell, and a signature check would have passed
    every one of them once the signature was written.
    """
    root = destination / IMAGES_DIR
    root.mkdir(parents=True, exist_ok=True)
    result = ImageExport(root=root)

    every_image = [row for row in assets if row.get("kind") == IMAGE_KIND]
    images = [row for row in every_image if not _is_scale_copy(str(row["id"]))]
    result.scale_copies = len(every_image) - len(images)
    filenames = _filenames(images, names)
    folders = _folders(images, categories or {})
    made: set[Path] = set()
    for row in images:
        identifier = str(row["id"])
        filename = filenames[identifier]
        if filename.endswith(f"({_stem(identifier)})"):
            result.disambiguated += 1
        try:
            picture = source(identifier)
        except (ExtractionError, KeyError, FileNotFoundError, NotAnImage) as error:
            result.skipped[identifier] = f"{type(error).__name__}: {error}"
            continue
        try:
            png_dimensions(picture)
        except NotAnImage as error:
            result.skipped[identifier] = str(error)
            continue
        folder = folders[identifier]
        if folder == Path(LOOSE):
            result.loose += 1
        # Created here rather than up front, so a family whose every picture is
        # unreadable leaves no empty directory claiming it was exported.
        if folder not in made:
            (root / folder).mkdir(parents=True, exist_ok=True)
            made.add(folder)
        target = root / folder / f"{filename}{Path(identifier).suffix}"
        target.write_bytes(picture)
        result.written += 1
    result.directories = len(made - {Path(LOOSE)})
    result.groups = len({f.parent for f in made if f.parent != Path()})
    return result


def _folders(
    images: list[dict[str, Any]], categories: dict[str, str]
) -> dict[str, Path]:
    """Which directory each image belongs in.

    Raises:
        ValueError: If two families want the same directory after sanitising.
            The families come from filenames the filesystem already holds, so
            this cannot happen from the data -- and putting one family's
            pictures in another's folder is not something to discover from a
            wrong picture on a wiki.
    """
    family_of = {
        str(row["id"]): split_family(_stem(str(row["id"])))[0] for row in images
    }
    sizes = Counter(f for f in family_of.values() if f is not None)
    directoried = {
        family
        for family in sizes
        if sizes[family] >= MIN_FOR_DIRECTORY and _clean(family)
    }
    groups = group_families(directoried)

    def folder_for(identifier: str, family: str | None) -> Path:
        # The repository that accounts for the picture wins: `Copper.png` is an
        # item's icon whatever its filename happens to cluster with. Only where
        # nothing accounts for it -- 76% of them -- does the family's own
        # clustered group decide.
        above = _path(categories.get(identifier)) or _path(groups.get(family or ""))
        # A family whose whole name sanitises away has no directory to be in.
        if family is None or family not in directoried:
            # An item with no family still belongs with the items, not adrift.
            return above or Path(LOOSE)
        here = Path(_clean(family))
        return above / here if above else here

    folders = {
        identifier: folder_for(identifier, family)
        for identifier, family in family_of.items()
    }
    # Only families that got a leaf directory of their own are checked. Two
    # families sharing a *category* folder is ordinary and expected -- `Item/`
    # holds hundreds of them -- so the guard is about two leaves sanitising onto
    # one path, which would put one family's pictures among another's.
    claimed: dict[str, str] = {}
    for identifier, folder in folders.items():
        family = family_of[identifier]
        if family is None or family not in directoried:
            continue
        if claimed.setdefault(_key(str(folder)), family) != family:
            raise ValueError(
                f"Families {claimed[_key(str(folder))]!r} and {family!r} both "
                f"want the directory {folder.as_posix()!r}."
            )
    return folders


def _filenames(
    images: list[dict[str, Any]], names: dict[str, str]
) -> dict[str, str]:
    """One unique, readable stem per asset.

    Uniqueness is established rather than hoped for, and **case-insensitively**.
    Three things collide: a display name shared by several assets, which is
    common; two display names that sanitise to the same string, which is rare;
    and two that differ only in case, which on Windows is not a difference at
    all. The last one is not hypothetical -- measured on 1.20, three pairs do it
    (``Trench Fish``/``trench fish``, ``BasketBall``/``Basketball``,
    ``FireBomb``/``Firebomb``), and a case-sensitive check wrote 17,440 files
    and left 17,437 on disk, having silently overwritten three pictures.

    Raises:
        ValueError: If two assets still want one name after disambiguation. The
            internal names are unique, so this cannot happen from the data -- it
            would mean the fallback itself is broken, and writing one image over
            another is not something to discover from a wrong picture on a wiki.
    """
    wanted: dict[str, str] = {}
    for row in images:
        identifier = str(row["id"])
        display = names.get(identifier, "")
        wanted[identifier] = _clean(display) or _stem(identifier)

    # Counted rather than re-scanned per name: 17,440 assets make the quadratic
    # form 300 million comparisons, which is minutes for an answer that is one pass.
    shared = {
        name for name, count in Counter(_key(n) for n in wanted.values()).items()
        if count > 1
    }
    resolved = {
        identifier: (f"{name} ({_stem(identifier)})" if _key(name) in shared else name)
        for identifier, name in wanted.items()
    }
    if len({_key(name) for name in resolved.values()}) != len(resolved):
        clashing = sorted(
            name
            for name, count in Counter(_key(n) for n in resolved.values()).items()
            if count > 1
        )
        raise ValueError(
            f"{len(clashing)} image names are still not unique after "
            f"disambiguation, e.g. {clashing[:3]}. The internal name is supposed "
            f"to be unique and evidently is not."
        )
    return resolved


def _path(name: str | None) -> Path | None:
    """A category or group as a directory, or ``None`` if there is none.

    A category may be nested -- ``Worlds/3`` is two levels -- so each part is
    sanitised on its own rather than the slash being scrubbed into an
    underscore, which would make one directory called ``Worlds_3``.
    """
    if not name:
        return None
    parts = [cleaned for part in name.split("/") if (cleaned := _clean(part))]
    return Path(*parts) if parts else None


def _is_scale_copy(identifier: str) -> bool:
    """Whether this is the game's 1x copy of a picture it also ships full size."""
    return _stem(identifier).endswith(SCALE_SUFFIX)


def _key(name: str) -> str:
    """What counts as the same filename here.

    Case-folded, because the filesystem this runs on treats ``Firebomb.png`` and
    ``FireBomb.png`` as one file and would keep whichever was written last.
    """
    return name.casefold()


def _stem(identifier: str) -> str:
    """``assets/data/Ccards27.png`` -> ``Ccards27``. Unique across all 17,440."""
    return identifier.rsplit("/", 1)[-1].rsplit(".", 1)[0]


def _clean(name: str) -> str:
    """A display name a filesystem will accept, or "" if nothing survives."""
    cleaned = _ILLEGAL.sub("_", name).strip()
    # Windows silently drops a trailing dot or space, so two names differing only
    # there would land on one file.
    cleaned = cleaned.rstrip(" .")
    if cleaned.lower() in _RESERVED:
        cleaned = f"{cleaned}_"
    return cleaned
