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

import json
import shutil
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.coverage import not_yet_read
from idleonwikibot.core.coverage.not_yet_read import NOT_YET_READ_FILE
from idleonwikibot.core.diff import stored_change
from idleonwikibot.core.export.images import IMAGES_DIR
from idleonwikibot.core.export.run import ExportSummary, export_all
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.extract.facts_pass import facts_pass
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.pak import Pak, PakError, load_pak
from idleonwikibot.core.extract.runner import ExtractionReport, extract_bundle
from idleonwikibot.core.extract.source import BundleSource, GameNotFound, load_bundle
from idleonwikibot.core.logic.handler_pages import write_handler_export
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.capture import CaptureResult, GameInputs, capture
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.event_shop import Unfiled, unfiled
from idleonwikibot.core.store.images import archived_pak
from idleonwikibot.core.store.latest import refresh, retire_replaced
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
from idleonwikibot.core.store.steps import (
    WHOLE,
    Done,
    Hold,
    Record,
    Step,
    run_steps,
    why_run,
)
from idleonwikibot.core.store.update_report import (
    REPORT_FILE,
    UpdateReport,
    build_report,
    load_report,
    write_report,
)
from idleonwikibot.core.wiki import changelog_store, changes
from idleonwikibot.core.wiki.changelog_page.page import held_written, write
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.views import picture_index
from idleonwikibot.views.picture_index import MissingIndex, PictureIndex

#: Called with one line of progress. The pipeline takes minutes and silence for
#: minutes reads as a hang.
Progress = Callable[[str], None]

#: Called with ``(done, total, name)`` as each repository is exported.
Count = Callable[[int, int, str], None]

#: The steps of a build's update, in the order they run. ``--redo`` takes these.
SERVER, EXTRACT, FACTS, EXPORT, LOGIC, ARCHIVE = "server", "extract", "facts", "export", "logic", "archive"
IMAGES, CHANGELOG, REPORT, PICTURES = "images", "changelog", "report", "pictures"
WIKI_DATA, WIKI_CHANGES, CHECKLIST, LATEST = "wiki data", "wiki changelog", "checklist", "latest"
STEPS = (SERVER, EXTRACT, FACTS, EXPORT, LOGIC, ARCHIVE, IMAGES, CHANGELOG, REPORT,
         PICTURES, WIKI_DATA, WIKI_CHANGES, CHECKLIST, LATEST)

#: The stages :func:`run_update` reports through ``progress``: naming, then each step.
STAGES = ("naming the build", *STEPS)

#: The steps whose failure leaves ``latest/`` as it was: the capture, the export
#: and what is read from them.
CLEAN_FOR_LATEST = (EXTRACT, FACTS, EXPORT, LOGIC, ARCHIVE, CHANGELOG, REPORT)

#: The export's summary beside the build, so a resumed run's report still names
#: what failed and what was reused.
EXPORT_SUMMARY = "_export.json"

#: A build's patch notes, kept in its archive folder as ``<label>-patch-notes.md``.
PATCH_NOTES = "{label}-patch-notes.md"

#: The checklist's copy beside the build, so ``latest/`` carries it.
CHECKLIST_FILE = "checklist.md"


def _quiet(_: str) -> None:
    return None


@dataclass
class UpdateResult:
    """What `update` did."""

    source: BundleSource
    #: Set when this exact bundle was already captured and every step stands.
    already: VersionEntry | None = None
    label: str | None = None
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
    #: Each step's outcome, in order.
    steps: list[Done] = field(default_factory=list)
    #: Why ``latest/`` was left as it was, when it was.
    held: list[str] = field(default_factory=list)
    #: Event server keys no edition in ``event_editions.toml`` files.
    unfiled: list[Unfiled] = field(default_factory=list)


@dataclass
class Build:
    """What a build's steps share: where it is, what it is read from, and how."""

    label: str
    archive: Archive
    sections_root: Path
    exported_root: Path
    source: BundleSource
    pak: Pak | None
    result: UpdateResult
    installed: bool = False
    wiki_reads: bool = False
    at_the_time: bool = False
    workers: int = 1
    cache: Path | None = None
    count: Count | None = None
    progress: Progress = _quiet
    _decipherer: Decipherer | None = None

    @property
    def folder(self) -> Path:
        return self.exported_root / self.label

    @property
    def sections(self) -> Path:
        return self.sections_root / self.label

    @property
    def server_root(self) -> Path:
        """The server archive beside the archive this build is filed in."""
        return self.archive.root.parent / SERVER_ARCHIVE_ROOT.name

    @property
    def changes(self) -> Path:
        return folder_of(self.folder, Tree.CHANGES)

    def decipherer(self) -> Decipherer:
        if self._decipherer is None:
            self._decipherer = Decipherer(self.label, self.source.data, sections_root=self.sections_root)
        return self._decipherer

    def roots(self, *, sections: bool = True, exported: bool = True) -> list[str]:
        """The root arguments a command takes, pointing at this build's trees."""
        out = ["--archive-root", str(self.archive.root)]
        if sections:
            out += ["--sections-root", str(self.sections_root)]
        if exported:
            out += ["--exported-root", str(self.exported_root)]
        return out

    def previous(self) -> str | None:
        """The build before this one, in build order."""
        labels = [one.label for one in self.archive.in_build_order()]
        position = labels.index(self.label) if self.label in labels else -1
        return labels[position - 1] if position > 0 else None


def command(*argv: str) -> str:
    """Run one of the package's commands in this process; raise if it fails."""
    from idleonwikibot.core.cli import main

    code = main(list(argv))
    if code != 0:
        raise RuntimeError(f"`{argv[0]}` exited {code}")
    return ""


def build_steps(build: Build) -> list[Step]:
    """The update of one build, in order: what each step reads, runs and writes."""
    return [
        Step(SERVER, lambda: _server(build), code=("core/server",),
             skip=None if build.installed else "the build is not the Steam install's"),
        Step(EXTRACT, lambda: _extract(build), code=("core/extract", "paths.py"),
             outputs=(build.sections,), covers=(FACTS,)),
        Step(FACTS, lambda: _facts(build), reads=(EXTRACT,), code=("facts", "core/extract", "core/logic"),
             outputs=(build.sections / f"{FACTS_SECTION}.json",)),
        Step(EXPORT, lambda: _export(build), reads=(EXTRACT, FACTS), outputs=(build.folder / EXPORT_SUMMARY,)),
        Step(LOGIC, lambda: _logic(build), reads=(EXTRACT, FACTS), outputs=(build.folder / "logic",)),
        Step(ARCHIVE, lambda: _archive(build), reads=(EXTRACT,), code=("core/store/capture.py",)),
        Step(IMAGES, lambda: _images(build), reads=(ARCHIVE,),
             code=("core/export", "core/sprites", "core/store/images.py", "core/store/sprites.py",
                   "core/store/npcs.py", "core/store/coins.py", "core/store/doubled.py",
                   "core/tools/scenes", "core/cli/images.py", "core/cli/sprites.py"),
             outputs=(build.folder / IMAGES_DIR,)),
        Step(CHANGELOG, lambda: _changelog(build), reads=(ARCHIVE, EXPORT, FACTS, LOGIC), wants=(IMAGES,),
             code=WHOLE, outputs=(build.folder / "changelog.md", build.folder / "changelog",
                                  build.folder / "new", build.changes)),
        Step(REPORT, lambda: _report(build), reads=(EXPORT, FACTS, LOGIC), wants=(CHANGELOG,),
             outputs=(build.folder / NOT_YET_READ_FILE, build.folder / REPORT_FILE)),
        Step(PICTURES, lambda: _pictures(build), reads=(EXPORT, IMAGES), code=WHOLE,
             outputs=(build.folder / picture_index.INDEX,),
             skip=None if build.wiki_reads else "reads the wiki; asked for with --wiki-reads"),
        Step(WIKI_DATA, lambda: _wiki_data(build), reads=(EXPORT, FACTS, PICTURES), code=WHOLE,
             outputs=(build.folder / "wiki",)),
        Step(WIKI_CHANGES, lambda: _wiki_changes(build), reads=(CHANGELOG, PICTURES), code=WHOLE,
             outputs=(build.changes,)),
        Step(CHECKLIST, lambda: _checklist(build), reads=(REPORT,),
             wants=(IMAGES, PICTURES, WIKI_DATA, WIKI_CHANGES), code=WHOLE,
             outputs=(build.folder / CHECKLIST_FILE,)),
        Step(LATEST, lambda: _latest(build), reads=(ARCHIVE, EXPORT, REPORT),
             wants=(EXTRACT, FACTS, LOGIC, IMAGES, CHANGELOG, PICTURES, WIKI_DATA, WIKI_CHANGES, CHECKLIST),
             code=("core/store/latest.py",),
             skip=None if _newest(build) else "not the newest build"),
    ]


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
    redo: tuple[str, ...] = (),
    wiki_reads: bool = False,
) -> UpdateResult:
    """Fetch a build, and run every step of its update that does not stand.

    Args:
        label: What to call this build. ``None`` -- the ordinary case -- reads the
            name from the build itself. The name of a build already captured
            runs that build's steps from its archived bundle.
        archive: Where the capture is written.
        sections_root: The live ``sections/`` tree.
        exported_root: The live ``exported/`` tree.
        bundle: An explicit ``N.js``. Omit to read the Steam install.
        game_dir: The install directory, skipping Steam discovery.
        pak_path: An explicit ``default.pak``.
        force: Run every step again.
        at_the_time: Compare the previous capture's artefacts as it recorded
            them. Without it both builds are re-derived with today's code, so
            the changelog reports the game rather than this project's reading.
        progress: Called with each of :data:`STAGES` as it starts, and with
            messages between them.
        count: Called with ``(done, total, name)`` as each repository is
            exported.
        workers: Processes the export uses; 0 picks from cores and memory.
        cache: Where the export keeps each repository's last export, or ``None``.
        redo: Steps to run again, whatever their record says; every step
            reading one follows.
        wiki_reads: Run the steps that read the wiki (the picture index, and the
            checklist's and History's wiki parts). Nothing is ever sent.

    Raises:
        GameNotFound: If no bundle could be found.
        CaptureError: If the capture cannot be made.
        CannotName: If no label was given and none could be derived.
        KeyError: If ``redo`` names no step.
    """
    archived = _archived(archive, label) if bundle is None else None
    source = archived or load_bundle(bundle, game_dir)
    result = UpdateResult(source=source)
    existing = archive.find(source.sha256)
    if existing is not None:
        label = existing.label
    elif label is None:
        progress("naming the build")
        result.named = derive(archive, _stated_rows(source), letter=True)
        label = result.named.label
        progress(result.named.render())
    result.label = label

    pak = archived_pak(archive, existing) if archived is not None and existing is not None \
        else _load_pak(pak_path, progress)
    build = Build(
        label=label, archive=archive, sections_root=sections_root, exported_root=exported_root,
        source=source, pak=pak, result=result,
        installed=bundle is None and archived is None and existing is None,
        wiki_reads=wiki_reads, at_the_time=at_the_time, workers=workers, cache=cache, count=count, progress=progress,
    )
    steps = build_steps(build)
    redo = tuple(STEPS) if force else redo
    if existing is not None and not redo and _all_stand(steps, build.folder):
        result.already = existing
        return result

    early = EarlyPredecessor(archive, at_the_time, workers) if existing is None else None
    if early is not None and early.label is not None:
        progress(f"rebuilding {early.label} beside this build, to compare against")
    try:
        result.steps = run_steps(steps, build.folder, redo, progress)
    finally:
        if early is not None:
            early.finish()
    result.unfiled = unfiled(archive)
    return result


def _all_stand(steps: list[Step], folder: Path) -> bool:
    """Whether no step of an already captured build would run."""
    record = Record.load(folder)
    return all(step.skip is not None or why_run(step, record, set(), set()) is None for step in steps)


def _archived(archive: Archive, label: str | None) -> BundleSource | None:
    """The archived bundle of a build already captured under ``label``, or None."""
    if label is None:
        return None
    try:
        entry = archive.by_label(label).entry
    except (KeyError, MissingArtefact):
        return None
    if not archive.has_bundle(entry.sha256):
        return None
    return BundleSource(
        data=archive.read_bundle(entry.sha256),
        origin=str(archive.bundle_path(entry.sha256)),
        sha256=entry.sha256,
        build_id=entry.steam_build,
    )


def _newest(build: Build) -> bool:
    """Whether the build is the newest in build order, or not yet filed."""
    entries = build.archive.in_build_order()
    return not entries or entries[-1].label == build.label or build.archive.find(build.source.sha256) is None


def _server(build: Build) -> str:
    command("server", "fetch", "--server-archive", str(build.server_root))
    return f"snapshot kept in {build.server_root}"


def _extract(build: Build) -> str:
    result = build.result
    result.report = extract_bundle(
        build.source, build.label, build.sections_root, pak=build.pak,
        workers=build.workers, server_root=build.server_root,
    )
    return str(result.report.extracted)


def _facts(build: Build) -> str:
    results = facts_pass(parse(build.source.data), build.source.data, build.sections, indent=1,
                         only=[], workers=build.workers or None)
    if not results or results[0].status != "extracted":
        raise RuntimeError(results[0].error if results else "the facts pass read nothing")
    return f"{results[0].entries} records"


def _export(build: Build) -> str:
    summary = export_all(
        Version(build.label, build.sections_root), build.folder, progress=build.count,
        tolerant=True, workers=build.workers, cache=build.cache,
    )
    build.result.export = summary
    (build.folder / EXPORT_SUMMARY).write_text(
        json.dumps({"failed": summary.failed, "reused": summary.reused}, indent=1, sort_keys=True) + "\n",
        encoding="utf-8", newline="\n",
    )
    failed = f", {len(summary.failed)} failed: {', '.join(sorted(summary.failed))}" if summary.failed else ""
    return f"{len(summary.built)} repositories{failed}"


def _logic(build: Build) -> str:
    written = write_all(build.label, build.folder / "logic", build.decipherer())
    build.result.rules = len(written)
    write_handler_export(build.label, build.folder / "logic", build.decipherer(), build.workers or None)
    return f"{len(written)} rule pages"


def _archive(build: Build) -> str:
    # A capture already filed is never re-captured: its archived artefacts are
    # what the code of its day made, and the bundle and pak are kept as they are.
    held = build.archive.find(build.source.sha256)
    if held is not None:
        return f"already archived as {held.label}"
    build.result.captured = capture(
        build.archive, label=build.label, version=build.label, sections_root=build.sections_root,
        exported_root=build.exported_root, inputs=GameInputs(bundle=build.source.data, pak=build.pak),
    )
    return f"filed as {build.label}"


def _images(build: Build) -> str:
    command("images", "--version", build.label, *build.roots(sections=False))
    command("sprites", "--version", build.label, *build.roots())
    return ""


def _changelog(build: Build) -> str:
    _compare(build.archive, build.label, build.sections_root, build.exported_root, build.result,
             build.at_the_time, build.progress)
    result = build.result
    if result.changelog is None:
        return result.no_changelog or ""
    return f"{len(result.wiki_pages)} wiki page(s)"


def _report(build: Build) -> str:
    result = build.result
    if result.changelog is None and result.no_changelog is None:
        # The changelog step stood from an earlier run: the comparison is read
        # again (both builds' re-derivations are cached by then).
        result.changelog, result.no_changelog = compare_builds(build.archive, build.label, build.at_the_time, build.progress)
    exported = json.loads((build.folder / EXPORT_SUMMARY).read_text(encoding="utf-8"))
    lists = not_yet_read.gather(build.label, build.archive, build.sections_root, build.exported_root,
                                build.decipherer(), build.workers or None)
    not_yet_read.write(lists, build.exported_root)
    result.report_page = build_report(
        build.label, build.sections_root, build.exported_root, lists,
        failed_repositories=exported["failed"], reused_repositories=exported["reused"],
        changelog=result.changelog, no_changelog=result.no_changelog,
    )
    result.report_path = write_report(result.report_page, build.exported_root)
    return f"{len(result.report_page.refused_facts)} refused fact(s)"


def _pictures(build: Build) -> str:
    return command("wiki-pictures", "--version", build.label, *build.roots())


def _wiki_data(build: Build) -> str:
    return command("wiki-data", "--version", build.label, *build.roots(exported=False))


def _wiki_changes(build: Build) -> str:
    previous = build.previous()
    if previous is None:
        return "no earlier build"
    offline = () if build.wiki_reads else ("--offline",)
    return command("wiki-changes", previous, build.label, *offline, *build.roots())


def _checklist(build: Build) -> str:
    notes = build.archive.root / build.source.sha256[:12] / PATCH_NOTES.format(label=build.label)
    extra = ["--patch-notes", str(notes)] if notes.is_file() else []
    offline = [] if build.wiki_reads else ["--offline"]
    command("update-checklist", "--version", build.label, *offline, *extra, *build.roots())
    from idleonwikibot.core.cli.update_checklist import UPDATES_DIR

    shutil.copyfile(UPDATES_DIR / f"{build.label}-checklist.md", build.folder / CHECKLIST_FILE)
    return "" if extra else "no patch notes in the archive"


def _latest(build: Build) -> str:
    reasons = held_back(build)
    if reasons:
        build.result.held = reasons
        raise Hold(f"latest/ left as it was: {len(reasons)} reason(s)")
    build.result.mirrored = refresh(build.exported_root, build.label)
    return f"{build.result.mirrored} files; {retire_replaced(build.archive, build.label, build.sections_root, build.exported_root)}"


def held_back(build: Build) -> list[str]:
    """Why ``latest/`` must not take this build: what failed, refused or is held."""
    record = Record.load(build.folder)
    reasons = [f"{name}: not finished" for name in CLEAN_FOR_LATEST if record.finished(name) is None]
    try:
        report = load_report(build.label, build.exported_root)
    except FileNotFoundError:
        report = None
    if report is not None:
        reasons += [f"fact refused: {name}" for name in sorted(report.refused_facts)]
        reasons += [f"repository failed: {name}" for name in sorted(report.failed_repositories)]
    reasons += [f"repository held: {name} ({why})" for name, why in sorted(held_written(build.changes).items())]
    return reasons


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


#: Why a pair at today's counters is re-derived anyway: the counters are assigned
#: at merge, and the re-derivation cache is keyed on the code itself.
BOTH_REDERIVED = (
    "both builds are re-derived from their archived bundles with today's code, "
    "so the changelog compares the game and not this project's reading of it"
)


def compare_builds(
    archive: Archive, label: str, at_the_time: bool, progress: Progress
) -> tuple[Changelog | None, str | None]:
    """``label`` against the build before it: the changelog, or why there is none.

    Both builds are re-derived from their archived bundles with today's code
    unless ``at_the_time`` asks for the artefacts as recorded; see :func:`_compare`.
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
    why = None if at_the_time else (needs_rederiving((previous, current)) or BOTH_REDERIVED)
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
        stored = changelog_store.kept(report, names, stored_change.root_of(exported_root))
        built = changelog_store.draw(stored, pictures)
    except ValueError:
        return root, []
    return root, [write(root, built)]
