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
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.cache import ExportCache, asked_of
from idleonwikibot.core.export.find_index import build_index
from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.core.export.parts import (
    RepoResult,
    build_one,
    plan_of,
    start_worker,
    work,
)
from idleonwikibot.core.export.ts_export import TsPlan, write_typescript
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import folder_of
from idleonwikibot.repos._core.registry import all_repositories, by_name
from idleonwikibot.repos._core.version import Version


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

#: What one export worker peaks at: measured on the largest build, rounded up.
PER_WORKER = 2 * 1024**3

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
    #: Repositories copied from the last export because nothing they read changed.
    reused: list[str] = field(default_factory=list)

    @property
    def rows(self) -> int:
        return sum(repo.rows for repo in self.built)


def export_all(
    version: Version,
    root: Path,
    only: str | None = None,
    typescript: bool | None = None,
    progress: Progress | None = None,
    tolerant: bool = False,
    workers: int = 1,
    cache: Path | None = None,
    newest: bool | None = None,
) -> ExportSummary:
    """Build and write every repository this version has the sections for.

    The newest build alone gets the TypeScript and the search index: an older
    build's export is the bot's own input, and neither is read from it.

    Args:
        version: The version to build from.
        root: Where the ``repo/``, ``list/`` and ``ts/`` trees go. A full
            export replaces them rather than merging into them, so a file from
            an earlier run -- a model under a name it has since lost -- does
            not survive. ``ts/`` is replaced only when the TypeScript is
            written, and nothing is replaced for ``only``, which writes a
            fraction of what is there.
        only: Build just this repository, by class name.
        typescript: Whether to write the TypeScript interfaces and data; by
            default, when the build is the newest.
        progress: Called with ``(done, total, name)`` as each repository
            finishes. The total is real and known before the loop starts --
            `all_repositories()` is a list -- which is why this command gets a
            bar and `extract`, whose candidates are discovered, does not.
        tolerant: Record a repository that raises and go on, rather than
            raising. For a build years older than the repositories -- the
            sweep's -- where one table read differently must not cost the rest.
            A current build is exported strictly, so a fault is seen.
        workers: How many processes build repositories. ``1`` builds in this
            process. The files written are the same either way. A worker
            builds from the registry, so a repository defined outside it needs ``1``.
        cache: Where the last export of each repository is kept. A repository
            whose inputs have not changed since is copied from there instead of
            built, and named in :attr:`ExportSummary.reused`. Used only by a
            full export.
        newest: Whether the build is the newest archived one; asked of the
            archive when not given.
    """
    if newest is None:
        newest = Archive().is_newest(version.version)
    if typescript is None:
        typescript = newest
    classes = [by_name(only)] if only else list(all_repositories())
    total = len(classes)
    summary = ExportSummary(root=root)

    if only is None:
        for folder in REPLACED:
            if folder != "ts" or typescript:
                _remove(root / folder)

    present: list[type[AnyRepository]] = []
    for repo_class in classes:
        missing = repo_class(version).missing_section()
        if missing is not None:
            summary.absent.append(repo_class.__name__)
            summary.lacking[repo_class.__name__] = missing
        else:
            present.append(repo_class)

    names = [one.__name__ for one in present]
    by_class = {one.__name__: one for one in present}
    store = ExportCache(cache, version, typescript, by_class) if cache and only is None else None
    results: dict[str, RepoResult] = {}
    if store is not None:
        for name in names:
            found = store.resolve(name)
            if found is not None:
                try:
                    results[name] = store.restore(name, found, root)
                except OSError:
                    # Removed under us by another export keeping its last few
                    # entries: built instead.
                    continue
                summary.reused.append(name)

    def done(name: str) -> None:
        if progress is not None:
            progress(len(results) + len(summary.absent), total, name)

    pending = [name for name in names if name not in results]
    if store is not None and pending:
        keeping(version)
    count = worker_count(PER_WORKER, len(pending), workers if workers > 0 else None)
    if len(pending) > 1 and count > 1:
        _in_workers(version, root, pending, typescript, tolerant, count, results, done, store is not None)
    else:
        for name in pending:
            results[name] = build_one(version, by_class[name], root, typescript, tolerant)
            done(name)

    built: list[type[AnyRepository]] = []
    plans: list[TsPlan] = []
    # A dependency a worker built beside a repository records its problems there; this
    # process takes them in as a serial run records them, unless it exported that one itself.
    for result in list(results.values()):
        for name, problems in result.beside.items():
            if name not in results:
                version.adopt(name, problems, [])
    for repo_class in present:
        result = results[repo_class.__name__]
        if result.failed is not None:
            summary.failed[result.name] = result.failed
            version.adopt(result.name, result.problems, result.outside)
            continue
        if not result.recorded:
            version.adopt(result.name, result.problems, result.outside)
        summary.files += len(result.files)
        built.append(repo_class)
        summary.built.append(RepoExport(result.name, result.rows, result.keyed))
        if typescript:
            plans.append(plan_of(result))

    if typescript:
        summary.files += len(write_typescript(plans, root))
    _write_sources(root, built, merge=only is not None)
    summary.files += 1
    if store is not None:
        _keep(store, results, names, root, summary.reused)
    if only is None:
        _write_problems(root, version)
        summary.files += 1
    if only is None and newest:
        summary.index = build_index(version.version, version.directory, root)
        summary.files += 1
    return summary


def _in_workers(
    version: Version,
    root: Path,
    pending: list[str],
    typescript: bool,
    tolerant: bool,
    count: int,
    results: dict[str, RepoResult],
    done: Callable[[str], None],
    keep: bool,
) -> None:
    """Build ``pending`` in ``count`` processes, each holding its own ``Version``."""
    with ProcessPoolExecutor(
        max_workers=count,
        initializer=start_worker,
        initargs=(version.version, str(version.sections_root), version.strict, keep),
    ) as pool:
        futures = {
            pool.submit(work, name, str(root), typescript, tolerant): name for name in pending
        }
        for future in as_completed(futures):
            results[futures[future]] = future.result()
            done(futures[future])


def _keep(
    store: ExportCache,
    results: dict[str, RepoResult],
    names: list[str],
    root: Path,
    reused: list[str],
) -> None:
    """Store every export built this run under the key of what it read."""
    keys = dict(store.restored)

    def below(name: str) -> dict[str, str]:
        return {one: key_of(one) for one in results[name].reads.get("repositories", []) if one in results}

    def key_of(name: str) -> str:
        if name not in keys:
            result = results[name]
            keys[name] = store.key(name, asked_of(result), result.models, below(name))
        return keys[name]

    for name in names:
        if name not in reused and results[name].failed is None:
            store.store(results[name], key_of(name), below(name), root)


def _write_problems(root: Path, version: Version) -> None:
    """Write ``problems.json``: each repository's recorded problems, by name."""
    text = json.dumps(version.problems_by_repository(), indent=1, ensure_ascii=False)
    root.mkdir(parents=True, exist_ok=True)
    (root / PROBLEMS).write_text(f"{text}\n", encoding="utf-8")


def _write_sources(root: Path, classes: list[type[AnyRepository]], merge: bool) -> None:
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
