"""Where a version's pictures come from, and warming the cache while fetching them.

:mod:`export.images` knows how to name a picture and how to write it. It does not
know where the bytes live, because that answer differs per capture and is the
messy half:

* the **installed** game, for the build currently on disk;
* the **archived pak**, for any capture that archived its inputs, which is the
  ordinary case;
* the **frozen blob store**, for older captures whose paks no longer exist.
  ``archive/blobs/`` is the only surviving copy of 76 pictures;
* the **cache**, which is any of the above, already unpacked.

Fetching from a pak warms the cache on the way past. That is worth doing here
rather than as a separate pass: the bytes are in hand, unpacking them is the
expensive part and has already happened, and the app's side-by-side view wants
exactly these files a moment later.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.export.images import (
    Category,
    ImageExport,
    Progress,
    Source,
    export_images,
    from_pak,
    from_store,
)
from idleonwikibot.core.extract.images import unpack
from idleonwikibot.core.extract.manifest import Asset
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.bundle_reading import layout
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord

#: The asset kind whose bytes are wanted.
IMAGE_KIND = "IMAGE"


class NoPictures(Exception):
    """Nothing on this machine holds this version's art."""


@dataclass(frozen=True)
class PictureSource:
    """Where one version's pictures were found, and how to read them."""

    read: Source
    origin: str


def image_hashes(assets: list[AssetRecord]) -> dict[str, str]:
    """``asset id -> packed content hash``, for the images that have one."""
    return {row.id: row.hash for row in assets if row.kind == IMAGE_KIND and row.hash}


@dataclass(frozen=True)
class Pictures:
    """Where art can be read from on this machine, as one thing.

    The four travel together because :func:`picture_source` needs all four to
    choose between them, and both exports ask it the same question before doing
    anything else. Passed as four separate arguments they were five-sixths of
    one signature and two-thirds of another, and a caller reading either had to
    work out from the names which of them were about *where the bytes are* and
    which were about what to write.

    ``pak`` and ``manifest`` are the override, for a build not yet captured, and
    are only meaningful together: the asset list records each image's hash but
    not where in the pak it starts, so a pak on its own says nothing about where
    anything is.
    """

    #: Holds the archived paks and the frozen blob store.
    archive: Archive
    #: Warmed as a side effect whenever a pak is unpacked.
    cache: ImageCache
    #: An explicit pak -- the installed game's, usually -- taking priority over
    #: the archived one, so a fresh build can be exported before it is captured.
    pak: Pak | None = None
    #: The packed layout that goes with ``pak``. Required alongside it.
    manifest: list[Asset] | None = None


def picture_source(
    pictures: Pictures, entry: VersionEntry, assets: list[AssetRecord]
) -> PictureSource:
    """Decide where this version's pictures are read from.

    Args:
        pictures: Where art can be found on this machine.
        entry: Which capture.
        assets: That capture's ``assets.json`` rows, for the content hashes.

    Raises:
        NoPictures: If neither a pak nor a stored blob can supply the bytes. Said
            plainly rather than producing an export of nothing, which would read
            as a version that ships no art.
        ValueError: If a pak is given without its manifest.
    """
    archive, cache = pictures.archive, pictures.cache
    hashes = image_hashes(assets)
    if pictures.pak is not None:
        if pictures.manifest is None:
            raise ValueError(
                "A pak needs the manifest that goes with it: the asset list "
                "records each image's hash but not its offset."
            )
        return PictureSource(
            _warming(pictures.pak, pictures.manifest, hashes, cache),
            pictures.pak.origin,
        )

    archived = archived_pak(archive, entry)
    if archived is not None:
        packed = layout(archive.read_bundle(entry.sha256))
        return PictureSource(_warming(archived, packed, hashes, cache), archived.origin)

    if not hashes:
        raise NoPictures(
            f"{entry.label} has no pak archived and its asset list carries no "
            f"content hashes, so there is no way to reach its pictures."
        )
    return PictureSource(
        read=from_store(hashes, lambda d, s: picture_bytes(archive, cache, d, s)),
        origin="the stored blobs",
    )


def export_version_images(
    pictures: Pictures,
    entry: VersionEntry,
    assets: list[AssetRecord],
    names: dict[str, str],
    destination: Path,
    entry_categories: dict[str, Category] | None = None,
    progress: Progress | None = None,
) -> ImageExport:
    """Write one version's art out under readable names.

    Args:
        pictures: Where art can be found on this machine.
        entry: Which capture.
        assets: That capture's ``assets.json`` rows.
        names: ``asset path -> display name``, from ``AssetRepo``.
        destination: The version's ``exported/<v>/`` root.
        entry_categories: ``asset path -> Category``, deciding the folder.
        progress: Called with ``(done, total, "")`` per picture written. The
            total is the catalogue's own length, so the bar is backed by a real
            count -- see `core.cli.progress`.

    Raises:
        NoPictures: If nothing on this machine holds the bytes.
    """
    source = picture_source(pictures, entry, assets)
    return export_images(
        assets,
        names,
        source.read,
        destination,
        entry_categories,
        entry.label,
        progress=progress,
    )


def _warming(
    pak: Pak, manifest: list[Asset], hashes: dict[str, str], cache: ImageCache
) -> Source:
    """Read from a pak, putting each unpacked picture into the cache as it goes.

    Written through rather than cached in a second pass: the unpacking is the
    expensive part and it has already happened, and the app wants exactly these
    files the moment a changelog shows redrawn art.
    """
    read = from_pak(pak, manifest)

    def fetch(identifier: str) -> bytes:
        picture = read(identifier)
        digest = hashes.get(identifier)
        suffix = Path(identifier).suffix
        if digest is not None and not cache.has(digest, suffix):
            cache.blobs.add(digest, suffix, picture)
        return picture

    return fetch


def archived_pak(archive: Archive, entry: VersionEntry) -> Pak | None:
    path = archive.pak_path(entry.sha256)
    return Pak(data=path.read_bytes(), origin=str(path)) if path.is_file() else None


def picture_bytes(
    archive: Archive, cache: ImageCache, digest: str, suffix: str
) -> bytes:
    """One picture from the cache if it is there, from the frozen store if not.

    The one way anything should read an archived image. Going to
    :attr:`store.archive.Archive.blobs` directly returns what the pak stored,
    which for every image is a gzip stream. **A `.png` that is a gzip stream
    looks like a picture to everything except the thing that opens it**, and
    16,232 were written that way before anybody noticed.

    The frozen store holds packed bytes, so what comes out of it is unpacked here
    and written into the cache. It is lossless and fully checked: the archived
    filename *is* the packed hash, so the bytes verify before they are touched.

    Raises:
        FileNotFoundError: If neither store has it.
        NotAnImage: If the stored bytes will not decompress.
    """
    if cache.has(digest, suffix):
        return cache.read(digest, suffix)
    packed = archive.blobs.read(digest, suffix)
    picture = unpack(packed)
    if picture is packed:
        # Not gzipped, so the frozen store already held the picture. Nothing to
        # seed and nothing to fix; every one of 1.19's 16,232 blobs is gzipped,
        # so this is the branch that never fires and is here rather than assumed.
        return picture
    cache.blobs.add(digest, suffix, picture)
    return picture


