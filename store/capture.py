"""Put one extracted version into the archive.

Capture reads what the pipeline has already written -- ``sections/<v>/`` and
``exported/<v>/`` -- rather than re-deriving any of it. That is deliberate: the
archive has to hold exactly the files the four comparisons read today, and
anything it recomputed could drift from them without either side noticing.

A version that is missing an artefact is captured anyway, with the artefact
recorded as absent. This is the ordinary case, not an edge one: 1.18 has no asset
list, and the historical codefiles have neither assets nor an export.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from export.diff import load_keyed
from export.json_export import compact
from extract.errors import ExtractionError
from extract.manifest import read_manifest
from extract.pak import Pak
from extract.runner import ASSETS_SECTION, DIGEST_LENGTH, RESOURCES_SECTION
from logic.diff import RULES_FILE
from store.archive import Archive
from store.blobs import digest_of
from store.entry import Artefact, VersionEntry

#: Where each artefact comes from in the live tree. ``sections`` and ``exported``
#: name which root it is relative to.
SOURCES: dict[Artefact, tuple[str, str]] = {
    Artefact.MANIFEST: ("sections", "_manifest.json"),
    Artefact.ASSETS: ("sections", f"{ASSETS_SECTION}.json"),
    Artefact.RULES: ("exported", f"logic/{RULES_FILE}"),
}

#: Not captured. The resource table only exists to name assets during extraction,
#: and those names reach the archive inside ``AssetRepo`` in ``data.json``.
UNCAPTURED = (RESOURCES_SECTION,)

#: The one kind of asset whose bytes are stored. Sounds and music are 51 MB
#: between them on 1.19 and no changelog has ever shown one.
STORED_KIND = "IMAGE"


class CaptureError(Exception):
    """A version cannot be captured as it stands."""


@dataclass(frozen=True)
class ImageSource:
    """The bundle and blob a version's image bytes can be read out of.

    Both are needed and neither is in the archive: ``_assets.json`` records each
    image's content hash but not where in the pak it starts, so the manifest has
    to be read again from the bundle to get the offsets.
    """

    bundle: bytes
    pak: Pak


@dataclass
class CaptureResult:
    """What one capture wrote."""

    entry: VersionEntry
    written: list[Artefact] = field(default_factory=list)
    missing: list[Artefact] = field(default_factory=list)
    #: Blobs this capture added to the store.
    blobs_added: int = 0
    #: Blobs it found already there.
    blobs_present: int = 0
    #: Why no images were stored, when none were.
    blobs_skipped: str | None = None

    def render(self) -> str:
        lines = [f"captured {self.entry.label}  {self.entry.short_hash}"]
        lines.append(f"  -> {' '.join(a.value for a in self.written) or 'nothing'}")
        if self.missing:
            lines.append(
                f"  not captured: {', '.join(a.value for a in self.missing)}"
            )
        if self.blobs_skipped:
            lines.append(f"  images: {self.blobs_skipped}")
        else:
            lines.append(
                f"  images: {self.blobs_added} new, "
                f"{self.blobs_present} already stored"
            )
        return "\n".join(lines)


def identify(version: str, sections_root: Path, label: str) -> tuple[str, str | None]:
    """The bundle hash and Steam build id recorded for an extracted version.

    Read before anything is written, so a version that cannot be identified
    fails without leaving a half-made capture behind.

    Raises:
        CaptureError: If the version was never extracted, or was extracted
            without recording a hash. The hash is the archive's identity and
            there is nothing to derive one from -- keying on the label instead
            would look right and match the wrong build the first time a version
            was rebuilt.
    """
    path = sections_root / version / "_manifest.json"
    if not path.is_file():
        raise CaptureError(
            f"Nothing to capture for {version}: no manifest at {path}.\n"
            f"Extract it first:\n    python -m cli extract --version {version}"
        )
    manifest: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    sha256 = manifest.get("sha256")
    if not sha256:
        source = manifest.get("source", "<the bundle>")
        raise CaptureError(
            f"{label} was extracted without recording a bundle hash, and the "
            f"hash is what identifies a capture. Extract it again so the hash "
            f"is written:\n    python -m cli extract {source} --version {version}"
        )
    return str(sha256), manifest.get("build_id")


def capture(
    archive: Archive,
    label: str,
    version: str,
    sections_root: Path,
    exported_root: Path,
    images: ImageSource | None = None,
    force: bool = False,
) -> CaptureResult:
    """Archive one already-extracted version.

    Args:
        archive: Where to write it.
        label: The name this capture goes under, and its directory.
        version: The directory name under ``sections_root``/``exported_root``.
        sections_root: The live ``sections/`` tree.
        exported_root: The live ``exported/`` tree.
        images: The bundle and pak, when the image blobs are to be stored.
        force: Replace a capture already holding this label.

    Raises:
        CaptureError: If there is nothing to capture, or the manifest records no
            bundle hash.
        LabelConflict: If a different bundle already holds this label.
    """
    sha256, build_id = identify(version, sections_root, label)
    roots = {"sections": sections_root / version, "exported": exported_root / version}
    destination = archive.directory(label)
    destination.mkdir(parents=True, exist_ok=True)

    written: list[Artefact] = []
    missing: list[Artefact] = []
    for artefact, (root, relative) in SOURCES.items():
        source = roots[root] / relative
        if source.is_file():
            (destination / artefact.filename).write_text(
                source.read_text(encoding="utf-8"), encoding="utf-8"
            )
            written.append(artefact)
        else:
            missing.append(artefact)

    data = _write_data(version, exported_root, destination)
    (written if data is not None else missing).append(Artefact.DATA)

    manifest = json.loads(
        (destination / Artefact.MANIFEST.filename).read_text(encoding="utf-8")
    )

    assets = _archived_assets(destination, written)
    result = CaptureResult(
        entry=VersionEntry(
            label=label,
            sha256=sha256,
            captured=datetime.now().isoformat(" ", "seconds"),
            steam_build=build_id,
            sections=manifest.get("extracted"),
            repositories=None if data is None else len(data),
            assets=None if assets is None else len(assets),
            rules=_rule_count(destination, written),
            # Distinct blobs, not images: 837 of 1.19's 17,069 images are
            # byte-identical to another one, and the store holds one copy.
            blobs=None if assets is None else len(set(_image_hashes(assets).values())),
        ),
        written=written,
        missing=missing,
    )
    _store_images(archive, assets, images, result)
    archive.record(result.entry, force=force)
    return result


def _write_data(
    version: str, exported_root: Path, destination: Path
) -> dict[str, Any] | None:
    """Merge the keyed export into one file, or report that there is none.

    Written with the export's own encoder rather than minified: the archive is
    committed so that a patch can be read as a diff, and 4.8 MB on one line is
    not a diff. Measured, the readable form costs 11 KB more per version in git
    history -- see decision 33.
    """
    try:
        merged = load_keyed(version, exported_root)
    except FileNotFoundError:
        return None
    (destination / Artefact.DATA.filename).write_text(
        compact(merged) + "\n", encoding="utf-8"
    )
    return merged


def _archived_assets(
    destination: Path, written: list[Artefact]
) -> list[dict[str, Any]] | None:
    if Artefact.ASSETS not in written:
        return None
    assets: list[dict[str, Any]] = json.loads(
        (destination / Artefact.ASSETS.filename).read_text(encoding="utf-8")
    )
    return assets


def _rule_count(destination: Path, written: list[Artefact]) -> int | None:
    if Artefact.RULES not in written:
        return None
    rules = json.loads(
        (destination / Artefact.RULES.filename).read_text(encoding="utf-8")
    )
    return len(rules)


def _image_hashes(assets: list[dict[str, Any]]) -> dict[str, str]:
    """``asset id -> content hash``, for the images that have one."""
    return {
        asset["id"]: asset["hash"]
        for asset in assets
        if asset.get("kind") == STORED_KIND and asset.get("hash")
    }


def _store_images(
    archive: Archive,
    assets: list[dict[str, Any]] | None,
    images: ImageSource | None,
    result: CaptureResult,
) -> None:
    """Add this version's images to the blob store, checking they are its own.

    The bytes are read out of a pak that the caller supplied, and a pak from the
    wrong build would hash plausible-looking rubbish at every offset. Two guards:
    the blob must be exactly as long as the manifest's last asset reaches, and
    every hash computed from it must equal the one this version's own
    ``assets.json`` recorded. The second is the one that matters -- it compares
    against the version being captured rather than against the pak's own idea of
    itself.
    """
    if assets is None:
        result.blobs_skipped = "no asset list captured, so no images to store"
        return

    # Asked before whether a bundle was supplied, because "this version has no
    # hashes" is a fact about the version and stays true however it is invoked,
    # whereas "no bundle given" only describes this run. Reporting the second
    # invites someone to go and find the bundle for a version that could not use
    # it -- 2.32 has an asset list written without hashes, and no pak will fix it.
    wanted = _image_hashes(assets)
    if not wanted:
        result.blobs_skipped = (
            "the asset list was written without content hashes, so its images "
            "cannot be identified"
        )
        return
    if images is None:
        result.blobs_skipped = (
            "no bundle and pak given, so the image bytes were not available"
        )
        return

    packed = read_manifest(images.bundle)
    if not images.pak.matches(packed):
        raise CaptureError(
            "The packed asset blob does not match the bundle it was given with, "
            "so every image would be read at the wrong offset. Nothing stored."
        )

    store = archive.blobs
    for asset in packed:
        if asset.kind != STORED_KIND or asset.position is None:
            continue
        expected = wanted.get(asset.id)
        if expected is None:
            continue
        try:
            data = images.pak.read(asset)
        except ExtractionError as error:
            raise CaptureError(f"{asset.id} could not be read: {error}") from error
        digest = digest_of(data, DIGEST_LENGTH)
        if digest != expected:
            raise CaptureError(
                f"{asset.id} hashes to {digest} in the pak given, but "
                f"{result.entry.label} recorded {expected}. That pak belongs to a "
                f"different build; nothing further was stored."
            )
        suffix = Path(asset.id).suffix
        if store.add(digest, suffix, data):
            result.blobs_added += 1
        else:
            result.blobs_present += 1
