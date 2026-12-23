"""Turn a game bundle into one JSON file per data section.

This is the whole of stage one: read ``N.js``, evaluate everything in it that is
data, and write the results to ``sections/<version>/``. Nothing downstream ever
sees JavaScript again -- repositories read plain JSON, which makes them testable
against a fixture instead of against a 36 MB bundle.

Seven passes run in turn -- the game's own data functions
(:mod:`extract.sections`), the packaged-asset manifest
(:mod:`extract.assets_pass`), Stencyl's scene table
(:mod:`extract.scene_pass`), Stencyl's resource table, the map files and the
behaviour catalogue (:mod:`extract.mbs_pass`), the cloud save's key table
(:mod:`extract.save_key_pass`), the items the code hands out
(:mod:`extract.grant_pass`), and the game server's values read against this
bundle (:mod:`extract.server_pass`) -- and this module only runs them and assembles
what they report into ``_manifest.json``, an inventory of *every* candidate
found, including the ones that could not be evaluated and why. That inventory is
what powers the patch-day report: comparing two manifests shows which sections
appeared, vanished, or started failing.
"""

from __future__ import annotations

import json
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

from pydantic import BaseModel

from idleonwikibot.core.extract.assets_pass import (
    ASSETS_SECTION,
    DIGEST_LENGTH,
    asset_pass,
)
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.facts_pass import facts_pass
from idleonwikibot.core.extract.font_pass import FONTS_SECTION, font_pass
from idleonwikibot.core.extract.grant_pass import GRANTS_SECTION, grant_pass
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.mbs_pass import (
    BEHAVIOURS_SECTION,
    MAPS_SECTION,
    RESOURCES_SECTION,
    mbs_pass,
)
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.report import ExtractionReport, SectionResult
from idleonwikibot.core.extract.save_key_pass import SAVE_KEYS_SECTION, save_key_pass
from idleonwikibot.core.extract.scene_pass import SCENES_SECTION, scene_pass
from idleonwikibot.core.extract.sections import Extractor, safe_filename, section_pass
from idleonwikibot.core.extract.server_pass import server_pass
from idleonwikibot.core.extract.source import BundleSource
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.fingerprint import digest_bytes
from idleonwikibot.core.store.kept_outputs import kept
from idleonwikibot.core.store.release import format_version
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT

#: Re-exported so callers reach the six passes' section names and the digest
#: length through the one module they already import -- `store/capture.py` names
#: sections this way, and a stable place for the constant means it does not need
#: to know which module actually writes the file.
__all__ = [
    "ASSETS_SECTION",
    "FONTS_SECTION",
    "BEHAVIOURS_SECTION",
    "DIGEST_LENGTH",
    "Extractor",
    "GRANTS_SECTION",
    "ExtractionReport",
    "MAPS_SECTION",
    "RESOURCES_SECTION",
    "SAVE_KEYS_SECTION",
    "SCENES_SECTION",
    "SectionResult",
    "extract_bundle",
    "load_section",
]


#: The inventory every extraction writes beside its output, naming every
#: candidate section and what became of it -- and, since a reader has to be
#: able to tell one extraction from another, what extracted it.
MANIFEST = "_manifest.json"


def extract_bundle(
    bundle: Path | BundleSource,
    version: str,
    output_root: Path,
    indent: int = 1,
    pak: Pak | None = None,
    server_root: Path = SERVER_ARCHIVE_ROOT,
    workers: int = 1,
) -> ExtractionReport:
    """Extract every data section from ``bundle`` into ``output_root/<version>``.

    Args:
        bundle: The game's ``N.js`` as a path, or a :class:`BundleSource` read
            from the Steam install. Formatting is irrelevant -- the shipped bundle
            is fully minified and parses just as well as a prettified copy.
        version: The name of the output directory. A label where the caller
            has one, a short hash where it does not -- ``capture``, ``sweep``
            and re-derivation all extract under the hash. It is recorded in the
            manifest as ``extracted_as`` and is not the build's version.
        output_root: Directory that holds one subdirectory per version.
        indent: JSON indentation for the written sections.
        pak: The packed asset blob beside the bundle. Without it the numbered
            sprites, backgrounds and sounds keep their internal names, because
            the table that names them lives inside it.
        server_root: The server archive, whose newest snapshot taken against
            this bundle is written as sections of its own.
        workers: ``1`` runs every pass here, in order. Anything else runs the
            resource, map and behaviour pass in a second process beside the
            others: it reads only the bundle and the pak, writes sections of
            its own, and takes about a third of the run. The files written are
            the same.

    Returns:
        A report naming every section found and what happened to it.
    """
    if isinstance(bundle, Path):
        bundle = BundleSource(
            data=bundle.read_bytes(), origin=str(bundle), sha256=""
        )
    destination = output_root / version
    destination.mkdir(parents=True, exist_ok=True)
    read = _code_passes(bundle.data, destination, indent, pak, workers)
    results = [
        *read.before,
        *facts_pass(None, bundle.data, destination, indent, workers=workers or None),
        *read.after,
        *server_pass(bundle.sha256, destination, indent, server_root),
    ]

    report = ExtractionReport(
        extracted_as=version,
        sha256=bundle.sha256 or None,
        build_id=bundle.build_id,
        format_version=format_version(),
        total_definitions=read.definitions,
        candidates=read.candidates,
        extracted=sum(1 for r in results if r.status == "extracted"),
        empty=sum(1 for r in results if r.status == "empty"),
        failed=sum(1 for r in results if r.status == "failed"),
        sections=results,
    )
    (destination / MANIFEST).write_text(
        json.dumps(report.to_json(), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return report


class _Read(BaseModel):
    """What the passes over the bundle and its pak reported: the sections in the manifest's order,
    before the facts and after them, and how many definitions the bundle holds."""

    before: list[SectionResult]
    after: list[SectionResult]
    definitions: int
    candidates: int


def _code_passes(data: bytes, destination: Path, indent: int, pak: Pak | None, workers: int) -> _Read:
    """Every pass but the facts and the server's, which are kept or read on their own: written once per
    bundle, pak and code (:mod:`core.store.kept_outputs`)."""

    def work() -> tuple[list[Path], _Read]:
        # Written apart, so every file kept is one these passes wrote.
        with TemporaryDirectory(dir=destination.parent, prefix=f"{destination.name}.") as apart:
            read = _run_passes(data, Path(apart), indent, pak, workers)
            files = [one for one in sorted(Path(apart).rglob("*")) if one.is_file()]
            placed = [destination / one.relative_to(apart) for one in files]
            for file, target in zip(files, placed, strict=True):
                target.parent.mkdir(parents=True, exist_ok=True)
                os.replace(file, target)
        return placed, read

    inputs = (digest_bytes(data), "no pak" if pak is None else digest_bytes(pak.data), str(indent))
    return kept("extract", inputs, (__name__,), destination, _Read, work)


def _run_passes(data: bytes, destination: Path, indent: int, pak: Pak | None, workers: int) -> _Read:
    extractor = Extractor(parse(data))
    with ProcessPoolExecutor(max_workers=1) as pool:
        beside = pool.submit(_mbs_alone, data, destination, indent, pak) if workers != 1 else None
        before = section_pass(extractor, destination, indent)
        before += asset_pass(data, destination, indent, pak)
        before += font_pass(data, destination, indent, pak)
        before += scene_pass(data, destination, indent, pak)
        keys = save_key_pass(extractor.tree, destination, indent)
        after = grant_pass(extractor.tree, destination, indent)
        # In the passes' order, so the manifest lists the same either way.
        before += beside.result() if beside is not None else mbs_pass(data, extractor.tree, destination, indent, pak)
    return _Read(before=[*before, *keys], after=after, definitions=len(extractor.definitions),
                 candidates=len(extractor.candidates()))


def _mbs_alone(
    data: bytes, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """The resource, map and behaviour pass, in a process that parses the bundle for itself."""
    return mbs_pass(data, parse(data), destination, indent, pak)


def load_section(name: str, version: str, output_root: Path) -> Any:
    """Read one extracted section back.

    Raises:
        SectionNotFound: If the section is not present for that version.
    """
    path = output_root / version / f"{safe_filename(name)}.json"
    if not generated_files.exists(path):
        raise SectionNotFound(name, version)
    return json.loads(generated_files.read_bytes(path))
