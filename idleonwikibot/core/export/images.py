"""The game's art, written out under names a person can read.

The archive and the export want two different things, and the difference between
them is the reason neither replaces the other:

============  ================  ==============  ====================================
              keyed by          deduplicated    for
============  ================  ==============  ====================================
the store     content hash      across versions keeping art a patch has since redrawn
the export    the asset's name  no, one per     looking at, and the wiki
                                version
============  ================  ==============  ====================================

A hash-named file is unusable by a person; a name-keyed directory cannot
deduplicate and does not survive a rename. This module is the second one.

**How a file is named**, measured on 1.20 rather than assumed:

* a display name where the catalogue has one -- ``Owlio Card.png``;
* **disambiguated by the internal name when the display name is shared**, because
  a display name is *not* unique: 352 of them cover 1,566 images, and ``DONTFILL``
  alone covers 278. So those become ``DONTFILL (Ccards27).png``;
* the internal name alone for the 76.1% with no display name. It is unique --
  0 collisions across all 17,440 images -- it is what the game's own code calls
  the file, and inventing something that reads better would be a name nobody
  can look up.

Mirroring the pak path was the obvious alternative and buys nothing: 16,477 of
17,440 images live in ``assets/data``, so it is one flat directory either way.

**Where a file goes.** *The repository decides*: a
picture some repository accounts for is filed by that repository, and where the
row it resolves to carries a category of its own -- a card set -- that is the
leaf. Everything no repository accounts for, which is 73% of them, goes under
:data:`OTHER` keeping the family directory and the clustered group above it.

::

    images/Cards/Blunder Hills/Green Mushroom Card.png
    images/Item/EquipmentHats/Bucket Hat.png
    images/_other/aBrew/aBrewBar/aBrewBar0.png
    images/_other/_loose/Beach.png

A row category **replaces** the family directory rather than sitting above it.
The set is already the grouping a reader wants; ``Blunder Hills/CardsA/`` would
subdivide it by the spelling of the filename, which is the thing this whole
arrangement inverts.

A family of *one* is not a family, and 2,377 of the 3,284 are exactly that, so
the threshold is two. That is deliberately not
:data:`core.tools.assets.asset_families.MIN_MEMBERS`, which is 8: that number answers "is
this family a rendered table worth binding?", and this one answers "is this a
useful folder?".

Everything with no family at all goes to :data:`LOOSE` inside :data:`OTHER`. The
leading underscore is this project's existing mark for a name that is not one of
the game's own.

**Where a file went** is written down, not left to be inferred from totals.
:data:`INDEX` records every catalogued image against the path it
was written to, the reason it was excluded, or the reason it could not be
written, and :meth:`ImageExport.reconcile` refuses to finish unless those three
cover the catalogue exactly once. The counts this replaces summed correctly
while 631 sprite atlases were unfindable -- they had been renamed to the names
the game's own resource table gives them, and no total can see a rename.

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

import json
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.image_groups import group_families
from idleonwikibot.core.export.writes import Writes
from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.images import NotAnImage, png_dimensions, unpack
from idleonwikibot.core.extract.manifest import Asset
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.text import file_stem
from idleonwikibot.models.plumbing.assets.asset import split_family
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord
from idleonwikibot.repos._core.overrides import scale_families

#: Where the exported images go, under ``exported/<version>/``. Gitignored with
#: the rest of that tree.
IMAGES_DIR = "images"

#: Images with no family, and families too small to be worth a directory.
#: Underscored like ``_assets.json``: not one of the game's own names.
LOOSE = "_loose"

#: Everything no repository accounts for -- 73% of the pictures on 1.20a. The
#: pictures worth filing are the ones tied to a repository; these are the rest.
#: Underscored for the same reason as :data:`LOOSE`.
OTHER = "_other"

#: The reconciliation, written beside the pictures. Says where every catalogued
#: image went, or why it did not go anywhere.
INDEX = "_index.json"

#: How many members a family needs before it gets its own directory: one is not a
#: family. See the module docstring for why this is not the family tool's 8.
MIN_FOR_DIRECTORY = 2

#: The one kind exported. Sounds and music are 51 MB between them and nothing
#: looks at a ``.mp3`` to see what changed.
IMAGE_KIND = "IMAGE"

#: The suffix on the game's second, 1x-scale copy of a picture it already ships.
#: 2,244 images carry it. Only the standard scale is wanted, so these are left
#: out of the export, which is for looking at.
#:
#: **It is not the only spelling.** The ``Cards*`` families are the 1x copies of
#: ``2Cards*`` and say nothing of the sort in their names, so the rest are named
#: in ``overrides/layout/scale_families.toml`` and skipped the same way.
#:
#: They stay in the **catalogue**, and that difference is the point. `_assets.json`
#: and `AssetRepo` are the complete inventory of what the game ships, and the
#: asset diff reads them to say what a patch redrew; dropping a file there would
#: make a redrawn 1x copy invisible. Dropping it *here* only means nobody has to
#: scroll past a second copy of every picture.
SCALE_SUFFIX = "_x1"

#: The reason recorded in :data:`INDEX` against a picture left out for being a
#: second copy. Two spellings, one idea, so the index says which one applied.
SCALE_REASON = f"1x copy ({SCALE_SUFFIX})"
FAMILY_REASON = "1x copy (a family in overrides/layout/scale_families.toml)"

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


@dataclass(frozen=True, slots=True)
class Category:
    """Where a repository says one picture belongs.

    Two parts rather than one string, because they mean different things to the
    layout: :attr:`repository` is the folder every picture that repository
    accounts for shares, and :attr:`row` is the one row's own grouping -- a card
    set -- which **replaces** the family directory rather than sitting above it.
    Joining them into ``Cards/Blunder Hills`` would leave the layout unable to
    tell that apart from a repository whose own category is nested, as
    ``Worlds/3`` is.
    """

    repository: str
    #: The bound row's own category, where it has one. Empty otherwise, which is
    #: every repository but `CardRepo` today.
    row: str = ""


class Unreconciled(Exception):
    """The export cannot account for every catalogued image, by file."""


@dataclass
class ImageExport:
    """What one image export wrote, and where every catalogued image went."""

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
    #: Images no repository accounts for, which went under :data:`OTHER`.
    other: int = 0
    #: 1x-scale copies left out on purpose. Counted, not silent: an image absent
    #: from the export with no number beside it reads as one the game does not
    #: ship.
    scale_copies: int = 0
    #: ``id -> why``, for anything that could not be written. Never silent: an
    #: image missing from the export with no reason given is indistinguishable
    #: from one the game does not ship.
    skipped: dict[str, str] = field(default_factory=dict)
    #: ``asset id -> where it was written``, relative to :attr:`root`. This is
    #: the answer to "where did this picture go", which no count can give: the
    #: export *renames*, so 631 pictures can be present under other names while
    #: every total reconciles perfectly.
    placed: dict[str, str] = field(default_factory=dict)
    #: ``asset id -> why it was left out on purpose``, as against
    #: :attr:`skipped`, which is why it could not be written at all.
    excluded: dict[str, str] = field(default_factory=dict)

    def reconcile(self, catalogued: list[str]) -> None:
        """Check every catalogued image is accounted for exactly once, by file.

        Raises:
            Unreconciled: If an id is in none of the three, in more than one, or
                if two pictures were written to one path. That last one is what
                arithmetic cannot see -- an overwritten file leaves every total
                intact and takes a picture with it.
        """
        seen = Counter(list(self.placed) + list(self.excluded) + list(self.skipped))
        known = set(catalogued)
        missing = [key for key in catalogued if key not in seen]
        twice = [key for key, count in seen.items() if count > 1]
        stray = [key for key in seen if key not in known]
        targets = Counter(self.placed.values())
        collided = [path for path, count in targets.items() if count > 1]
        if missing or twice or stray or collided:
            raise Unreconciled(
                f"{len(catalogued):,} catalogued images do not reconcile with "
                f"the export: {len(missing)} unaccounted for "
                f"(e.g. {missing[:3]}), {len(twice)} accounted for twice "
                f"(e.g. {twice[:3]}), {len(stray)} not in the catalogue "
                f"(e.g. {stray[:3]}), {len(collided)} paths written more than "
                f"once (e.g. {collided[:3]})."
            )

    def catalogued(self) -> int:
        """How many images this export was asked to account for."""
        return len(self.placed) + len(self.excluded) + len(self.skipped)

    def index(self, version: str = "") -> dict[str, Any]:
        """The reconciliation, as it is written to :data:`INDEX`."""
        return {
            "version": version,
            "catalogued": self.catalogued(),
            "written": self.placed,
            "excluded": self.excluded,
            "skipped": self.skipped,
        }

    def render(self) -> str:
        total = self.catalogued()
        lines = [f"images -> {self.root}"]
        lines.append(f"  catalogued     : {total:,}")
        lines.append(f"  written        : {self.written:,}")
        lines.append(f"  disambiguated  : {self.disambiguated:,}")
        lines.append(f"  directories    : {self.directories:,}")
        lines.append(f"  groups         : {self.groups:,}")
        lines.append(f"  no repository  : {self.other:,} -> {OTHER}/")
        lines.append(f"  loose          : {self.loose:,} -> {OTHER}/{LOOSE}/")
        lines.append(f"  1x copies left : {self.scale_copies:,}")
        lines.append(f"  skipped        : {len(self.skipped):,}")
        for identifier, reason in list(self.skipped.items())[:10]:
            lines.append(f"    {identifier}: {reason}")
        if len(self.skipped) > 10:
            lines.append(f"    ... and {len(self.skipped) - 10} more")
        # Said as a sentence rather than left to the reader to add up. What this
        # replaces was a set of totals that summed correctly while 631 pictures
        # were unfindable, because the export had renamed them.
        lines.append(
            f"  every one of the {total:,} catalogued images is written, "
            f"excluded or skipped, and named in {INDEX}"
        )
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


#: Called with how many pictures are written, how many there are, and a name.
#: The total is the catalogue's own length, taken before the loop.
Progress = Callable[[int, int, str], None]


def _catalogued(
    assets: list[AssetRecord], result: ImageExport
) -> list[AssetRecord]:
    """The image rows worth writing, recording why each of the rest is not.

    What comes out is the real denominator for the run: every scale copy has
    already been left out, so a progress bar counts what will be written.
    """
    keeping = []
    shipped = frozenset(row.id for row in assets)
    for row in assets:
        if row.kind != IMAGE_KIND:
            continue
        identifier = row.id
        reason = _left_out(identifier, shipped)
        if reason:
            result.excluded[identifier] = reason
        else:
            keeping.append(row)
    result.scale_copies = len(result.excluded)
    return keeping


def _readable(source: Source, identifier: str, result: ImageExport) -> bytes | None:
    """One picture's bytes, or ``None`` with the reason recorded.

    Checked by **decoding its dimensions**, not by looking at the first eight
    bytes. The bug this replaces produced 16,232 files whose first bytes were
    exactly the tell, and a signature check would have passed every one of them
    once the signature was written.
    """
    try:
        picture = source(identifier)
    except (ExtractionError, KeyError, FileNotFoundError, NotAnImage) as error:
        result.skipped[identifier] = f"{type(error).__name__}: {error}"
        return None
    try:
        png_dimensions(picture)
    except NotAnImage as error:
        result.skipped[identifier] = str(error)
        return None
    return picture


def export_images(
    assets: list[AssetRecord],
    names: dict[str, str],
    source: Source,
    destination: Path,
    categories: dict[str, Category] | None = None,
    version: str = "",
    progress: Progress | None = None,
) -> ImageExport:
    """Write every image out under the name a person would call it.

    Args:
        assets: The rows of ``_assets.json``.
        names: ``asset path -> display name``, from ``AssetRepo``.
        source: Where the picture bytes come from.
        destination: The version's ``exported/<v>/`` root; images go beneath it.
        categories: ``asset path -> Category``, from
            ``VersionEntry.asset_categories``. Where a repository accounts for a
            picture, that is the folder it goes in; everything else goes under
            ``_other/`` keeping its clustered grouping. Optional so a test can
            exercise the naming without building an archive.
        version: The capture's label, recorded in the index. Cosmetic.

    Every file written is checked by decoding it rather than by its signature.
    See `_readable`, which is where that check lives.

    Raises:
        Unreconciled: If the catalogue and what was written do not agree file by
            file. Raised rather than reported, because an export that cannot say
            where a picture went cannot be trusted about where any of them
            went.
    """
    root = destination / IMAGES_DIR
    root.mkdir(parents=True, exist_ok=True)
    result = ImageExport(root=root)

    every_image = [row for row in assets if row.kind == IMAGE_KIND]
    images = _catalogued(assets, result)
    filenames = _filenames(images, names)
    folders = _folders(images, categories or {})
    made: set[Path] = set()
    total = len(images)
    writes = Writes()
    for written_so_far, row in enumerate(images, start=1):
        identifier = row.id
        if progress is not None:
            progress(written_so_far, total, "")
        filename = filenames[identifier]
        if filename.endswith(f"({file_stem(identifier)})"):
            result.disambiguated += 1
        picture = _readable(source, identifier, result)
        if picture is None:
            continue
        folder = folders[identifier]
        if folder == Path(OTHER) / LOOSE:
            result.loose += 1
        if folder.parts and folder.parts[0] == OTHER:
            result.other += 1
        # Not made up front: a family of unreadable pictures leaves no empty directory.
        if folder not in made:
            (root / folder).mkdir(parents=True, exist_ok=True)
            made.add(folder)
        target = folder / f"{filename}{Path(identifier).suffix}"
        writes.write(root / target, picture)
        result.placed[identifier] = target.as_posix()
        result.written += 1
    writes.finish()
    result.directories = len(made - {Path(OTHER) / LOOSE})
    result.groups = len({f.parent for f in made if f.parent != Path()})
    result.reconcile([row.id for row in every_image])
    (root / INDEX).write_text(
        json.dumps(result.index(version), indent=1), encoding="utf-8"
    )
    return result


def _refuse_shared_directories(
    folders: dict[str, Path],
    family_of: dict[str, str | None],
    categories: dict[str, Category],
    directoried: set[str],
) -> None:
    """Refuse two families landing in one leaf directory.

    Only families that got a leaf directory of their own are checked. Two
    families sharing a *category* folder is ordinary and expected -- ``Item/``
    holds hundreds of them -- so the guard is about two leaves sanitising onto
    one path, which would put one family's pictures among another's. A family
    whose pictures were filed by a row category has no leaf of its own and is
    not checked: several families legitimately land in one card set.

    Raises:
        ValueError: If two families want the same directory after sanitising.
            The families come from filenames the filesystem already holds, so
            this cannot happen from the data -- and putting one family's
            pictures in another's folder is not something to discover from a
            wrong picture on a wiki.
    """
    claimed: dict[str, str] = {}
    for identifier, folder in folders.items():
        family = family_of[identifier]
        category = categories.get(identifier)
        if family is None or family not in directoried:
            continue
        if category is not None and category.row:
            continue
        if claimed.setdefault(_key(str(folder)), family) != family:
            raise ValueError(
                f"Families {claimed[_key(str(folder))]!r} and {family!r} both "
                f"want the directory {folder.as_posix()!r}."
            )


def _folders(
    images: list[AssetRecord], categories: dict[str, Category]
) -> dict[str, Path]:
    """Which directory each image belongs in.

    Three rules in priority order (decisions 125, 128):

    * a repository row's own category -- a card set -- is the leaf, and
      **replaces** the family directory: the set is already the grouping, and
      subdividing it by the spelling of the filename is what this inverts;
    * a repository's own category is the folder above the family;
    * everything no repository accounts for goes under :data:`OTHER`, keeping
      the family and group directories decisions 123-124 gave it.

    Raises:
        ValueError: If two families want the same directory after sanitising.
            See `_refuse_shared_directories`.
    """
    family_of = {
        row.id: split_family(file_stem(row.id))[0] for row in images
    }
    sizes = Counter(f for f in family_of.values() if f is not None)
    directoried = {
        family
        for family in sizes
        if sizes[family] >= MIN_FOR_DIRECTORY and _clean(family)
    }
    groups = group_families(directoried)

    def leaf(family: str | None) -> Path | None:
        """The family's own directory, where it has earned one."""
        if family is None or family not in directoried:
            return None
        return Path(_clean(family))

    def folder_for(identifier: str, family: str | None) -> Path:
        category = categories.get(identifier)
        if category is not None:
            if category.row:
                return (
                    _path(f"{category.repository}/{category.row}") or Path(OTHER)
                )
            above = _path(category.repository)
            here = leaf(family)
            if above is None:
                return here or Path(OTHER)
            # An item with no family still belongs with the items, not adrift.
            return above / here if here else above
        here = leaf(family)
        if here is None:
            return Path(OTHER) / LOOSE
        above = _path(groups.get(family or ""))
        return Path(OTHER) / above / here if above else Path(OTHER) / here

    folders = {
        identifier: folder_for(identifier, family)
        for identifier, family in family_of.items()
    }
    _refuse_shared_directories(folders, family_of, categories, directoried)
    return folders


def _filenames(
    images: list[AssetRecord], names: dict[str, str]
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
        identifier = row.id
        display = names.get(identifier, "")
        wanted[identifier] = _clean(display) or file_stem(identifier)

    # Counted rather than re-scanned per name: 17,440 assets make the quadratic
    # form 300 million comparisons, which is minutes for an answer that is one pass.
    shared = {
        name for name, count in Counter(_key(n) for n in wanted.values()).items()
        if count > 1
    }
    resolved = {
        identifier: (f"{name} ({file_stem(identifier)})" if _key(name) in shared else name)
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


def _left_out(identifier: str, shipped: frozenset[str]) -> str:
    """Why this picture is not exported, or "" if it is.

    Two spellings of one thing. An ``_x1`` file whose standard copy ``shipped``
    holds says it itself (one with none is the picture); the ``Cards*`` families are the same idea written differently and
    can only be known by being told (:func:`repos.overrides.scale_families`).
    Both stay in the catalogue -- the asset diff reads that to say what a patch
    redrew, and a copy missing from it would hide a redraw.
    """
    stem = file_stem(identifier)
    if stem.endswith(SCALE_SUFFIX):
        return SCALE_REASON if identifier.replace(stem, stem.removesuffix(SCALE_SUFFIX)) in shipped else ""
    family, _index = split_family(stem)
    if family is not None and family in scale_families():
        return FAMILY_REASON
    return ""


def _key(name: str) -> str:
    """What counts as the same filename here.

    Case-folded, because the filesystem this runs on treats ``Firebomb.png`` and
    ``FireBomb.png`` as one file and would keep whichever was written last.
    """
    return name.casefold()


def _clean(name: str) -> str:
    """A display name a filesystem will accept, or "" if nothing survives."""
    cleaned = _ILLEGAL.sub("_", name).strip()
    # Windows silently drops a trailing dot or space, so two names differing only
    # there would land on one file.
    cleaned = cleaned.rstrip(" .")
    if cleaned.lower() in _RESERVED:
        cleaned = f"{cleaned}_"
    return cleaned
