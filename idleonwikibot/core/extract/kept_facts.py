"""Each code fact's last answer per bundle, reused while the code that reads it is unchanged.

A fact is a function of the bundle and of its reader. What a pass read is kept by the bundle's content and,
per fact, by the code its module reaches (:mod:`core.store.code_reach`), so an edit rereads the facts it can
change, and a build read twice (an update, then the comparison that derives it again) is read once.

**A fact that asks more than its own code is keyed on more.** One that walks every fact (the branches the rules
facts call) is noted as it reads (:mod:`repos._core.reads`), and is reused only while no fact's code changed.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
from collections.abc import Iterable
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.watched_source import Span
from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.fingerprint import newest_first, short_key
from idleonwikibot.facts._core.registry import declaring_modules
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.paths import CACHE_ROOT

#: Where the answers are kept: one folder per bundle, one file per fact and key.
KEPT = CACHE_ROOT / "facts"

#: Raised when what an entry holds, or how its key is made, changes.
FORMAT = "1"

#: The pass that reads every fact.
PASS = "idleonwikibot.core.extract.facts_pass"  # noqa: S105 -- a module's name

#: How many bundles are kept, the last used first.
BUNDLES = bot_parameter(8, why="the builds a run and its comparison read, and those a branch reads beside them")

#: How many answers each fact keeps for one bundle.
ANSWERS = bot_parameter(4, why="the main checkout's and the branches' in work, each with its own code")


@dataclass
class Answers:
    """What a pass read of some facts."""

    records: dict[str, Record] = field(default_factory=dict)
    refused: dict[str, str] = field(default_factory=dict)
    seconds: dict[str, float] = field(default_factory=dict)
    #: The facts that asked more than their own code while they read.
    asked: set[str] = field(default_factory=set)
    #: The bytes of the bundle each fact took (:mod:`core.extract.watched_source`).
    spans: dict[str, set[Span]] = field(default_factory=dict)

    def add(self, other: Answers) -> None:
        self.records |= other.records
        self.refused |= other.refused
        self.seconds |= other.seconds
        self.asked |= other.asked
        self.spans |= other.spans


class KeptFacts:
    """The kept answers for one bundle."""

    def __init__(self, source: bytes, root: Path | None = None) -> None:
        self.folder = (root or KEPT) / hashlib.sha256(source).hexdigest()[:16]

    @cached_property
    def _modules(self) -> dict[str, str]:
        """The module each fact is declared in: of those holding it, the one that reaches least."""
        return {name: min(sorted(held), key=_reaches) if held[1:] else held[0]
                for name, held in declaring_modules().items()}

    @cached_property
    def _every(self) -> str:
        """The digest of the code of every fact."""
        return package_reach().digest(PASS, *self._modules.values())

    def _path(self, name: str) -> Path | None:
        module = self._modules.get(name)
        if module is None or module not in package_reach().files:
            return None
        return self.folder / f"{name}.{short_key(FORMAT, name, package_reach().digest(PASS, module))}.json"

    def answers(self, facts: Iterable[Fact[BaseModel]]) -> Answers:
        """What is kept for ``facts`` and still stands."""
        found = Answers()
        for fact in facts:
            path = self._path(fact.name)
            held = _read(path) if path is not None else None
            if held is None or held.get("every") not in {None, self._every}:
                continue
            refused = held.get("refused")
            if isinstance(refused, str):
                found.refused[fact.name] = refused
            else:
                found.records[fact.name] = held["record"]
            found.seconds[fact.name] = float(str(held["seconds"]))
            found.spans[fact.name] = _spans(held["spans"])
        return found

    def keep(self, read: Answers) -> None:
        """Keep what a pass read, and drop the oldest answers and bundles past what is kept."""
        self.folder.mkdir(parents=True, exist_ok=True)
        for name in (*read.records, *read.refused):
            path = self._path(name)
            if path is None:
                continue
            answer: dict[str, Json] = {"refused": read.refused[name]} if name in read.refused else {"record": read.records[name]}
            every = self._every if name in read.asked else None
            _write(path, {**answer, "every": every, "seconds": read.seconds.get(name, 0.0),
                          "spans": [at for span in _outermost(read.spans.get(name, set())) for at in span]})
            for old in newest_first(self.folder.glob(f"{name}.*.json"))[ANSWERS:]:
                old.unlink(missing_ok=True)
        os.utime(self.folder)
        for old in newest_first(one for one in self.folder.parent.iterdir() if one.is_dir())[BUNDLES:]:
            shutil.rmtree(old, ignore_errors=True)


def _reaches(module: str) -> int:
    return len(package_reach().modules([module]))


def _widest_first(span: Span) -> Span:
    return span[0], -span[1]


def _outermost(spans: set[Span]) -> list[Span]:
    """``spans`` in order without those inside another: what covers a byte covers it either way."""
    found: list[Span] = []
    for start, end in sorted(spans, key=_widest_first):
        if not found or end > found[-1][1]:
            found.append((start, end))
    return found


def _spans(flat: Json) -> set[Span]:
    """The spans from their starts and ends in turn, as an answer keeps them."""
    ends = [at for at in flat if isinstance(at, int)] if isinstance(flat, list) else []
    return set(zip(ends[::2], ends[1::2], strict=True))


def _read(path: Path) -> dict[str, Json] | None:
    try:
        held: Json = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return held if isinstance(held, dict) else None


def _write(path: Path, held: dict[str, Json]) -> None:
    partial = path.with_name(f"{path.name}.{os.getpid()}.part")
    partial.write_text(json.dumps(held, ensure_ascii=False), encoding="utf-8")
    os.replace(partial, path)
