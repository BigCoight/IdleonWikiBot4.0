"""The one page an update ends on: what broke, what is new, what changed.

``update`` takes minutes and touches every stage, and its outcome is spread over
the extraction manifest, the export, the changelog and the "Not yet read" lists.
This gathers the three questions a maintainer asks after it into one record,
``update_report.json`` beside the build's export, which the app renders at
``/report``:

- **what broke**: every fact that refused, every repository that failed to
  build, and every repository with a problem the previous build did not have;
- **what is new**: the entries of both "Not yet read" lists that are new in
  this build;
- **what changed**: one line per comparison of the changelog, and every fact
  whose value differs from the previous build's, for review: a patch that
  moves a constant changes a fact, and so does a reader that began matching
  the wrong code.

**Problems are compared by message.** A repository whose problems are the
previous build's, word for word, has nothing new to say; one with any message
the previous build did not record is listed with those messages only. Where the
previous build's export holds no ``problems.json``, nothing can be called new
and every problem is listed, which :attr:`UpdateReport.problems_compared` says.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.coverage.not_yet_read import NotYetRead
from idleonwikibot.core.diff.assets import AssetDiff
from idleonwikibot.core.diff.data import ExportDiff
from idleonwikibot.core.diff.logic import LogicDiff
from idleonwikibot.core.diff.sections import SectionDiff
from idleonwikibot.core.export.run import PROBLEMS
from idleonwikibot.core.extract.facts import FACTS_SECTION, RETIRED
from idleonwikibot.core.store.report import Changelog
from idleonwikibot.models._core.manifest import ManifestSections
from idleonwikibot.repos._core.version import Version

#: Written beside a build's export, read by the app's report page.
REPORT_FILE = "update_report.json"


@dataclass(frozen=True, slots=True)
class Change:
    """One comparison of the changelog, in a line."""

    title: str
    summary: str
    needs_attention: bool


@dataclass
class UpdateReport:
    """What one update found."""

    label: str
    previous: str | None
    #: Facts that refused, by name, and why.
    refused_facts: dict[str, str] = field(default_factory=dict)
    #: Facts whose rule the game removed, by name, and why: not a break.
    retired_facts: dict[str, str] = field(default_factory=dict)
    #: Repositories that raised while exporting, and the error.
    failed_repositories: dict[str, str] = field(default_factory=dict)
    #: Repositories copied from the last export because nothing they read changed.
    reused_repositories: list[str] = field(default_factory=list)
    #: Repositories with problems the previous build did not record, and those.
    new_problems: dict[str, list[str]] = field(default_factory=dict)
    #: Whether the previous build's problems were there to compare against.
    problems_compared: bool = False
    #: The "Not yet read" entries new in this build, by list, and the totals.
    new_sections: list[str] = field(default_factory=list)
    new_columns: list[str] = field(default_factory=list)
    new_unnamed: list[str] = field(default_factory=list)
    new_code: list[str] = field(default_factory=list)
    totals: dict[str, int] = field(default_factory=dict)
    #: Which "new" comparisons the lists could make.
    compared: list[str] = field(default_factory=list)
    changes: list[Change] = field(default_factory=list)
    #: Repositories whose rows or fields moved, by class name.
    changed_repositories: list[str] = field(default_factory=list)
    #: Facts read on both builds whose values differ, by name.
    changed_facts: list[str] = field(default_factory=list)
    #: Why there is no changelog, when there is none.
    no_changelog: str | None = None
    #: True for a report written after the capture, which never learned which
    #: repositories failed to build.
    failed_unknown: bool = False

    @property
    def broke(self) -> int:
        return len(self.refused_facts) + len(self.failed_repositories) + len(self.new_problems)

    def to_json(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_json(cls, payload: dict[str, Any]) -> UpdateReport:
        held = dict(payload)
        held["changes"] = [Change(**one) for one in held.get("changes", [])]
        return cls(**held)


def build_report(
    label: str,
    sections_root: Path,
    exported_root: Path,
    lists: NotYetRead,
    failed_repositories: dict[str, str],
    changelog: Changelog | None,
    no_changelog: str | None = None,
    reused_repositories: list[str] | None = None,
) -> UpdateReport:
    """The report for ``label``, from what the update has just written."""
    report = UpdateReport(
        label=label,
        previous=lists.previous,
        failed_repositories=dict(failed_repositories),
        reused_repositories=list(reused_repositories or []),
        no_changelog=no_changelog,
    )
    report.refused_facts = refused_facts(Version(label, sections_root))
    report.refused_facts.update(
        {name: why for name, why in lists.refused.items() if name not in report.refused_facts}
    )
    report.retired_facts = {name: why for name, why in report.refused_facts.items() if why.startswith(RETIRED)}
    for name in report.retired_facts:
        del report.refused_facts[name]
    current = _problems(paths.reading(exported_root / label))
    held = _problems(paths.reading(exported_root / lists.previous)) if lists.previous else None
    report.problems_compared = held is not None
    for name, messages in (current or {}).items():
        before = set((held or {}).get(name, []))
        fresh = [one for one in messages if one not in before]
        if fresh:
            report.new_problems[name] = fresh
    report.new_sections = [one.name for one in lists.sections if one.new]
    report.new_columns = [one.spelling for one in lists.columns if one.new]
    report.new_unnamed = [f"{one.repository}.{one.field}" for one in lists.unnamed if one.new]
    report.new_code = [
        f"{one.kind} of {one.literals} in {', '.join([*one.rules, *one.handlers][:3])}"
        for one in lists.code
        if one.new
    ]
    report.totals = {
        "sections": len(lists.sections),
        "columns": len(lists.columns),
        "unnamed": len(lists.unnamed),
        "code": len(lists.code),
    }
    report.compared = list(lists.compared)
    if lists.previous:
        report.changed_facts = changed_facts(paths.reading(sections_root / lists.previous), paths.reading(sections_root / label))
    if changelog is not None:
        report.changes = [
            Change(one.title, summarise(one.result) if one.made else "not made", one.needs_attention)
            for one in changelog.comparisons
        ]
        report.changed_repositories = sorted(
            repo.name
            for one in changelog.comparisons
            if one.made and isinstance(one.result, ExportDiff)
            for repo in one.result.touched
        )
    return report


def refused_facts(version: Version) -> dict[str, str]:
    """Every fact the extraction recorded as failed, by name, and why."""
    prefix = f"{FACTS_SECTION}."
    return {
        one.name.removeprefix(prefix): one.error or ""
        for one in ManifestSections.of(version.manifest().get("sections", []), "manifest sections").values
        if one.name.startswith(prefix) and one.status == "failed"
    }


def changed_facts(before: Path, after: Path) -> list[str]:
    """The facts both builds read whose records differ, compared as parsed."""
    held = [_facts(one) for one in (before, after)]
    old, new = held
    return sorted(name for name in set(old) & set(new) if old[name] != new[name])


def _facts(directory: Path) -> dict[str, Any]:
    path = directory / f"{FACTS_SECTION}.json"
    if not path.is_file():
        return {}
    found: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return found


def summarise(result: object) -> str:
    """One comparison's outcome as counts."""
    if isinstance(result, SectionDiff):
        return (
            f"{len(result.added)} new sections, {len(result.removed)} removed, "
            f"{len(result.newly_failing)} newly failing"
        )
    if isinstance(result, ExportDiff):
        return f"{len(result.touched)} repositories changed"
    if isinstance(result, LogicDiff):
        return (
            f"{len(result.added)} rules added, {len(result.removed)} removed, "
            f"{len(result.changed)} changed"
        )
    if isinstance(result, AssetDiff):
        return (
            f"{len(result.added)} pictures added, {len(result.removed)} removed, "
            f"{len(result.redrawn)} redrawn"
        )
    return "see the changelog"


def write_report(report: UpdateReport, exported_root: Path) -> Path:
    path = exported_root / report.label / REPORT_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report.to_json(), indent=1, ensure_ascii=False)
    path.write_text(f"{text}\n", encoding="utf-8")
    return path


def load_report(label: str, exported_root: Path) -> UpdateReport:
    """The report ``update`` wrote for ``label``.

    Raises:
        FileNotFoundError: If ``update`` never wrote one for that build.
    """
    path = paths.reading(exported_root / label / REPORT_FILE)
    if not path.is_file():
        raise FileNotFoundError(
            f"No update report for {label}: `update` writes one when it captures a build."
        )
    return UpdateReport.from_json(json.loads(path.read_text(encoding="utf-8")))


def problems_at(directory: Path) -> dict[str, list[str]] | None:
    """The problems an exported build recorded, by repository, or None where it kept none."""
    return _problems(directory)


def _problems(directory: Path) -> dict[str, list[str]] | None:
    path = paths.reading(directory / PROBLEMS)
    if not path.is_file():
        return None
    found: dict[str, list[str]] = json.loads(path.read_text(encoding="utf-8"))
    return found
