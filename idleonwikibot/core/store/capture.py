"""Put one extracted version into the archive, inputs and all.

A capture holds two different kinds of thing, and the difference between them is
the point.

The **inputs** -- the game's own ``N.js`` and ``default.pak`` -- are what cannot
be replaced. Steam overwrites the bundle in place, and a pak exists only for the
build currently installed, so an input not archived on the day is gone for good.
They are stored under the bundle's short hash, never under a label, so renaming a
capture touches no archived byte.

The **derived artefacts** are what this code made of that bundle at the time.
They are archived too. An inputs-only capture has no at-the-time record at all,
so every comparison touching it is silently re-derived by whatever code happens
to be current, and cannot answer "what changed between these builds as this
project saw them". Measured, keeping them costs 25.7% on top of a capture already
accepted at 45.6 MB.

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

from idleonwikibot import paths
from idleonwikibot.core.diff.data import load_keyed
from idleonwikibot.core.export.json_export import compact
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.runner import ASSETS_SECTION
from idleonwikibot.core.logic.rules import RULES_FILE
from idleonwikibot.core.store import history
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.blobs import digest_of
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.event_shop import edition_of_sections, write_edition
from idleonwikibot.core.store.labels import stated_form
from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.core.store.stated_version import SECTION, agrees_with, stated_version

#: Where each artefact comes from in the live tree. ``sections`` and ``exported``
#: name which root it is relative to.
#: Every artefact a capture stores, and where it is read from. The resource table
#: is deliberately absent: it only exists to name assets during extraction, and
#: those names reach the archive inside ``AssetRepo`` in ``data.json``.
SOURCES: dict[Artefact, tuple[str, str]] = {
    Artefact.MANIFEST: ("sections", "_manifest.json"),
    Artefact.ASSETS: ("sections", f"{ASSETS_SECTION}.json"),
    Artefact.RULES: ("exported", f"logic/{RULES_FILE}"),
}

#: The one kind of asset whose distinct pictures are counted. Sounds and music are
#: 51 MB between them on 1.19 and no changelog has ever shown one.
STORED_KIND = "IMAGE"

#: How much of the bundle hash names a stored input.
SHORT = 12


class CaptureError(Exception):
    """A version cannot be captured as it stands."""


@dataclass(frozen=True)
class GameInputs:
    """The two files the game ships, as read from the install.

    Both are wanted and only the bundle is required. A bundle handed over on its
    own -- a prettified copy of the bundle, say -- has no pak beside
    it, and that costs the art and nothing else.
    """

    bundle: bytes
    pak: Pak | None = None


@dataclass
class CaptureResult:
    """What one capture wrote."""

    entry: VersionEntry
    written: list[Artefact] = field(default_factory=list)
    missing: list[Artefact] = field(default_factory=list)
    #: The inputs this capture archived, by filename.
    inputs_stored: list[str] = field(default_factory=list)
    #: Inputs that were already there, so nothing was rewritten.
    inputs_present: list[str] = field(default_factory=list)
    #: Why no inputs were archived, when none were.
    inputs_skipped: str | None = None
    #: The version the build states about itself, or None when its data names
    #: none. Reported rather than only checked: a build that cannot say what it
    #: is has been identified one way fewer than the others.
    stated: str | None = None
    #: True if this capture put a new row in the version table.
    labelled: bool = False
    #: Which table that was. Named rather than assumed, because a scratch archive
    #: keeps its own beside it rather than sharing the project's.
    table: Path | None = None

    def render(self) -> str:
        lines = [f"captured {self.entry.label}  {self.entry.short_hash}"]
        lines.append(f"  -> {' '.join(a.value for a in self.written) or 'nothing'}")
        if self.missing:
            lines.append(f"  not captured: {', '.join(a.value for a in self.missing)}")
        lines.append(f"  format version: {self.entry.format_version}")
        lines.append(
            f"  states         : {self.stated}"
            if self.stated
            else f"  states         : nothing -- no {SECTION} row names a version"
        )
        if self.inputs_skipped:
            lines.append(f"  inputs: {self.inputs_skipped}")
        else:
            stored = ", ".join(self.inputs_stored) or "none"
            lines.append(f"  inputs: archived {stored}")
            if self.inputs_present:
                lines.append(
                    f"          already held {', '.join(self.inputs_present)}"
                )
        if self.labelled:
            lines.append(f"  labelled {self.entry.label} in {self.table}")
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
    path = paths.reading(sections_root / version / "_manifest.json")
    if not path.is_file():
        raise CaptureError(
            f"Nothing to capture for {version}: no manifest at {path}.\n"
            f"Extract it first:\n    python -m idleonwikibot extract --version {version}"
        )
    manifest: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    sha256 = manifest.get("sha256")
    if not sha256:
        source = manifest.get("source", "<the bundle>")
        raise CaptureError(
            f"{label} was extracted without recording a bundle hash, and the "
            f"hash is what identifies a capture. Extract it again so the hash "
            f"is written:\n    python -m idleonwikibot extract "
            f"--bundle {source} --version {version}"
        )
    return str(sha256), manifest.get("build_id")


def check_stated_version(
    version: str, sections_root: Path, label: str | None
) -> str | None:
    """Refuse a capture whose label contradicts the version the game states.

    A capture is named by a person and identified by a hash, and until now
    nothing compared the two against what the build says about *itself*. The
    game does say: `RANDOlist` carries the release banner and the banner names
    the version (see :mod:`store.stated_version`). For a build recovered from
    Steam, where the alternative evidence is a filename and a store page, that
    is the only route that can contradict the name somebody typed.

    A disagreement stops the capture. The archive is the one place with no second
    copy, so a bundle filed under the wrong label is a mistake that outlives every
    comparison made against it: a plausible wrong answer with a 43 MB payload.

    A version nobody can read does **not** stop it. That is not a
    disagreement, it is an absence, and the two are different findings: the
    caller reports it and carries on.

    Returns:
        The stated version, or None when no row states one.

    Raises:
        CaptureError: If the build states a version the label contradicts.
    """
    path = paths.reading(sections_root / version / f"{SECTION}.json")
    if not path.is_file():
        return None
    stated = stated_version(json.loads(path.read_text(encoding="utf-8")))
    # An unlabelled capture has nothing to contradict. The stated version is
    # still read and reported, because for a build stored by hash it is the
    # evidence that decides what to relabel it to.
    # `O1.91` and `0.1.91` name a build stating `1.91`: the prefix is the series.
    if label is None or stated is None:
        return stated
    if agrees_with(stated_form(label), stated):
        return stated
    raise CaptureError(
        f"{label} does not match the version this build states about itself.\n"
        f"  the label says       : {label}\n"
        f"  {SECTION} says       : {stated}\n"
        f"A hotfix suffix is fine -- 1.20a agrees with 1.20 -- so this is a "
        f"different build than the label claims, or the label is a typo. The "
        f"archive is committed and cannot be un-mistaken; fix the label and "
        f"capture again."
    )


def capture(
    archive: Archive,
    label: str | None,
    version: str,
    sections_root: Path,
    exported_root: Path,
    inputs: GameInputs | None = None,
    manifest_id: str | None = None,
) -> CaptureResult:
    """Archive one already-extracted version.

    Args:
        archive: Where to write it.
        label: The name this capture goes under in the version table, or None
            for a build nobody can name with certainty. None writes **no row**:
            the capture lives under its short hash and `entries()` shows that
            hash, because the version table means "a person has said what this
            build is called" and a hash is not a person saying anything. A
            recovered build starts here and `archive relabel` promotes it once
            the name is known.
        version: The directory name under ``sections_root``/``exported_root``.
        sections_root: The live ``sections/`` tree.
        exported_root: The live ``exported/`` tree.
        manifest_id: The Steam depot manifest this build came from, recorded so
            the build can be fetched again. Worth supplying for every Steam
            build and not only recovered ones: the hash says which build a
            capture is, and only this says where to get those bytes back.
        inputs: The game's own files, archived whenever they are supplied. There
            is deliberately no flag to remember: an input not kept on the day is
            gone, and the cost of keeping one that was not needed is disk.

    Raises:
        CaptureError: If there is nothing to capture, if the manifest records no
            bundle hash, or if the inputs given belong to a different build.
        LabelConflict: If a different bundle already holds this label.

    Long because filing a capture is a sequence and the sequence is what a
    reader is here for: identify, check the stated version, copy, register,
    label. Extracting the middle would hide the order in which an archive that
    cannot be regenerated is written to.
    """
    sha256, build_id = identify(version, sections_root, label or version)
    stated = check_stated_version(version, sections_root, label)
    roots = {"sections": paths.reading(sections_root / version), "exported": paths.reading(exported_root / version)}

    # A re-capture keeps whatever directory it already had. A few early captures
    # sit under their label rather than their hash; moving them would be renaming
    # inside the one place with no second copy, for cosmetics.
    existing = archive.find(sha256)
    directory_name = existing.directory if existing is not None else sha256[:SHORT]
    destination = archive.root / directory_name
    destination.mkdir(parents=True, exist_ok=True)

    written, missing, data = collect(version, roots, exported_root, destination)
    write_edition(destination, edition_of_sections(roots["sections"]))
    result = CaptureResult(
        entry=_entry(
            destination,
            written,
            data,
            sha256=sha256,
            directory_name=directory_name,
            # An unlabelled capture carries its own directory name -- the short
            # hash -- which is what `VersionEntry.from_json` falls back to when
            # the version table has no row for it. The two agree rather than one
            # inventing a name the other would not.
            label=label or directory_name,
            build_id=build_id,
            manifest_id=manifest_id,
            stated=stated,
            existing=existing,
        ),
        written=written,
        missing=missing,
        stated=stated,
    )
    _store_inputs(archive, sha256, inputs, result)
    history.add(
        history.folder(exported_root), result.entry, history.values_of_sections(roots["sections"])
    )
    # No label, no row in the version table -- but the register always gets a
    # line, because what the archive holds is not the same question as what
    # somebody has decided to call it.
    if label is None:
        archive.register(result.entry)
        result.labelled = False
    else:
        result.labelled = archive.record(result.entry)
    result.table = archive.versions.path
    return result


def _entry(
    destination: Path,
    written: list[Artefact],
    data: dict[str, Any] | None,
    *,
    sha256: str,
    directory_name: str,
    label: str,
    build_id: str | None,
    manifest_id: str | None,
    stated: str | None,
    existing: VersionEntry | None,
) -> VersionEntry:
    """The register line for one capture: what it holds, counted from what landed.

    Every count is read back off the archived copy rather than carried over from
    the run that produced it. A capture that recorded what it *meant* to write
    would be the one artefact in the tree whose own account of itself could not
    be checked against it.

    **Ten parameters, and they stay ten.** Seven of them are keyword-only and
    are named at the one call site, which is what a group would have bought;
    and they are not a group -- they are what identifies a build, which is
    exactly the set `VersionEntry` records and would be a second name for the
    same thing.
    """
    manifest = json.loads(
        (destination / Artefact.MANIFEST.filename).read_text(encoding="utf-8")
    )
    assets = _archived_assets(destination, written)
    return VersionEntry(
        sha256=sha256,
        captured=datetime.now().isoformat(" ", "seconds"),
        directory=directory_name,
        label=label,
        # A re-capture given neither keeps what the register already records:
        # they say where the bytes came from, and a re-derivation does not know.
        steam_build=build_id or (existing.steam_build if existing else None),
        manifest=manifest_id or (existing.manifest if existing else None),
        stated=stated,
        format_version=format_version(),
        renderer_version=renderer_version(),
        sections=manifest.get("extracted"),
        repositories=None if data is None else len(data),
        assets=None if assets is None else len(assets),
        rules=_rule_count(destination, written),
        # Distinct pictures, not images: 837 of 1.19's 17,069 images are
        # byte-identical to another one.
        blobs=None if assets is None else len(set(_image_hashes(assets).values())),
        provenance=dict(existing.provenance) if existing is not None else {},
    )


def _store_inputs(
    archive: Archive,
    sha256: str,
    inputs: GameInputs | None,
    result: CaptureResult,
) -> None:
    """Archive the bundle and the pak, having checked they are this build's.

    Two checks, and neither is ceremony. The bundle must hash to the value the
    manifest recorded, or the archive would hold one build's code under another's
    identity and every later re-derivation would answer the wrong question. The
    pak must be exactly as long as the manifest's last asset reaches, which is
    what identifies it -- a pak from the wrong build reads every image at the
    wrong offset and produces bytes that look perfectly plausible.

    An input already archived is left alone rather than rewritten. It is the one
    thing here that cannot be made again, so a re-capture has no business
    touching it.
    """
    if inputs is None:
        result.inputs_skipped = (
            "no bundle given, so nothing of the game's own was archived. Steam "
            "overwrites N.js in place, so this build may not be archivable later."
        )
        return

    actual = digest_of(inputs.bundle, len(sha256))
    if actual != sha256:
        raise CaptureError(
            f"The bundle given hashes to {actual[:SHORT]}, but "
            f"{result.entry.label} was extracted from {sha256[:SHORT]}. Archiving "
            f"it would file one "
            f"build's code under another's identity; nothing was stored."
        )

    if archive.store_bundle(sha256, inputs.bundle):
        result.inputs_stored.append(archive.bundle_path(sha256).name)
    else:
        result.inputs_present.append(archive.bundle_path(sha256).name)

    if inputs.pak is None:
        result.inputs_skipped = "no pak given, so the art cannot be recovered later"
        return
    if not inputs.pak.matches(read_manifest(inputs.bundle)):
        raise CaptureError(
            "The packed asset blob does not match the bundle it was given with, "
            "so it belongs to a different build. The bundle was archived; the "
            "pak was not."
        )
    if archive.store_pak(sha256, inputs.pak.data):
        result.inputs_stored.append(archive.pak_path(sha256).name)
    else:
        result.inputs_present.append(archive.pak_path(sha256).name)


def collect(
    version: str,
    roots: dict[str, Path],
    exported_root: Path,
    destination: Path,
) -> tuple[list[Artefact], list[Artefact], dict[str, Any] | None]:
    """Gather the four artefacts out of a built tree into one directory.

    Shared with :mod:`store.rederive`, which produces exactly the same four files
    from an archived bundle and has to lay them out identically -- a re-derived
    capture is read by the same code that reads an archived one, so any
    difference in shape would show up as a comparison that mysteriously works one
    way round and not the other.

    Returns:
        The artefacts written, the ones the tree did not have, and the merged
        keyed export if there was one.
    """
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
    return written, missing, data


def _write_data(
    version: str, exported_root: Path, destination: Path
) -> dict[str, Any] | None:
    """Merge the keyed export into one file, or report that there is none.

    Written with the export's own encoder rather than minified: a capture is read
    as a diff, and 4.8 MB on one line is not a diff. Measured, the readable form
    costs 11 KB more per version than minified.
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
