"""A run's data pages: those kept from an earlier run, and the rest built, side by side where it pays.

The result is the same however the pages were come by: each says what it read (:mod:`core.wiki.page_build`),
and the run puts them together in the pages' own order.
"""

from __future__ import annotations

from collections.abc import Callable, Collection, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from functools import partial
from pathlib import Path

from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.core.export.kept_work import KeptWork
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.core.wiki.data_page import DataPage
from idleonwikibot.core.wiki.page_build import PageBuilder, PageResult, joins_of
from idleonwikibot.core.wiki.reads_map import ReadsMap
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.reads import Reads
from idleonwikibot.repos._core.version import Version

#: What one process building pages peaks at: the repositories the pages read and the rules they run.
PER_WORKER = bot_parameter(2_500 * 2**20, why="the peak of a process building every page, measured on the largest build")

#: Fewer pages than this are built here: a process loads the repositories before its first page.
FEW = bot_parameter(8, why="where a process that must load the repositories first stops paying for itself")


@dataclass(frozen=True)
class PageJob:
    """One page to build: its title where it is known before it is built, the module that builds it, and the work."""

    title: str | None
    owner: str
    run: Callable[[Source, str], DataPage]


def results(source: Source, version: str, jobs: Sequence[PageJob], kept: KeptWork[PageResult] | None, workers: int | None) -> list[PageResult]:
    """Each job's page, in the jobs' order.

    Args:
        kept: Where pages are kept between runs; None builds every page and keeps none.
        workers: Processes building pages; ``1`` builds them here, ``None`` as many as cores and memory allow.
    """
    found: dict[int, PageResult] = {}
    if kept is not None:
        for at, job in enumerate(jobs):
            held = kept.find(job.title, job.owner) if job.title is not None else None
            if held is not None:
                found[at] = held
    missing = [at for at in range(len(jobs)) if at not in found]
    for at, result in zip(missing, _built(source, version, [jobs[at] for at in missing], workers, kept is not None), strict=True):
        found[at] = result
        title = jobs[at].title
        if kept is not None and title is not None and result.stands:
            kept.keep(title, jobs[at].owner, result)
    return [found[at] for at in range(len(jobs))]


def _built(source: Source, version: str, jobs: Sequence[PageJob], workers: int | None, keep: bool) -> list[PageResult]:
    """The pages built, their repositories loaded where they are kept and kept where they are built with ``keep``."""
    count = worker_count(PER_WORKER, len(jobs), workers) if len(jobs) >= FEW else 1
    if count == 1:
        if keep and jobs:
            keeping(source.version)
        builder = PageBuilder(source)
        return [builder.build(partial(job.run, source, version)) for job in jobs]
    build = source.version
    with ProcessPoolExecutor(count, initializer=_start, initargs=(build.version, build.sections_root, build.strict, keep)) as pool:
        labels: list[str] = [version for _ in jobs]
        return [*pool.map(_build, labels, jobs)]


_builder: PageBuilder | None = None


def _start(label: str, sections_root: Path, strict: bool, keep: bool) -> None:
    global _builder  # noqa: PLW0603 -- a worker's one source, shared by the pages it builds
    version = Version(label, sections_root, strict)
    _builder = PageBuilder(Source.for_version(keeping(version) if keep else version))


def _build(version: str, job: PageJob) -> PageResult:
    assert _builder is not None
    return _builder.build(partial(job.run, _builder.source, version))


def reads_in_order(found: Sequence[PageResult], worked_out: Collection[str]) -> list[Reads]:
    """What each page read, a join's reads told by the first page in order to use it.

    Args:
        worked_out: The joins already worked out before the first page.
    """
    told = set(worked_out)
    out: list[Reads] = []
    for result in found:
        reads = result.asked.reads()
        waiting = joins_of(reads.inputs)
        while waiting:
            name = waiting.pop()
            if name not in told and name in result.joins:
                told.add(name)
                own = result.joins[name].reads()
                reads.merge(own)
                waiting += joins_of(own.inputs)
        out.append(reads)
    return out


def add_repositories(map_: ReadsMap, source: Source, found: Sequence[PageResult]) -> None:
    """Note what every repository built for the pages read, and the module it is in."""
    for result in found:
        for name, asked in result.repositories.items():
            map_.repositories[name] = asked.reads()
        map_.repository_modules |= result.modules
    map_.repositories |= source.loader.repo_reads
    map_.repository_modules |= {type(one).__name__: type(one).__module__ for one in source.loader.built()}
