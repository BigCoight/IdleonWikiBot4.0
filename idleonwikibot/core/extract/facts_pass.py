"""The facts held in logic rather than in a table, written beside the sections.

A section rather than a tool's output for the reason the save-key table is one:
these are facts about a particular build that a patch can change, and a change
should reach the patch report with everything else. Deriving them on demand
from the installed game would answer for whatever Steam last overwrote.

**What is read is what :mod:`facts` declares** (:func:`facts.registry.all_facts`):
nothing lists a fact here. The records are written sorted by name, so one fact
reread on its own (``only=``) lands where a whole pass would put it.
"""

from __future__ import annotations

import json
from collections.abc import Collection
from pathlib import Path
from typing import Any

from tree_sitter import Tree

from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact, Record, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.facts.registry import all_facts, fact_named

__all__ = ["FACTS_SECTION", "facts_pass"]


def facts_pass(
    tree: Tree,
    source: bytes,
    destination: Path,
    indent: int,
    only: Collection[str] = (),
) -> list[SectionResult]:
    """Write the logic-held facts for one bundle.

    A fact that cannot be read is recorded as failed **by name** and the others
    are still written: one relocated constant should cost that constant, not
    the rest.

    A build of the game's earlier compiler is read through
    :func:`~core.extract.early_output.normalise`, which rewrites its forms into
    the ones the facts are written for; ``tree`` is then not used.

    Args:
        only: Read just these facts, by name, and merge them into the records
            already written; empty reads every fact and replaces the file. A
            fact named here that could not be read keeps no stale record.

    Raises:
        KeyError: If ``only`` names a fact no module declares.
    """
    if is_early(source):
        source = normalise(source)
        tree = parse(source)
    wanted: tuple[Fact[Any], ...] = (
        tuple(fact_named(name) for name in only) if only else all_facts()
    )
    seconds: dict[str, float] = {}
    records, refused = read_facts(tree, source, wanted, seconds)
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
    path.write_text(
        json.dumps(dict(sorted(records.items())), indent=indent, ensure_ascii=False),
        encoding="utf-8",
    )
    result.entries = len(records)
    return [result, *results]


def _merged(
    path: Path, records: dict[str, Record], refused: dict[str, str]
) -> dict[str, Record]:
    """The records already at ``path``, with these read over them and the refused dropped."""
    held: dict[str, Record] = (
        json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    )
    for name in refused:
        held.pop(name, None)
    return {**held, **records}
