"""What the steps of one build's update share: the build being updated, and what the run has done so far."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.export.run import ExportSummary
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.runner import ExtractionReport
from idleonwikibot.core.extract.source import BundleSource
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import CaptureResult
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.event_shop import Unfiled
from idleonwikibot.core.store.naming import Name
from idleonwikibot.core.store.report import (
    Changelog,
)
from idleonwikibot.core.store.steps import (
    LOGS,
    Done,
)
from idleonwikibot.core.store.update_report import (
    UpdateReport,
)
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT

#: Called with one line of progress. The pipeline takes minutes and silence for
#: minutes reads as a hang.
Progress = Callable[[str], None]

#: Called with ``(done, total, name)`` as each repository is exported.
Count = Callable[[int, int, str], None]


def quiet(_: str) -> None:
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
    progress: Progress = quiet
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

    @property
    def checks(self) -> Path:
        """What the checklist's checks of the build alone found, for the checklist to put with the rest."""
        return self.folder / LOGS / "checks.json"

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
