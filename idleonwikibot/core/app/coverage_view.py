"""The "Not yet read" pages and the update report, shaped for their templates.

Both read files a build's export holds -- ``not_yet_read.json`` and
``update_report.json`` -- because building either takes minutes. A page asked
for a build that has neither says which command writes it, rather than a 404:
the build exists, and the answer to "why is this empty" is one command.

**Every entry links to where the work is done**: a section to the data browser
open on it, a handler to the handler browser searching for it, a rule to the
rule browser the same way. The templates build the links.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.app.views.common import picker_versions
from idleonwikibot.core.coverage.not_yet_read import NOT_YET_READ_FILE, NotYetRead, load
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.update_report import REPORT_FILE, UpdateReport, load_report


@dataclass(frozen=True, slots=True)
class CoveragePage:
    """What one of the three pages renders."""

    label: str | None
    versions: list[VersionEntry]
    new_only: bool
    lists: NotYetRead | None = None
    report: UpdateReport | None = None
    #: Why there is nothing to show, with the command that writes it.
    missing: str | None = None


def offered(archive: Archive, exported_root: Path, filename: str) -> list[VersionEntry]:
    """The captures whose export holds ``filename``, newest build first."""
    return [
        entry
        for entry in picker_versions(archive)
        if generated_files.exists(exported_root / entry.label / filename)
    ]


def lists_page(
    archive: Archive, exported_root: Path, label: str | None, new_only: bool
) -> CoveragePage:
    """Either "Not yet read" page: the lists of the build named, else the newest.

    Raises:
        KeyError: If ``label`` names a capture the archive does not hold.
    """
    versions = offered(archive, exported_root, NOT_YET_READ_FILE)
    chosen = _chosen(archive, label, versions)
    if chosen is None:
        return CoveragePage(
            None,
            versions,
            new_only,
            missing=(
                f"No build has its {NOT_YET_READ_FILE} yet. `update` writes it, or:\n"
                f"    python -m idleonwikibot not-yet-read --version <label>"
            ),
        )
    try:
        lists = load(chosen, exported_root)
    except FileNotFoundError as error:
        return CoveragePage(chosen, versions, new_only, missing=str(error))
    return CoveragePage(chosen, versions, new_only, lists=lists)


def report_page(archive: Archive, exported_root: Path, label: str | None) -> CoveragePage:
    """The update report of the build named, else the newest that has one.

    Raises:
        KeyError: If ``label`` names a capture the archive does not hold.
    """
    versions = offered(archive, exported_root, REPORT_FILE)
    chosen = _chosen(archive, label, versions)
    if chosen is None:
        return CoveragePage(
            None, versions, False, missing="No build has an update report yet: `update` writes one."
        )
    try:
        report = load_report(chosen, exported_root)
    except FileNotFoundError as error:
        return CoveragePage(chosen, versions, False, missing=str(error))
    return CoveragePage(chosen, versions, False, report=report)


def _chosen(archive: Archive, label: str | None, versions: list[VersionEntry]) -> str | None:
    if label:
        archive.by_label(label)
        return label
    return versions[0].label if versions else None
