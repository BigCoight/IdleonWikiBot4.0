"""The facts page: every fact's value over every archived build.

Reads what ``facts-history`` wrote (:mod:`core.extract.fact_history`); it runs
nothing itself. A fact is listed with the builds it read, the builds it
refused after reading -- a reader that lost code it once matched -- and every
build whose value changed, which is the review list: each is a patch that
moved something, or a reader that began matching other code.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.extract.fact_history import HISTORY_ROOT, History, load
from idleonwikibot.facts._core.registry import all_facts


@dataclass
class Run:
    """Consecutive builds that read the same value, or refused alike."""

    first: str
    last: str
    builds: int
    value: str | None
    refused: str | None


@dataclass
class FactRow:
    """One fact on the page."""

    name: str
    about: str
    read: int = 0
    refused: int = 0
    lost: list[str] = field(default_factory=list)
    changes: list[tuple[str, str]] = field(default_factory=list)
    held: bool = False


def rows(root: Path = HISTORY_ROOT) -> list[FactRow]:
    """Every declared fact, with its history where one is written."""
    found = []
    for fact in all_facts():
        row = FactRow(fact.name, fact.about)
        history = load(fact.name, root)
        if history is not None:
            row.held = True
            row.read = sum(1 for one in history.builds if one.value is not None)
            row.refused = len(history.builds) - row.read
            row.lost = history.lost()
            row.changes = history.changes()
        found.append(row)
    return found


def runs(history: History) -> list[Run]:
    """The history as runs of builds, oldest first."""
    found: list[Run] = []
    for one in history.builds:
        key = (one.value, None if one.value else (one.refused or "")[:200])
        if found and (found[-1].value, found[-1].refused) == key:
            found[-1].last = one.label
            found[-1].builds += 1
            continue
        found.append(Run(one.label, one.label, 1, key[0], key[1]))
    return found


def detail(name: str, root: Path = HISTORY_ROOT) -> dict[str, Any] | None:
    """One fact's runs, and each distinct value as JSON; None where unwritten."""
    history = load(name, root)
    if history is None:
        return None
    return {
        "name": name,
        "runs": runs(history),
        "values": {key: json.dumps(value, indent=1, ensure_ascii=False)[:20_000] for key, value in history.values.items()},
        "changes": history.changes(),
        "lost": history.lost(),
    }
