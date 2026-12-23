"""A build against the one before it: the comparison, its changelog page and the wiki's changelog data page.

Both builds are re-derived with today's code (:mod:`core.store.rederive`), so what is compared is the game.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import TYPE_CHECKING

from idleonwikibot.core.diff import stored_change
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import holding_data
from idleonwikibot.core.store.new import write_new
from idleonwikibot.core.store.published import pacific_day, published, years
from idleonwikibot.core.store.rederive import (
    CannotRederive,
    needs_rederiving,
    rederive_pair,
    take_live,
)
from idleonwikibot.core.store.report import (
    AT_THE_TIME,
    REDERIVED,
    Changelog,
    build_changelog,
    write_markdown,
)
from idleonwikibot.core.wiki import changelog_store, changes
from idleonwikibot.core.wiki.changelog_page.page import write
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.views.picture_index import MissingIndex, PictureIndex

if TYPE_CHECKING:
    from idleonwikibot.core.store.update_state import UpdateResult

#: Called with one line of progress.
Progress = Callable[[str], None]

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
    unless ``at_the_time`` asks for the artefacts as recorded; see :func:`compare`.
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


@holding_data()
def compare(
    archive: Archive,
    label: str,
    sections_root: Path,
    exported_root: Path,
    result: UpdateResult,
    at_the_time: bool,
    progress: Progress,
    server_root: Path = SERVER_ARCHIVE_ROOT,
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
    # A re-derivation reads this checkout's server snapshots: a build extracted with others' is not one.
    if not at_the_time and server_root.resolve() == SERVER_ARCHIVE_ROOT.resolve():
        take_live(archive, archive.by_label(label).entry, sections_root, exported_root)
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
        year = years({one.label: pacific_day(published(one.entry)) for one in (report.old, report.new)}).get(label, "")
    except ValueError:
        return root, []
    return root, [write(root, built, year)]
