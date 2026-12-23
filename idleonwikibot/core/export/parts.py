"""Build and write one repository, as a value another process or a stored run can supply.

:func:`build_one` is the whole of one repository's export: build it, write its two
JSON views, read its TypeScript, check its references. What it returns is plain
data (:class:`RepoResult`), so the same result comes from a worker process, from
the calling process, or from a stored run (:mod:`core.export.cache`).
"""

from __future__ import annotations

import importlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.export.json_export import export_repository
from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.core.export.references import check_references
from idleonwikibot.core.export.ts_export import TsPlan, ts_plan
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.reads import Reads, recording
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.version import Version


@dataclass
class RepoResult:
    """One repository, exported."""

    name: str
    rows: int = 0
    keyed: int = 0
    #: The JSON views it wrote, relative to the export root, with ``/``.
    files: list[str] = field(default_factory=list)
    #: Problems recorded while it built.
    problems: list[str] = field(default_factory=list)
    #: Problems its reference check recorded, outside any build.
    outside: list[str] = field(default_factory=list)
    #: What it read: repositories, sections and facts, as :meth:`Reads.as_json`.
    reads: dict[str, Any] = field(default_factory=dict)
    #: What else it read, by name (:mod:`repos._core.read_inputs`), sorted.
    inputs: list[str] = field(default_factory=list)
    #: Its row models as ``(module, qualified name)``, the declared one first.
    models: list[tuple[str, str]] = field(default_factory=list)
    data: str | None = None
    failed: str | None = None
    #: True when the problems are already in the caller's ``Version``.
    recorded: bool = False
    #: Problems its dependencies recorded where they built beside it, by repository: a worker's,
    #: which the caller's ``Version`` never saw.
    beside: dict[str, list[str]] = field(default_factory=dict)


def model_names(models: tuple[type[Model], ...]) -> list[tuple[str, str]]:
    return [(one.__module__, one.__qualname__) for one in models]


def model_classes(names: list[tuple[str, str]]) -> tuple[type[Model], ...]:
    found: list[type[Model]] = []
    for module, qualified in names:
        one: Any = importlib.import_module(module)
        for part in qualified.split("."):
            one = getattr(one, part)
        found.append(one)
    return tuple(found)


def plan_of(result: RepoResult) -> TsPlan:
    assert result.data is not None
    return TsPlan(result.name, model_classes(result.models), result.data)


#: How a tolerant export records a repository that raised (``build_one``).
UNBUILT = "could not be built"


def build_one(
    version: Version, repo_class: type[AnyRepository], root: Path, typescript: bool, tolerant: bool
) -> RepoResult:
    """Build one repository for ``version``, write its JSON under ``root``, and describe it."""
    name = repo_class.__name__
    result = RepoResult(name)
    reads = Reads()
    try:
        with recording(reads):
            repo = repo_class.load(version)
            written = export_repository(repo, root)
            plan = ts_plan(repo) if typescript else None
            before = len(version.problems_by_repository().get("", []))
            check_references([repo])
    except Exception as error:  # noqa: BLE001 - see `tolerant`
        if not tolerant:
            raise
        result.failed = f"{type(error).__name__}: {error}"
        # Recorded as the repository's problem too, so a reader of the build's
        # problems (the changelog's hold) sees a table that was not built.
        result.problems = [f"{name}: {UNBUILT} on this build: {result.failed}"]
        return result
    found = version.problems_by_repository()
    result.problems = found.get(name, [])
    result.outside = found.get("", [])[before:]
    own = Loader.for_version(version).repo_reads.get(name)
    if own is not None:
        reads.merge(own)
    reads.repositories.discard(name)
    result.reads = reads.as_json()
    result.inputs = sorted(reads.inputs)
    result.rows, result.keyed = len(repo), len(repo.by_key)
    result.files = [one.relative_to(root).as_posix() for one in written]
    if plan is not None:
        result.models = model_names(plan.models)
        result.data = plan.data
    result.recorded = True
    return result


_worker: dict[str, Any] = {}


def start_worker(label: str, sections_root: str, strict: bool, keep: bool) -> None:
    """Pool initialiser: one ``Version`` per worker, so its dependencies build once there; with ``keep``, once in all."""
    version = Version(label, Path(sections_root), strict)
    _worker["version"] = keeping(version) if keep else version


def work(name: str, root: str, typescript: bool, tolerant: bool) -> RepoResult:
    version: Version = _worker["version"]
    result = build_one(version, by_name(name), Path(root), typescript, tolerant)
    result.recorded = False
    result.beside = {one: found for one, found in version.problems_by_repository().items() if one not in (name, "")}
    return result
