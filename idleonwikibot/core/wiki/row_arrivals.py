"""The archived build each row of the export first appears in."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.fingerprint import digest_file, digest_text
from idleonwikibot.core.store.kept_outputs import kept

#: What a row already in the earliest archived build is said to be introduced in.
BEFORE_FIRST = "before 1.00"

#: Builds read at once by :func:`introduced`: each worker holds one build's whole data.
WORKERS = 4


@dataclass
class Introduced:
    """Each row's first archived build, by repository and key, and the builds oldest first."""

    rows: dict[str, dict[str, str]]
    order: list[str]

    def first(self, rows: Sequence[tuple[str, str]]) -> str:
        """The oldest introducing build among an entity's own rows, or ``""`` where none is known."""
        found = [self.rows[repo][key] for repo, key in rows if key in self.rows.get(repo, {})]
        if not found:
            return ""
        at = {build: index for index, build in enumerate([BEFORE_FIRST, *self.order])}
        return found[min((at.get(build, len(at)), place) for place, build in enumerate(found))[1]]


class _RowKeys(BaseModel):
    """The row keys of one build's repositories, in the build's order."""

    keys: dict[str, list[str]]


def _keys(job: tuple[Path, str, frozenset[str]]) -> tuple[str, dict[str, list[str]]]:
    """One archived build's row keys of the named repositories (run in a worker), read once per capture and code."""
    root, label, wanted = job
    version = Archive(root).by_label(label)

    def work() -> tuple[list[Path], _RowKeys]:
        no_files: list[Path] = []
        return no_files, _RowKeys(keys={
            path.rpartition("/")[2]: list(rows)
            for path, rows in version.data().values.items()
            if path.rpartition("/")[2] in wanted
        })

    inputs = (digest_file(version.path(Artefact.DATA)), digest_text(*sorted(wanted)))
    return label, kept(f"row-keys/{label}", inputs, (__name__,), root, _RowKeys, work).keys


def introduced(
    archive: Archive, repositories: Iterable[str], workers: int = WORKERS,
    progress: Callable[[str], None] | None = None,
) -> Introduced:
    """Each row's first archived build, by repository and key.

    Every archived build's data is read, oldest first, in worker processes. A
    key in the oldest build is :data:`BEFORE_FIRST`.
    """
    wanted = frozenset(repositories)
    labels = [entry.label for entry in archive.in_build_order() if archive.open(entry).holds(Artefact.DATA)]
    found: dict[str, dict[str, str]] = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        jobs: list[tuple[Path, str, frozenset[str]]] = [(archive.root, label, wanted) for label in labels]
        read = dict(pool.map(_keys, jobs))
    for at, label in enumerate(labels):
        if progress:
            progress(label)
        for repo, keys in read[label].items():
            seen = found.setdefault(repo, {})
            for key in keys:
                seen.setdefault(key, BEFORE_FIRST if at == 0 else label)
    return Introduced(found, labels)
