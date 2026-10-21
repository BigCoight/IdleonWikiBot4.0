"""Build every repository for one version and write it out.

Pulled out of the `export` command so that `update` runs exactly the same export
rather than its own copy of the loop. A capture that archived a slightly
different export from the one `export` writes would be worse than useless, since
the difference would only surface as a phantom change in the next patch report.

The counting is returned rather than printed, because the caller decides whether
it is going to standard output or into a capture's index entry.
"""

from __future__ import annotations

import json
import shutil
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.find_index import build_index
from idleonwikibot.core.export.json_export import export_repository
from idleonwikibot.core.export.references import check_references
from idleonwikibot.core.export.ts_export import export_typescript
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import folder_of
from idleonwikibot.repos.registry import all_repositories, by_name
from idleonwikibot.repos.version import Version


@dataclass(frozen=True, slots=True)
class RepoExport:
    """One repository, as it came out."""

    name: str
    rows: int
    keyed: int


#: The folders of a version's directory that an export writes, and so the ones a
#: full export replaces; it writes :data:`SOURCES` and :data:`PROBLEMS` beside
#: them. `changelog/`,
#: `logic/`, `new/`, `wiki/`, `wikitext/` and `images/` beside them are written
#: by other commands and are left alone.
REPLACED = ("repo", "list", "ts")

#: The file beside those folders saying where each repository's rows come from.
SOURCES = "sources.json"

#: The file beside those folders holding each repository's problems, by name.
#: Written on every full export, empty included, so a build with none says so
#: rather than looking like one exported before the file existed.
PROBLEMS = "problems.json"

#: Called with how many repositories are done, how many there are, and the name
#: of the one just finished.
Progress = Callable[[int, int, str], None]


@dataclass
class ExportSummary:
    """What one export run produced."""

    root: Path
    built: list[RepoExport] = field(default_factory=list)
    #: Repositories whose sections this version does not contain. Not a failure:
    #: an older build simply has no world 7.
    absent: list[str] = field(default_factory=list)
    #: The section each absent repository lacked, its own or a dependency's.
    lacking: dict[str, str] = field(default_factory=dict)
    #: Repositories that raised while building, and the error. Only a tolerant
    #: export records these; any other raises.
    failed: dict[str, str] = field(default_factory=dict)
    files: int = 0
    #: What the search index took in (:func:`find_index.build_index`); empty
    #: for an export of one repository, which leaves the index as it was.
    index: dict[str, Any] = field(default_factory=dict)

    @property
    def rows(self) -> int:
        return sum(repo.rows for repo in self.built)


def export_all(
    version: Version,
    root: Path,
    only: str | None = None,
    typescript: bool = True,
    progress: Progress | None = None,
    tolerant: bool = False,
) -> ExportSummary:
    """Build and write every repository this version has the sections for.

    Args:
        version: The version to build from.
        root: Where the ``repo/``, ``list/`` and ``ts/`` trees go. A full
            export replaces them rather than merging into them, so a file from
            an earlier run -- a model under a name it has since lost -- does
            not survive. ``ts/`` is replaced only when the TypeScript is
            written, and nothing is replaced for ``only``, which writes a
            fraction of what is there.
        only: Build just this repository, by class name.
        typescript: Whether to write the TypeScript interfaces and data.
        progress: Called with ``(done, total, name)`` as each repository
            finishes. The total is real and known before the loop starts --
            `all_repositories()` is a list -- which is why this command gets a
            bar and `extract`, whose candidates are discovered, does not.
        tolerant: Record a repository that raises and go on, rather than
            raising. For a build years older than the repositories -- the
            sweep's -- where one table read differently must not cost the rest.
            A current build is exported strictly, so a fault is seen.
    """
    classes = [by_name(only)] if only else list(all_repositories())
    total = len(classes)
    summary = ExportSummary(root=root)
    built: list[Repository[Any]] = []

    if only is None:
        for folder in REPLACED:
            if folder != "ts" or typescript:
                _remove(root / folder)

    for repo_class in classes:
        missing = repo_class(version).missing_section()
        if missing is not None:
            summary.absent.append(repo_class.__name__)
            summary.lacking[repo_class.__name__] = missing
            continue
        try:
            repo = repo_class.load(version)
            summary.files += len(export_repository(repo, root))
        except Exception as error:  # noqa: BLE001 - see `tolerant`
            if not tolerant:
                raise
            summary.failed[repo_class.__name__] = f"{type(error).__name__}: {error}"
            continue
        built.append(repo)
        summary.built.append(
            RepoExport(repo_class.__name__, len(repo), len(repo.by_key))
        )
        if progress is not None:
            done = len(summary.built) + len(summary.absent) + len(summary.failed)
            progress(done, total, repo_class.__name__)

    check_references(built)
    if typescript:
        summary.files += len(export_typescript(built, root))
    _write_sources(root, [type(repo) for repo in built], merge=only is not None)
    summary.files += 1
    if only is None:
        _write_problems(root, version)
        summary.index = build_index(version.version, version.directory, root)
        summary.files += 2
    return summary


def _write_problems(root: Path, version: Version) -> None:
    """Write ``problems.json``: each repository's recorded problems, by name."""
    text = json.dumps(version.problems_by_repository(), indent=1, ensure_ascii=False)
    root.mkdir(parents=True, exist_ok=True)
    (root / PROBLEMS).write_text(f"{text}\n", encoding="utf-8")


def _write_sources(root: Path, classes: list[type[Repository[Any]]], merge: bool) -> None:
    """Write ``sources.json``: each repository's source and category, by name.

    Args:
        merge: Keep the entries already written for repositories not in
            ``classes``, as an export of one repository does.
    """
    path = root / SOURCES
    held: dict[str, Any] = (
        json.loads(path.read_text(encoding="utf-8")) if merge and path.is_file() else {}
    )
    for one in classes:
        held[one.__name__] = {"source": one.data_source(), "folder": folder_of(one)}
    root.mkdir(parents=True, exist_ok=True)
    text = json.dumps(dict(sorted(held.items())), indent=1)
    path.write_text(f"{text}\n", encoding="utf-8")


def _remove(folder: Path) -> None:
    """Delete a folder an export is about to rewrite, following no link."""
    if folder.is_symlink():
        folder.unlink()
    elif folder.exists():
        shutil.rmtree(folder)
