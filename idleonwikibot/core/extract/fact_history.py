"""Every fact's value on every archived build, and where it changed.

A declaration is run on every capture the archive holds a bundle for, and what
it read -- or why it refused -- is kept per build, oldest build first. The
history answers two questions the facts pass cannot, because it sees one build:

- **does the declaration still read old builds?** A shape that reads 1.22 but
  refuses 1.10, where the old reader worked, has lost something;
- **when did a value change?** A changed value is listed for review: a patch
  that moves a constant changes the fact, and so does a reader that started
  matching the wrong code. Two builds are compared on :func:`canonical` records,
  so a minifier's renamed locals and a moved byte offset are not changes.

**The history is incremental.** Each entry is keyed by the build's bundle and by
the declaration's hash -- its module's source and the source of every module of
this package it imports, however deep -- so changing one fact reruns that fact
only, and a build already read is never parsed again for it. One file per fact under
``generated/facts/history/``; a value is stored once however many builds share
it.
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from collections.abc import Callable, Iterable
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass, field
from functools import cache
from pathlib import Path
from types import ModuleType
from typing import Any

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import Fact, read_facts
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.core.store import generated_files
from idleonwikibot.paths import GENERATED_ROOT, PACKAGE_ROOT

#: Where each fact's history is written, one file per fact.
HISTORY_ROOT = GENERATED_ROOT / "facts" / "history"

#: Record fields holding a byte offset into the bundle (a roll's ``Draw.at``):
#: where the code sits, which every edit elsewhere in the bundle moves.
POSITION_FIELDS = frozenset({"at"})

#: The minifier's local names: one or two characters, renamed on every build.
#: A property (after ``.``) and the text of a quoted string keep their names.
_TOKEN = re.compile(r""""(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\.?[A-Za-z_$][\w$]*""")
_KEYWORDS = frozenset({"do", "if", "in"})


@dataclass
class BuildRead:
    """What one declaration did on one build."""

    label: str
    #: The bundle's short hash.
    bundle: str
    #: The digest of the value read, or None where it refused.
    value: str | None
    refused: str | None = None


@dataclass
class History:
    """One fact's reads, oldest build first, and its distinct values."""

    name: str
    declaration: str
    builds: list[BuildRead] = field(default_factory=list)
    values: dict[str, Any] = field(default_factory=dict)
    #: The build the game removed the rule in (the fact's ``retired_in``).
    retired_in: str | None = None

    def changes(self) -> list[tuple[str, str]]:
        """``(earlier build, build)`` for every build whose value differs from the
        last build that read."""
        found: list[tuple[str, str]] = []
        last: tuple[str, str] | None = None
        for one in self.builds:
            if one.value is None:
                continue
            now = self._canonical(one.value)
            if last is not None and last[1] != now:
                found.append((last[0], one.label))
            last = (one.label, now)
        return found

    def _canonical(self, key: str) -> str:
        return digest(canonical(self.values[key])) if key in self.values else key

    def lost(self) -> list[str]:
        """Builds that refused after an earlier build read, up to the build
        the game removed the rule in."""
        seen = False
        lost: list[str] = []
        for one in self.builds:
            if one.label == self.retired_in:
                break
            if one.value is not None:
                seen = True
            elif seen:
                lost.append(one.label)
        return lost

    def to_json(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_json(cls, payload: dict[str, Any]) -> History:
        builds = [BuildRead(**one) for one in payload.get("builds", [])]
        return cls(
            payload["name"], payload["declaration"], builds, dict(payload.get("values", {})), payload.get("retired_in")
        )


def digest(record: Any) -> str:
    """A record's identity, as written: keys sorted, JSON's own spelling."""
    text = json.dumps(record, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def canonical(record: Any) -> Any:
    """``record`` as two builds are compared: byte offsets dropped, and in each
    string the minifier's local names renamed in order of first use."""
    if isinstance(record, dict):
        return {key: canonical(value) for key, value in record.items() if key not in POSITION_FIELDS}
    if isinstance(record, list):
        return [canonical(one) for one in record]
    if isinstance(record, str):
        return _renamed(record)
    return record


def _renamed(text: str) -> str:
    names: dict[str, str] = {}

    def local(match: re.Match[str]) -> str:
        token = match.group()
        if token[0] in "\"'." or len(token) > 2 or token in _KEYWORDS:
            return token
        return names.setdefault(token, f"${len(names)}")

    return _TOKEN.sub(local, text)


def declaration_hash(fact: Fact[Any]) -> str:
    """The source the fact's value depends on: its module and every module of
    this package it imports, however deep.

    A change to the shape library or the canonical tree therefore reads every
    shaped fact again, and a change to one fact's module reads that fact alone.
    Only the parts that decide a value count (:data:`VALUE_PARTS`).
    """
    hashed = hashlib.sha256()
    for path in sorted(_closure(Path(declaring_module(fact).__file__ or ""))):
        hashed.update(_file_hash(path))
    return hashed.hexdigest()[:16]


@cache
def _file_hash(path: Path) -> bytes:
    return hashlib.sha256(path.read_bytes()).digest()


@cache
def _closure(path: Path) -> frozenset[Path]:
    """``path`` and every module file of this package it imports, transitively."""
    seen: set[Path] = set()
    stack = [path]
    while stack:
        one = stack.pop()
        if one in seen:
            continue
        seen.add(one)
        stack.extend(_imported_files(one))
    return frozenset(seen)


#: The parts of the package a fact's value can depend on: its reader, the
#: shapes and the code machinery it runs, and the model it is validated
#: against. A repository, a subject or a command reads facts and never changes
#: one, so editing them does not read every build again.
VALUE_PARTS = ("facts", "models", "core/extract", "core/logic", "paths.py")


def _decides_value(path: Path) -> bool:
    relative = path.relative_to(PACKAGE_ROOT).as_posix()
    return relative == "__init__.py" or relative.startswith(VALUE_PARTS)


@cache
def _imported_files(path: Path) -> tuple[Path, ...]:
    found = []
    for name in sorted(_imported(path.read_text(encoding="utf-8"))):
        relative = Path(*name.split(".")[1:])
        # ``import idleonwikibot`` names the package itself: no module file.
        candidates = (PACKAGE_ROOT / relative.with_suffix(".py"),) if relative.parts else ()
        for candidate in (*candidates, PACKAGE_ROOT / relative / "__init__.py"):
            if candidate.is_file():
                if _decides_value(candidate):
                    found.append(candidate)
                break
    return tuple(found)


def declaring_module(fact: Fact[Any]) -> ModuleType:
    """The module of :mod:`facts` that declares ``fact``."""
    for name, module in sorted(sys.modules.items()):
        if name.startswith("idleonwikibot.facts.") and any(value is fact for value in vars(module).values()):
            return module
    raise LookupError(f"no module of idleonwikibot.facts declares {fact.name}")


def _imported(source: str) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("idleonwikibot"):
            names.add(node.module)
        elif isinstance(node, ast.Import):
            names.update(one.name for one in node.names if one.name.startswith("idleonwikibot"))
    return names


def load(name: str, root: Path = HISTORY_ROOT) -> History | None:
    path = root / f"{name}.json"
    if not generated_files.exists(path):
        return None
    return History.from_json(json.loads(generated_files.read_bytes(path)))


def read_as_declared[M: BaseModel](fact: Fact[M], label: str, record: Json | None, root: Path = HISTORY_ROOT) -> bool:
    """Whether ``record``, build ``label``'s held read of ``fact``, is what the fact as declared now reads there:
    its history is of the declaration as it stands and holds that build's read with this value. A build whose
    facts were extracted under another declaration holds a record the code no longer makes."""
    held = load(fact.name, root)
    return held is not None and held.declaration == declaration_hash(fact) and any(
        one.label == label and one.value == digest(record) for one in held.builds)


def save(history: History, root: Path = HISTORY_ROOT) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    path = root / f"{history.name}.json"
    path.write_text(json.dumps(history.to_json(), indent=1, ensure_ascii=False), encoding="utf-8")
    return path


def wanted(
    facts: Iterable[Fact[Any]], builds: list[tuple[str, str]], root: Path = HISTORY_ROOT, again: bool = False
) -> dict[str, list[str]]:
    """The facts each build still has to be read for, by build label.

    Args:
        builds: ``(label, bundle sha256)``, oldest first.
        again: Read every fact on every build, whatever is held.
    """
    missing: dict[str, list[str]] = {}
    for fact in facts:
        held = None if again else load(fact.name, root)
        current = held is not None and held.declaration == declaration_hash(fact)
        done = {(one.label, one.bundle) for one in held.builds} if held is not None and current else set()
        for label, sha in builds:
            if (label, sha[:12]) not in done:
                missing.setdefault(label, []).append(fact.name)
    return missing


def held_records(
    facts: Iterable[Fact[BaseModel]], label: str, root: Path = HISTORY_ROOT
) -> tuple[dict[str, Json], list[str]]:
    """Each fact's record on build ``label`` as its history holds it, and the facts it does not hold.

    A history holds a fact when it is of the declaration as it stands and has read ``label``; a
    build the declaration refused leaves the fact out, as a reread would. Every other fact is
    returned by name, to be read from the bundle.
    """
    held: dict[str, Json] = {}
    missing: list[str] = []
    for fact in facts:
        history = load(fact.name, root)
        read = None
        if history is not None and history.declaration == declaration_hash(fact):
            read = next((one for one in history.builds if one.label == label), None)
        if history is None or read is None:
            missing.append(fact.name)
        elif read.value is not None:
            held[fact.name] = history.values[read.value]
    return held, missing


#: What one process reading a build peaks at: its parse and what the pass remembers (2.3 GB on 1.23).
PER_WORKER = 2_400 * 2**20


def read_build(
    label: str, sha: str, names: list[str], archive_root: Path | None = None
) -> tuple[str, str, dict[str, Any], dict[str, str]]:
    """Read ``names`` on one archived build: ``(label, sha, records, refusals)``.

    Run in a worker process: it parses the bundle, which no two builds share.
    """
    from idleonwikibot.core.extract.early_output import is_early, normalise
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.core.store.archive import Archive
    from idleonwikibot.facts._core.registry import fact_named

    source = (Archive() if archive_root is None else Archive(archive_root)).read_bundle(sha)
    if is_early(source):
        source = normalise(source)
    records, refused = read_facts(parse(source), source, tuple(fact_named(one) for one in names))
    written = json.loads(json.dumps(records, ensure_ascii=False))
    return label, sha, written, refused


def update(
    facts: tuple[Fact[Any], ...],
    builds: list[tuple[str, str]],
    workers: int | None,
    root: Path = HISTORY_ROOT,
    again: bool = False,
    count: Callable[[int, int, str], None] | None = None,
    archive_root: Path | None = None,
) -> list[History]:
    """Bring every fact's history up to date with the builds, and save it.

    Args:
        builds: ``(label, bundle sha256)``, oldest first.
        workers: Builds read at once; ``None`` as many as cores and memory allow.
        count: Called with ``(done, total, label)`` as each build is read.
        archive_root: The archive the bundles are read from.
    """
    missing = wanted(facts, builds, root, again)
    results: dict[str, tuple[str, dict[str, Any], dict[str, str]]] = {}
    if missing:
        reading = [(label, sha) for label, sha in builds if label in missing]
        with ProcessPoolExecutor(worker_count(PER_WORKER, len(reading), workers)) as pool:
            # Newest first: the newest bundles are the largest, and started last
            # they would be read alone at the end.
            jobs = [
                pool.submit(read_build, label, sha, missing[label], archive_root) for label, sha in reversed(reading)
            ]
            for done, job in enumerate(as_completed(jobs), start=1):
                label, sha, records, refused = job.result()
                results[label] = (sha, records, refused)
                print(f"  {label}: {len(records)} read, {len(refused)} refused", flush=True)
                if count is not None:
                    count(done, len(jobs), label)
    histories = []
    for fact in facts:
        histories.append(_merged(fact, builds, results, root, again))
        save(histories[-1], root)
    return histories


def _merged(
    fact: Fact[Any],
    builds: list[tuple[str, str]],
    results: dict[str, tuple[str, dict[str, Any], dict[str, str]]],
    root: Path,
    again: bool,
) -> History:
    declaration = declaration_hash(fact)
    held = None if again else load(fact.name, root)
    kept = {one.label: one for one in held.builds} if held is not None and held.declaration == declaration else {}
    values = dict(held.values) if held is not None and kept else {}
    history = History(fact.name, declaration, retired_in=fact.retired_in)
    for label, sha in builds:
        if label in results and (fact.name in results[label][1] or fact.name in results[label][2]):
            _sha, records, refused = results[label]
            if fact.name in records:
                key = digest(records[fact.name])
                values.setdefault(key, records[fact.name])
                history.builds.append(BuildRead(label, sha[:12], key))
            else:
                history.builds.append(BuildRead(label, sha[:12], None, refused[fact.name]))
        elif label in kept and kept[label].bundle == sha[:12]:
            history.builds.append(kept[label])
    used = {one.value for one in history.builds if one.value is not None}
    history.values = {key: value for key, value in values.items() if key in used}
    return history
