"""Find game data by value: the query side of the build's ``find.sqlite``.

A number typed into the search box is looked up as it is stored **and as the
game would display it from a stored value**. The forms are :data:`FORMS`, and
the page lists them; none is applied silently, and every hit says which form
found it. A hit found by an earlier form is not listed again under a later one.

``x`` is what was typed, ``d`` its decimals, ``unit`` is ``10**-d``, and ``s`` is
the stored value looked for:

* a displayed value ``v`` **reads as** ``x`` when rounding or truncating ``v`` to
  ``d`` decimals gives ``x``, that is ``x - unit/2 <= v < x + unit``;
* percent of a reciprocal means a display of ``100 / s``; ``100 - x`` and the
  two scalings are exact.

A string is searched as a case-blind substring with ``_`` read as a space.
"""

from __future__ import annotations

import json
import sqlite3
import time
from collections.abc import Iterator
from dataclasses import asdict, dataclass, field
from decimal import Decimal, InvalidOperation
from functools import cache
from pathlib import Path
from typing import Any
from urllib.parse import quote

from idleonwikibot import paths
from idleonwikibot.core.export.find_index import (
    HANDLER,
    INDEX_FILE,
    REPO,
    RULE,
    SECTION,
    build_index,
    normal,
)
from idleonwikibot.core.store import generated_files

#: Hits listed per group; the group says how many there are.
PER_GROUP = 25

#: Hits fetched per form before they are grouped.
PER_FORM = 4000

#: The order groups are listed in within a form.
KIND_ORDER = {SECTION: 0, REPO: 1, RULE: 2, HANDLER: 3}

#: A tolerance for an exact form, absorbing float arithmetic and nothing else.
EXACT = 1e-9

#: The forms, stored value ``s`` against typed ``x``: ``(name, what the page says)``.
FORMS: tuple[tuple[str, str], ...] = (
    ("stored", "the value as stored: s = x"),
    ("complement", "100 minus the value: s = 100 − x"),
    ("fraction", "a fraction shown as a percentage: s × 100 = x"),
    ("complement-fraction", "the rest of a fraction shown as a percentage: (1 − s) × 100 = x"),
    ("percent", "a percentage stored as hundredths: s ÷ 100 = x"),
    ("percent-reciprocal", "a percentage of a reciprocal: 100 ÷ s reads as x"),
    ("reciprocal", "a reciprocal: 1 ÷ s reads as x"),
    ("rounded", "a value that reads as x after rounding or truncating to its digits"),
)


@dataclass(frozen=True, slots=True)
class Window:
    """A range of stored values one form accepts."""

    form: str
    low: float
    high: float
    #: Whether ``high`` is itself accepted.
    closed: bool = True


def decimals_of(text: str) -> tuple[Decimal, int] | None:
    """What was typed as a number, and its decimals; None when it is not one."""
    cleaned = text.strip().removesuffix("%").strip()
    try:
        value = Decimal(cleaned)
    except InvalidOperation:
        return None
    if not value.is_finite():
        return None
    return value, max(0, -int(value.as_tuple().exponent))


def windows(text: str) -> list[Window]:
    """The stored-value ranges a typed number can be, form by form.

    Returns:
        Nothing when ``text`` is not a number.
    """
    parsed = decimals_of(text)
    if parsed is None:
        return []
    value, digits = parsed
    x = float(value)
    unit = 10.0**-digits

    def exact(form: str, stored: float) -> Window:
        return Window(form, stored - EXACT, stored + EXACT)

    found = [
        exact("stored", x),
        exact("complement", 100 - x),
        exact("fraction", x / 100),
        exact("complement-fraction", 1 - x / 100),
        exact("percent", x * 100),
    ]
    low, high = x - unit / 2, x + unit
    if low > 0:
        found.append(Window("percent-reciprocal", 100 / high, 100 / low, closed=True))
        found.append(Window("reciprocal", 1 / high, 1 / low, closed=True))
    found.append(Window("rounded", low, high, closed=False))
    return found


@dataclass(slots=True)
class Group:
    """The hits of one form, in one place that holds them."""

    form: str
    kind: str
    owner: str
    total: int = 0
    hits: list[dict[str, Any]] = field(default_factory=list)


@dataclass(slots=True)
class Result:
    """One search, ready to render or to send as JSON."""

    query: str
    label: str
    kind: str
    forms: list[dict[str, str]]
    groups: list[Group]
    total: int
    elapsed_ms: float
    held: dict[str, Any]


def link(label: str, kind: str, owner: str, path: str, text: str) -> str:
    """Where a hit is shown in the app."""
    version = quote(label)
    if kind == SECTION:
        return f"/data?version={version}&section={quote(owner)}"
    if kind == REPO:
        row = path.split("/", 1)[0]
        return f"/data?version={version}&repo={quote(owner)}&q={quote(row)}"
    page = "rules" if kind == RULE else "handlers"
    return f"/{page}?version={version}&q={quote(owner)}"


def _grouped(label: str, form: str, rows: list[tuple[Any, ...]], query: str) -> list[Group]:
    groups: dict[tuple[str, str], Group] = {}
    for kind, owner, path, shown, line in rows:
        group = groups.setdefault((kind, owner), Group(form, kind, owner))
        group.total += 1
        if len(group.hits) < PER_GROUP:
            group.hits.append(
                {
                    "path": path,
                    "shown": shown,
                    "line": line,
                    "link": link(label, kind, owner, path, query),
                }
            )
    return sorted(groups.values(), key=lambda g: (KIND_ORDER[g.kind], g.owner))


def _fetch(db: sqlite3.Connection, sql: str, args: tuple[Any, ...], seen: set[int]) -> list[tuple[Any, ...]]:
    rows = []
    for hit, kind, owner, path, shown, line in db.execute(sql, args):
        if hit not in seen:
            seen.add(hit)
            rows.append((kind, owner, path, shown, line))
    return rows


_HIT_BY_NUMBER = (
    "SELECT h.id, h.kind, h.owner, h.path, h.shown, h.line FROM num n "
    "JOIN hit h ON h.id = n.hit WHERE n.value >= ? AND n.value {upper} ? "
    "ORDER BY h.id LIMIT ?"
)
_HIT_BY_TEXT = (
    "SELECT h.id, h.kind, h.owner, h.path, h.shown, h.line FROM txt t "
    "JOIN hit h ON h.id = t.hit WHERE instr(t.value, ?) > 0 "
    "ORDER BY (t.value = ?) DESC, length(t.value), h.id LIMIT ?"
)


def search(directory: Path, label: str, query: str) -> Result:
    """Search one build's index.

    Raises:
        FileNotFoundError: If the build has no index; the message names the
            command that writes it.
    """
    index = generated_files.place(directory / INDEX_FILE)
    if not index.is_file():
        raise FileNotFoundError(
            f"No search index for {label} at {index}. "
            f"`python -m idleonwikibot export --version {label}` writes it."
        )
    started = time.perf_counter()
    db = sqlite3.connect(f"file:{index.as_posix()}?mode=ro", uri=True)
    try:
        held = {key: json.loads(value) for key, value in db.execute("SELECT key, value FROM meta")}
        seen: set[int] = set()
        groups: list[Group] = []
        text = query.strip()
        spans = windows(text)
        if spans:
            kind = "number"
            shown_forms = [{"name": name, "says": says} for name, says in FORMS]
            for window in spans:
                sql = _HIT_BY_NUMBER.format(upper="<=" if window.closed else "<")
                rows = _fetch(db, sql, (window.low, window.high, PER_FORM), seen)
                groups += _grouped(label, window.form, rows, text)
        else:
            kind = "text"
            shown_forms = [{"name": "text", "says": "a case-blind substring, with _ read as a space"}]
            if text:
                needle = normal(text)
                rows = _fetch(db, _HIT_BY_TEXT, (needle, needle, PER_FORM), seen)
                groups += _grouped(label, "text", rows, text)
    finally:
        db.close()
    return Result(
        query=text,
        label=label,
        kind=kind,
        forms=shown_forms,
        groups=groups,
        total=sum(group.total for group in groups),
        elapsed_ms=round((time.perf_counter() - started) * 1000, 1),
        held=held,
    )


#: Where an older build's index is built when it is searched: one build at a
#: time, replaced by the next build searched and never kept per build. The
#: newest build keeps its own beside its export.
ON_DEMAND = paths.GENERATED_ROOT / "find"


def index_for(label: str, exported_root: Path, sections_root: Path, scratch: Path = ON_DEMAND) -> Path:
    """The folder holding ``label``'s search index: its export's own, else one built now in ``scratch``.

    Raises:
        FileNotFoundError: If the build was not exported.
    """
    kept = generated_files.place(exported_root / label / INDEX_FILE)
    if kept.is_file():
        return kept.parent
    exported = generated_files.place(exported_root / label)
    if not (exported / "repo").is_dir():
        raise FileNotFoundError(f"{label} has no export to search: `python -m idleonwikibot export --version {label}`.")
    folder = scratch / label
    index = folder / INDEX_FILE
    if index.is_file() and index.stat().st_mtime >= (exported / "repo").stat().st_mtime:
        return folder
    for other in (paths.listing(scratch) if scratch.is_dir() else []):
        (other / INDEX_FILE).unlink(missing_ok=True)
        if other.is_dir() and not any(other.iterdir()):
            other.rmdir()
    folder.mkdir(parents=True, exist_ok=True)
    build_index(label, sections_root / label, exported_root / label, index)
    return folder


@cache
def _repository(path: Path, stamp: float) -> Any:
    return json.loads(generated_files.read_bytes(path))


def row_of(directory: Path, repo: str, key: str) -> dict[str, Any]:
    """One exported row, flattened to ``path -> value``, for a hit to open.

    Raises:
        KeyError: If the repository has no such row.
        FileNotFoundError: If the build did not export that repository.
    """
    path = directory / "repo" / f"{repo}.json"
    found = generated_files.located(path)
    if found is None:
        raise FileNotFoundError(path)
    data = _repository(path, found.stat().st_mtime)
    row = data[key] if isinstance(data, dict) else data[int(key)]
    return dict(_flatten(row, ()))


def _flatten(value: Any, path: tuple[str, ...]) -> Iterator[tuple[str, Any]]:
    if isinstance(value, dict):
        for key, one in value.items():
            yield from _flatten(one, (*path, str(key)))
    elif isinstance(value, list):
        for index, one in enumerate(value):
            yield from _flatten(one, (*path, str(index)))
    else:
        yield "/".join(path), value


def as_json(result: Result) -> dict[str, Any]:
    """A result as plain data."""
    return asdict(result)
