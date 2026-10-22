"""One command: read the installed build, and say what changed since the last.

Read the installed bundle, compare it against the last capture, and archive it --
with the archive underneath so that "the last" still exists after Steam has
overwritten it.

The hash is checked before any work is done. Running this twice on an unchanged
install is a few hundred milliseconds and a sentence, not a re-extraction: the
bundle is identified by content, so an install that has not been patched is
provably the build already in the archive.

**Nothing is named by hand.** A new build's name is read
out of the build: `RANDOlist` states the base version, and where that base is
already captured this is a hotfix of it and takes the next unused letter. Both
the reading and the lettering are :mod:`core.store.naming`'s, and the lettering
is sound *here specifically* because this command reads the installed build,
which is by definition the newest thing Steam has. `label` survives as an
override for when the inference is wrong.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.coverage import not_yet_read
from idleonwikibot.core.export.run import ExportSummary, export_all
from idleonwikibot.core.extract.pak import Pak, PakError, load_pak
from idleonwikibot.core.extract.runner import ExtractionReport, extract_bundle
from idleonwikibot.core.extract.source import BundleSource, GameNotFound, load_bundle
from idleonwikibot.core.logic.handler_pages import write_handler_export
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import CaptureResult, GameInputs, capture
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.latest import refresh
from idleonwikibot.core.store.naming import Name, derive
from idleonwikibot.core.store.new import write_new
from idleonwikibot.core.store.rederive import (
    CannotRederive,
    needs_rederiving,
    rederive_pair,
)
from idleonwikibot.core.store.rederive_early import EarlyPredecessor
from idleonwikibot.core.store.report import (
    AT_THE_TIME,
    REDERIVED,
    Changelog,
    build_changelog,
    write_markdown,
)
from idleonwikibot.core.store.stated_version import stated_version_of
from idleonwikibot.core.store.update_report import (
    UpdateReport,
    build_report,
    write_report,
)
from idleonwikibot.core.wiki import changelog_page, changelog_store, changes
from idleonwikibot.core.wiki.picture_index import MissingIndex, PictureIndex
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.repos.version import Version

#: Called with one line of progress. The pipeline takes minutes and silence for
#: minutes reads as a hang.
Progress = Callable[[str], None]

#: Called with ``(done, total, name)`` as each repository is exported.
Count = Callable[[int, int, str], None]

#: The stages :func:`run_update` reports through ``progress``, in the order it
#: runs them. Anything else it passes to ``progress`` is a message.
STAGES = (
    "naming the build",
    "extracting",
    "exporting",
    "deciphering logic",
    "rendering the handlers that read the game's tables",
    "archiving",
    "comparing",
    "writing the wiki's changelog data page",
    "listing what this build holds that nothing reads",
    "refreshing latest",
)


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
    #: The wiki's two-column changelog pages, one per repository that changed.
    #: Written by the same run that made the capture, because a page somebody
    #: has to remember to generate is a page that goes missing on the patch
    #: nobody was watching.
    wiki_pages: list[Path] = field(default_factory=list)
    #: The directory those pages were written into, **from the writer**. A
    #: reporter cannot recover it from a page: a changelog page is filed
    #: `<Category>/<Repo>.txt`, so the first page's parent is that page's
    #: category and not the root, and every page in another category then
    #: raises against it. 1.21 wrote 24 pages across 8 categories and the run
    #: crashed listing them, after everything on disk was already correct.
    wiki_root: Path | None = None
    #: Why no changelog was produced, when there is none.
    no_changelog: str | None = None
    #: Files mirrored onto the committed ``exported/latest/``.
    mirrored: int = 0
    #: How this build got its name, when it was not given one. Reported, because
    #: a name nobody typed is a name nobody has checked.
    named: Name | None = None
    #: What broke, what is new and what changed, as the app's report page shows
    #: it, and where it was written.
    report_page: UpdateReport | None = None
    report_path: Path | None = None


def run_update(
    label: str | None,
    archive: Archive,
    sections_root: Path,
    exported_root: Path,
    bundle: Path | None = None,
    game_dir: Path | None = None,
    pak_path: Path | None = None,
    force: bool = False,
    at_the_time: bool = False,
    progress: Progress = _quiet,
    count: Count | None = None,
    workers: int = 1,
    cache: Path | None = None,
) -> UpdateResult:
    """Extract, export, decipher, archive, and compare against the last capture.

    Args:
        label: The name this build goes under, or None to read it out of the
            build itself. The bundle *does* state its version -- 49 of 49
            captures do -- so None is the ordinary case and a string is the
            override for when the inference is wrong.
        archive: Where the capture is written.
        sections_root: The live ``sections/`` tree.
        exported_root: The live ``exported/`` tree.
        bundle: An explicit ``N.js``. Omit to read the Steam install.
        game_dir: The install directory, skipping Steam discovery.
        pak_path: An explicit ``default.pak``.
        force: Rebuild and re-capture a bundle already in the archive.
        at_the_time: Compare the previous capture's artefacts as it recorded
            them, rather than re-deriving it with today's code. The new capture
            is always today's code, so a predecessor at an older format or
            renderer otherwise has this project's own model and rendering
            changes counted
            as the game's -- which is the ordinary case on patch day, because a
            release nearly always moved one of the two.
        progress: Called with each of :data:`STAGES` as it starts, and with
            messages between them.
        count: Called with ``(done, total, name)`` as each repository is
            exported.
        workers: Processes the export uses; 0 picks from cores and memory.
        cache: Where the export keeps each repository's last export, or ``None``.

    Raises:
        GameNotFound: If no bundle could be found.
        CaptureError: If the capture cannot be made.
        CannotName: If no label was given and none could be derived.
    """
    source = load_bundle(bundle, game_dir)
    result = UpdateResult(source=source)

    # Before anything: this costs a hash and answers "is there a new build?".
    # It is the read-only question the command is most often asked, and it is
    # what makes `update` safe to run on a whim.
    existing = archive.find(source.sha256)
    if existing is not None and not force:
        result.already = existing
        return result

    earlier = EarlyPredecessor(archive, at_the_time, workers)
    if earlier.label is not None:
        progress(f"rebuilding {earlier.label} beside this build, to compare against")

    try:
        if label is None:
            progress("naming the build")
            result.named = derive(archive, _stated_rows(source), letter=True)
            label = result.named.label
            progress(result.named.render())

        pak = _load_pak(pak_path, progress)

        progress("extracting")
        result.report = extract_bundle(
            source, label, sections_root, pak=pak, workers=workers
        )

        progress("exporting")
        result.export = export_all(
            Version(label, sections_root),
            exported_root / label,
            progress=count,
            workers=workers,
            cache=cache,
        )

        progress("deciphering logic")
        decipherer = Decipherer(label, source.data, sections_root=sections_root)
        written = write_all(label, exported_root / label / "logic", decipherer)
        result.rules = len(written)
        progress("rendering the handlers that read the game's tables")
        write_handler_export(label, exported_root / label / "logic", decipherer, workers or None)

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

        earlier.finish()
        _compare(
            archive, label, sections_root, exported_root, result, at_the_time, progress
        )

        progress("listing what this build holds that nothing reads")
        lists = not_yet_read.gather(label, archive, sections_root, exported_root, decipherer, workers or None)
        not_yet_read.write(lists, exported_root)
        result.report_page = build_report(
            label,
            sections_root,
            exported_root,
            lists,
            failed_repositories=result.export.failed,
            reused_repositories=result.export.reused,
            changelog=result.changelog,
            no_changelog=result.no_changelog,
        )
        result.report_path = write_report(result.report_page, exported_root)

        # After the comparison and the report, so the committed folder carries this
        # build's own changelog and report beside its data and one `git diff` is
        # the whole patch.
        progress("refreshing latest")
        result.mirrored = refresh(exported_root, label)
        return result
    finally:
        earlier.finish()


def _stated_rows(source: BundleSource) -> object:
    """`RANDOlist` off the bundle, as the naming pass wants it.

    Wrapped so the naming step reads as one call. `stated_version_of` returns
    the version rather than the rows, so this hands `derive` a single-row list
    of the banner it found -- which is exactly what `stated_version` reads back
    out of it, and keeps `naming` testable with a literal.
    """
    found = stated_version_of(source.data)
    return [] if found is None else [[f"_v{found}"]]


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


def compare_builds(
    archive: Archive, label: str, at_the_time: bool, progress: Progress
) -> tuple[Changelog | None, str | None]:
    """``label`` against the build before it: the changelog, or why there is none.

    Re-derives the predecessor where it needs to be; see :func:`_compare`.
    """
    entries = archive.in_build_order()
    position = next(i for i, entry in enumerate(entries) if entry.label == label)
    if position == 0:
        return None, (
            f"{label} is the earliest build in the archive, so there is nothing "
            f"to compare it against."
        )

    progress("comparing")
    previous = archive.by_label(entries[position - 1].label)
    current = archive.by_label(label)
    mode = AT_THE_TIME
    why = None if at_the_time else needs_rederiving((previous, current))
    if why is not None:
        progress(why)
        try:
            previous, current = rederive_pair(
                archive, (previous, current), progress=progress
            )
            mode = REDERIVED
        except CannotRederive as error:
            # Not fatal, for the reason `changelog` gives: three of the four
            # comparisons cannot be distorted by a rendering, and refusing the
            # patch its whole report to protect the fourth costs more than it
            # saves. The report says which of the two questions it answered.
            progress(str(error))

    return build_changelog(previous, current, mode=mode), None


def _compare(
    archive: Archive,
    label: str,
    sections_root: Path,
    exported_root: Path,
    result: UpdateResult,
    at_the_time: bool,
    progress: Progress,
) -> None:
    """Compare the new capture against the build before it, re-deriving if it must.

    Build order, which is neither capture order nor label order -- see
    :meth:`store.archive.Archive.in_build_order`. Capture order stood in for it
    until 48 builds were recovered from Steam in one afternoon and re-captured
    newest first; it then named ``1.00`` as the last build, so the next patch
    would have been reported against the oldest capture in the archive.

    **The predecessor is re-derived where it needs to be, not warned about.**
    This is the one comparison nobody asks for a second time: it is written on
    patch day, published as that build's changelog and its wiki pages, and read
    as what the patch brought. A release that moved the format or the renderer
    otherwise puts this project's own changes into it under the game's name.
    """
    result.changelog, result.no_changelog = compare_builds(archive, label, at_the_time, progress)
    if result.changelog is None:
        return
    result.page = write_markdown(result.changelog, exported_root)
    write_new(result.changelog, exported_root)

    progress("writing the wiki's changelog data page")
    result.wiki_root, result.wiki_pages = _wiki_pages(
        result.changelog, label, sections_root, exported_root
    )


def _wiki_pages(
    report: Changelog, label: str, sections_root: Path, exported_root: Path
) -> tuple[Path, list[Path]]:
    """The build's changelog data page, written beside the rest of the build.

    Written here rather than left to `wiki-changes`, so a patch's page exists as
    soon as the patch is captured. Full values, never cut, and names from this
    build's own repositories, which `run_update` has just extracted. Publishing
    it is still the last step of an update, after every fix is merged.

    Returns:
        The tree written into, and the data page written (none where the
        comparison holds no data comparison).
    """
    names = Source.for_version(Version(label, sections_root))
    root = folder_of(exported_root / label, Tree.CHANGES)
    changes.empty(root)
    changes.write_pair(root, report.old.label, report.new.label, report.mode)
    # A build captured moments ago has no picture index yet (`wiki-pictures` reads the
    # images export and the wiki): its first page draws no pictures, and
    # `wiki-changes --rebuild` draws them once the index is written.
    try:
        pictures: PictureIndex | None = PictureIndex.load(label, exported_root)
    except MissingIndex:
        pictures = None
    try:
        stored = changelog_store.kept(report, names, changelog_store.root_of(exported_root))
        built = changelog_store.draw(stored, pictures)
    except ValueError:
        return root, []
    return root, [changelog_page.write(root, built)]
