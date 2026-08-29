"""One command: read the installed build, and say what changed since the last.

This is the flow the maintainer asked for -- "get the N from the latest, compare to the last"
-- with the archive underneath it so that "the last" still exists after Steam has
overwritten it.

The hash is checked before any work is done. Running this twice on an unchanged
install is a few hundred milliseconds and a sentence, not a re-extraction: the
bundle is identified by content, so an install that has not been patched is
provably the build already in the archive.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.export.run import ExportSummary, export_all
from idleonwikibot.core.extract.pak import Pak, PakError, load_pak
from idleonwikibot.core.extract.runner import ExtractionReport, extract_bundle
from idleonwikibot.core.extract.source import BundleSource, GameNotFound, load_bundle
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import CaptureResult, GameInputs, capture
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.latest import refresh
from idleonwikibot.core.store.report import Changelog, build_changelog, write_markdown
from idleonwikibot.repos.version import Version

#: Called with one line of progress. The pipeline takes minutes and silence for
#: minutes reads as a hang.
Progress = Callable[[str], None]


def _quiet(_: str) -> None:
    return None


@dataclass
class UpdateResult:
    """What `update` did."""

    source: BundleSource
    #: Set when this exact bundle was already captured and nothing was rebuilt.
    already: VersionEntry | None = None
    report: ExtractionReport | None = None
    export: ExportSummary | None = None
    rules: int = 0
    captured: CaptureResult | None = None
    changelog: Changelog | None = None
    page: Path | None = None
    #: Why no changelog was produced, when there is none.
    no_changelog: str | None = None
    #: Files mirrored onto the committed ``exported/latest/``.
    mirrored: int = 0


def run_update(
    label: str,
    archive: Archive,
    sections_root: Path,
    exported_root: Path,
    bundle: Path | None = None,
    game_dir: Path | None = None,
    pak_path: Path | None = None,
    force: bool = False,
    progress: Progress = _quiet,
) -> UpdateResult:
    """Extract, export, decipher, archive, and compare against the last capture.

    Args:
        label: The name this build goes under. Hand-supplied -- the game reads its
            version from the server, so nothing in the bundle can supply it.
        archive: Where the capture is written.
        sections_root: The live ``sections/`` tree.
        exported_root: The live ``exported/`` tree.
        bundle: An explicit ``N.js``. Omit to read the Steam install.
        game_dir: The install directory, skipping Steam discovery.
        pak_path: An explicit ``default.pak``.
        force: Rebuild and re-capture a bundle already in the archive.
        progress: Called with each step as it starts.

    Raises:
        GameNotFound: If no bundle could be found.
        CaptureError: If the capture cannot be made.
    """
    source = load_bundle(bundle, game_dir)
    result = UpdateResult(source=source)

    existing = archive.find(source.sha256)
    if existing is not None and not force:
        result.already = existing
        return result

    pak = _load_pak(pak_path, progress)

    progress("extracting")
    result.report = extract_bundle(source, label, sections_root, pak=pak)

    progress("exporting")
    result.export = export_all(
        Version(label, sections_root), exported_root / label
    )

    progress("deciphering logic")
    decipherer = Decipherer(label, source.data)
    written = write_all(label, exported_root / label / "logic", decipherer)
    result.rules = len(written)

    progress("archiving")
    # The inputs go in on every run, with no flag to remember. An N.js not kept
    # on the day is gone -- Steam overwrites it in place -- and the cost of
    # keeping one that turns out not to be needed is disk.
    result.captured = capture(
        archive,
        label=label,
        version=label,
        sections_root=sections_root,
        exported_root=exported_root,
        inputs=GameInputs(bundle=source.data, pak=pak),
    )

    _compare(archive, label, exported_root, result, progress)

    # After the comparison, so the committed folder carries this build's own
    # changelog beside its data and one `git diff` is the whole patch.
    progress("refreshing latest")
    result.mirrored = refresh(exported_root, label)
    return result


def _load_pak(pak_path: Path | None, progress: Progress) -> Pak | None:
    """The packed asset blob, or nothing.

    Its absence costs the numbered asset names and every content hash, which
    means no image blobs and no redrawn-art report -- but it does not cost the
    data, and a bundle handed over on its own has no pak beside it.
    """
    try:
        return load_pak(path=pak_path)
    except (PakError, GameNotFound) as error:
        progress(f"no packed asset blob ({error}); assets will not be hashed")
        return None


def _compare(
    archive: Archive,
    label: str,
    exported_root: Path,
    result: UpdateResult,
    progress: Progress,
) -> None:
    """Compare the new capture against the build before it.

    Build order, which is neither capture order nor label order -- see
    :meth:`store.archive.Archive.in_build_order`. Capture order stood in for it
    until 48 builds were recovered from Steam in one afternoon and re-captured
    newest first; it then named ``1.00`` as the last build, so the next patch
    would have been reported against the oldest capture in the archive.
    """
    entries = archive.in_build_order()
    position = next(i for i, entry in enumerate(entries) if entry.label == label)
    if position == 0:
        result.no_changelog = (
            f"{label} is the earliest build in the archive, so there is nothing "
            f"to compare it against."
        )
        return

    progress("comparing")
    previous = archive.by_label(entries[position - 1].label)
    result.changelog = build_changelog(previous, archive.by_label(label))
    result.page = write_markdown(result.changelog, exported_root)
