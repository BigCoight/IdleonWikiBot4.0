"""The facts held in logic rather than in a table, written beside the sections.

A section rather than a tool's output for the reason the save-key table is one:
these are facts about a particular build that a patch can change, and a change
should reach the patch report with everything else. Deriving them on demand
from the installed game would answer for whatever Steam last overwrote.

**What is read is what :mod:`facts` declares** (:func:`facts._core.registry.all_facts`):
nothing lists a fact here. The records are written sorted by name, so one fact
reread on its own (``only=``) lands where a whole pass would put it.
"""

from __future__ import annotations

import json
from collections.abc import Collection
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from pydantic import BaseModel
from tree_sitter import Tree

from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact, Record, read_facts
from idleonwikibot.core.extract.kept_facts import Answers, KeptFacts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.watched_source import WatchedSource
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.core.store import generated_files
from idleonwikibot.facts._core.registry import all_facts, fact_named

__all__ = ["FACTS_SECTION", "facts_pass"]


def facts_pass(
    tree: Tree | None,
    source: bytes,
    destination: Path,
    indent: int,
    only: Collection[str] = (),
    workers: int | None = None,
) -> list[SectionResult]:
    """Write the logic-held facts for one bundle.

    A fact that cannot be read is recorded as failed **by name** and the others
    are still written: one relocated constant should cost that constant, not
    the rest.

    A build of the game's earlier compiler is read through
    :func:`~core.extract.early_output.normalise`, which rewrites its forms into
    the ones the facts are written for; ``tree`` is then not used.

    A fact read from this bundle before by the same code is not read again
    (:mod:`core.extract.kept_facts`).

    Args:
        tree: The bundle's tree; None to parse it only if a fact is read.
        only: Read just these facts, by name, and merge them into the records
            already written; empty reads every fact and replaces the file. A
            fact named here that could not be read keeps no stale record.
        workers: Processes reading facts at once, each parsing the bundle;
            ``1`` reads every fact here, ``None`` as many as cores and memory allow.

    Raises:
        KeyError: If ``only`` names a fact no module declares.
    """
    if is_early(source):
        source, tree = normalise(source), None
    wanted: tuple[Fact[BaseModel], ...] = (
        tuple(fact_named(name) for name in only) if only else all_facts()
    )
    found = answers_for(tree, source, wanted, workers, _last_seconds(destination))
    records, refused, seconds = found.records, found.refused, found.seconds
    results = [
        SectionResult(
            name=f"{FACTS_SECTION}.{name}",
            owner="CustomBlocks",
            module=None,
            offset=0,
            status="failed",
            error=why,
        )
        for name, why in sorted(refused.items())
    ]
    result = SectionResult(
        name=FACTS_SECTION,
        owner="CustomBlocks",
        module=None,
        offset=0,
        status="extracted" if records else "failed",
        fact_seconds=seconds,
    )
    if not records:
        result.error = "no fact could be read from any customBlock"
        return [result, *results]

    path = destination / f"{FACTS_SECTION}.json"
    if only:
        records = _merged(path, records, refused)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(dict(sorted(records.items())), indent=indent, ensure_ascii=False),
        encoding="utf-8",
    )
    result.entries = len(records)
    return [result, *results]


#: What one process reading facts peaks at: the bundle's tree and what the pass
#: remembers of it (2.3 GB on 1.23).
PER_WORKER = 2_400 * 2**20

#: Fewer facts than this are read here: a worker's parse would cost more than it saves.
FEW = 8


def answers_for(
    tree: Tree | None,
    source: bytes,
    facts: tuple[Fact[BaseModel], ...],
    workers: int | None = None,
    last: dict[str, float] | None = None,
) -> Answers:
    """What each of ``facts`` answers on ``source``: kept from when this code last read it, or read now and kept."""
    kept = KeptFacts(source)
    found = kept.answers(facts)
    missing = tuple(one for one in facts if one.name not in found.seconds)
    if missing:
        read = read_in_parallel(tree, source, missing, workers, last)
        kept.keep(read)
        found.add(read)
    return found


def read_in_parallel(
    tree: Tree | None,
    source: bytes,
    facts: tuple[Fact[BaseModel], ...],
    workers: int | None = None,
    last: dict[str, float] | None = None,
) -> Answers:
    """:func:`~core.extract.facts.read_facts`, with the facts shared among processes.

    Each fact is read on its own, so the records are the serial read's. The facts
    are split by the time each took last (``last``), longest first onto the
    least loaded process; this process reads one share, on ``tree`` where it is given.
    """
    count = 1 if len(facts) < FEW else worker_count(PER_WORKER, len(facts), workers)
    took = dict(last or {})
    usual = sorted(took.values())[len(took) // 2] if took else 1.0
    shares: list[list[Fact[BaseModel]]] = [[] for _ in range(count)]
    loads = [0.0] * count
    for fact in sorted(facts, key=lambda one: -took.get(one.name, usual)):
        least = loads.index(min(loads))
        shares[least].append(fact)
        loads[least] += took.get(fact.name, usual)
    if count == 1:
        return _read(tree or parse(source), source, facts)
    with ProcessPoolExecutor(count - 1) as pool:
        jobs = [pool.submit(_read_share, source, [fact.name for fact in share]) for share in shares[1:]]
        found = _read(tree or parse(source), source, tuple(shares[0]))
        for job in jobs:
            found.add(job.result())
    return found


def _read(tree: Tree, source: bytes, facts: tuple[Fact[BaseModel], ...]) -> Answers:
    found = Answers()
    found.records, found.refused = read_facts(tree, WatchedSource(source), facts, found.seconds, found.asked, found.spans)
    return found


def _read_share(source: bytes, names: list[str]) -> Answers:
    """Read ``names`` on a parse of ``source`` of this process's own. Run in a worker."""
    return _read(parse(source), source, tuple(fact_named(name) for name in names))


def _last_seconds(destination: Path) -> dict[str, float]:
    """The time each fact took when this build was last extracted, if it was."""
    try:
        manifest = json.loads(generated_files.read_bytes(destination / "_manifest.json"))
    except (OSError, ValueError):
        return {}
    for one in manifest.get("sections", []):
        if one.get("name") == FACTS_SECTION:
            return {str(name): float(took) for name, took in (one.get("fact_seconds") or {}).items()}
    return {}


def _merged(
    path: Path, records: dict[str, Record], refused: dict[str, str]
) -> dict[str, Record]:
    """The records already at ``path``, with these read over them and the refused dropped."""
    held: dict[str, Record] = (
        json.loads(generated_files.read_bytes(path)) if generated_files.exists(path) else {}
    )
    for name in refused:
        held.pop(name, None)
    return {**held, **records}
