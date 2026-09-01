"""Build every repository for one version and write it out.

Pulled out of the `export` command so that `update` runs exactly the same export
rather than its own copy of the loop. A capture that archived a slightly
different export from the one `export` writes would be worse than useless, since
the difference would only surface as a phantom change in the next patch report.

The counting is returned rather than printed, because the caller decides whether
it is going to standard output or into a capture's index entry.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.json_export import export_repository
from idleonwikibot.core.export.ts_export import export_typescript
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.registry import all_repositories, by_name
from idleonwikibot.repos.version import Version


@dataclass(frozen=True, slots=True)
class RepoExport:
    """One repository, as it came out."""

    name: str
    rows: int
    keyed: int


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
    #: Repositories built for other repositories to read and deliberately not
    #: written out. Counted apart from `absent`, because a repository this
    #: version has no data for and one whose rows are published under another
    #: name are different facts about the export.
    unwritten: list[str] = field(default_factory=list)
    files: int = 0

    @property
    def rows(self) -> int:
        return sum(repo.rows for repo in self.built)


def export_all(
    version: Version,
    root: Path,
    only: str | None = None,
    typescript: bool = True,
    progress: Progress | None = None,
) -> ExportSummary:
    """Build and write every repository this version has the sections for.

    Args:
        version: The version to build from.
        root: Where the ``repo/``, ``list/`` and ``ts/`` trees go.
        only: Build just this repository, by class name.
        typescript: Whether to write the TypeScript interfaces and data.
        progress: Called with ``(done, total, name)`` as each repository
            finishes. The total is real and known before the loop starts --
            `all_repositories()` is a list -- which is why this command gets a
            bar and `extract`, whose candidates are discovered, does not.
    """
    classes = [by_name(only)] if only else list(all_repositories())
    total = len(classes)
    summary = ExportSummary(root=root)
    built: list[Repository[Any]] = []

    for repo_class in classes:
        if not repo_class(version).sections_present():
            summary.absent.append(repo_class.__name__)
            continue
        repo = repo_class.load(version)
        if not repo_class.exported:
            # Built, so anything depending on it still gets it, and written
            # nowhere. The repository's own `exported` doc says where its rows
            # are published instead.
            summary.unwritten.append(repo_class.__name__)
            continue
        built.append(repo)
        summary.files += len(export_repository(repo, root))
        summary.built.append(
            RepoExport(repo_class.__name__, len(repo), len(repo.by_key))
        )
        if progress is not None:
            progress(
                len(summary.built) + len(summary.absent) + len(summary.unwritten),
                total,
                repo_class.__name__,
            )

    if typescript:
        summary.files += len(export_typescript(built, root))
    return summary
