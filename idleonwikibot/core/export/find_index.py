"""The search index of one build: every literal the game keeps, found by value.

``find.sqlite`` sits beside ``sources.json`` in a build's export directory. It
lists, for the build:

* **section cells**: every number and string of every extracted section;
* **repository rows**: every number and string of every exported repository;
* **rule and handler literals**: every number and string literal of the
  rendered rules (``logic/_rules.json``) and handlers (``logic/_handlers.json``),
  by line.

A hit is one ``(kind, owner, path)``; ``num`` and ``txt`` map a value to its
hits. Numbers are stored as they are, never in a displayed form: the forms a
displayed number can take are worked out from the query (:mod:`core.app.find`),
so a new rule needs no rebuild.

Strings are stored lower-cased with ``_`` read as a space, because the game
writes item names as ``Spiritlord_Horn_Chain``. Booleans, nulls and empty
strings are not indexed, and a string over :data:`LONGEST` characters is cut.

The sections and the logic files are optional: a build exported without them
indexes what it has, and ``meta`` says what it held.
"""

from __future__ import annotations

import json
import os
import re
import sqlite3
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.fingerprint import code_digest, digest_bytes, digest_text

#: The index file's name, in a build's export directory.
INDEX_FILE = "find.sqlite"

#: What went into an index: how many of each, by name, and whether the logic files were there.
type Summary = dict[str, str | int | bool]

#: The index's own record of what it was made from.
MADE_FROM = "made_from"

#: A string past this length is cut; the beginning is what a search names.
LONGEST = 300

#: A hit's shown value past this length is cut.
SHOWN = 160

SECTION, REPO, RULE, HANDLER = "section", "repo", "rule", "handler"

#: Where the rule and handler records are, under a build's export directory.
RULES_FILE = Path("logic") / "_rules.json"
HANDLERS_FILE = Path("logic") / "_handlers.json"

_SCHEMA = """
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE hit (
    id INTEGER PRIMARY KEY, kind TEXT, owner TEXT, path TEXT, shown TEXT, line TEXT);
CREATE TABLE num (value REAL, hit INTEGER);
CREATE TABLE txt (value TEXT, hit INTEGER);
CREATE TABLE repo (name TEXT PRIMARY KEY, rows INTEGER);
"""

_STRING = re.compile(r"""("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')""")
_NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?(?:[eE][+-]?\d+)?")


def normal(text: str) -> str:
    """A string as it is indexed and searched: lower case, ``_`` as a space."""
    return text.replace("_", " ").lower()[:LONGEST]


def _cells(value: Any, path: tuple[str, ...]) -> Iterator[tuple[tuple[str, ...], int | float | str]]:
    """Every indexable leaf of a JSON value, with the keys that lead to it."""
    if isinstance(value, bool) or value is None:
        return
    if isinstance(value, dict):
        for key, one in value.items():
            yield from _cells(one, (*path, str(key)))
    elif isinstance(value, list):
        for index, one in enumerate(value):
            yield from _cells(one, (*path, str(index)))
    elif isinstance(value, str):
        if value:
            yield path, value
    else:
        yield path, value


class _Writer:
    """Adds hits and their values to one open database."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self.db = db
        self.next = 1

    def add(
        self, kind: str, owner: str, path: str, value: int | float | str, line: str | None = None
    ) -> None:
        shown = str(value)[:SHOWN]
        self.db.execute(
            "INSERT INTO hit VALUES (?,?,?,?,?,?)",
            (self.next, kind, owner, path, shown, line),
        )
        if isinstance(value, str):
            self.db.execute("INSERT INTO txt VALUES (?,?)", (normal(value), self.next))
            number = _as_number(value)
            if number is not None:
                self.db.execute("INSERT INTO num VALUES (?,?)", (number, self.next))
        else:
            self.db.execute("INSERT INTO num VALUES (?,?)", (float(value), self.next))
        self.next += 1

    def tree(self, kind: str, owner: str, data: Any) -> None:
        for path, value in _cells(data, ()):
            self.add(kind, owner, "/".join(path), value)


def _as_number(text: str) -> float | None:
    """A string that is a number, as the game writes them (``"54"``, ``"12%"``)."""
    try:
        return float(text.strip().removesuffix("%"))
    except ValueError:
        return None


def _literals(formula: str) -> Iterator[tuple[int, str, int | float | str]]:
    """``(line, text of the line, literal)`` for every literal of a formula."""
    for number, line in enumerate(formula.splitlines(), start=1):
        text = line.strip()
        for quoted in _STRING.findall(line):
            if len(quoted) > 2:
                yield number, text, quoted[1:-1]
        for found in _NUMBER.findall(_STRING.sub('""', line)):
            yield number, text, float(found)


def _logic(writer: _Writer, path: Path, kind: str) -> bool:
    if not generated_files.exists(path):
        return False
    records = json.loads(generated_files.read_bytes(path))
    for name, record in records.items():
        formula = record if isinstance(record, str) else record.get("formula", "")
        for number, text, literal in _literals(formula):
            writer.add(kind, name, f"L{number}", literal, text[:SHOWN * 2])
    return True


def _repository_files(root: Path) -> Iterator[tuple[str, Path]]:
    """``(Category/Name, file)``: the name the data browser lists a repository by."""
    base = root / "repo"
    for path in generated_files.json_files(base, recursive=True):
        yield path.relative_to(base).with_suffix("").as_posix(), path


def _digest(label: str, sections: Path | None, exported: Path) -> str:
    """The digest of everything an index is made from."""
    files = [] if sections is None else [(one.name, one) for one in generated_files.json_files(sections) if not one.stem.startswith("_")]
    files += _repository_files(exported)
    files += [(name.name, exported / name) for name in (RULES_FILE, HANDLERS_FILE) if generated_files.exists(exported / name)]
    lines = (f"{name}={digest_bytes(generated_files.read_bytes(path))}" for name, path in files)
    return digest_text(code_digest(only=("core/export/find_index.py",)), label, str(sections is None), *lines)


def _standing(target: Path, made_from: str) -> Summary | None:
    """What went into the index at ``target``, where it was made from the same files; None where it is made again."""
    if not target.is_file():
        return None
    db = sqlite3.connect(target)
    try:
        held: Summary = {key: json.loads(value) for key, value in db.execute("SELECT key, value FROM meta")}
    except sqlite3.DatabaseError:
        return None
    finally:
        db.close()
    if held.pop(MADE_FROM, None) != made_from:
        return None
    # An index is stale by its age against the logic files, which are written again with what they held.
    os.utime(target)
    return held


def build_index(label: str, sections: Path | None, exported: Path, target: Path | None = None) -> Summary:
    """Write ``find.sqlite`` for one build.

    Args:
        label: The build's label.
        sections: The build's extracted sections directory, or None when it
            has none; its cells are then not indexed.
        exported: The build's export directory, written to.
        target: The file to write instead of ``exported``'s own.

    Returns:
        What went in: ``{"sections": n, "repositories": n, "rules": bool,
        "handlers": bool, "hits": n}``.
    """
    target = target or exported / INDEX_FILE
    made_from = _digest(label, sections, exported)
    standing = _standing(target, made_from)
    if standing is not None:
        return standing
    partial = target.with_suffix(".building")
    partial.unlink(missing_ok=True)
    db = sqlite3.connect(partial)
    db.executescript(_SCHEMA)
    writer = _Writer(db)

    held = 0
    if sections is not None:
        for path in generated_files.json_files(sections):
            if path.stem.startswith("_"):
                continue
            writer.tree(SECTION, path.stem, generated_files.read_json(path))
            held += 1

    repositories = 0
    for name, path in _repository_files(exported):
        data = json.loads(generated_files.read_bytes(path))
        writer.tree(REPO, name, data)
        db.execute("INSERT OR REPLACE INTO repo VALUES (?,?)", (path.stem, len(data)))
        repositories += 1

    rules = _logic(writer, exported / RULES_FILE, RULE)
    handlers = _logic(writer, exported / HANDLERS_FILE, HANDLER)

    db.execute("CREATE INDEX num_value ON num (value)")
    db.execute("CREATE INDEX txt_value ON txt (value)")
    summary: Summary = {
        "label": label,
        "sections": held,
        "repositories": repositories,
        "rules": rules,
        "handlers": handlers,
        "hits": writer.next - 1,
    }
    db.executemany("INSERT INTO meta VALUES (?,?)", [(k, json.dumps(v)) for k, v in {**summary, MADE_FROM: made_from}.items()])
    db.commit()
    db.close()
    partial.replace(target)
    return summary


def stale(exported: Path) -> bool:
    """Whether the index is missing, or older than a logic file it indexes."""
    target = exported / INDEX_FILE
    if not target.is_file():
        return True
    made = target.stat().st_mtime
    return any(
        (exported / name).is_file() and (exported / name).stat().st_mtime > made
        for name in (RULES_FILE, HANDLERS_FILE)
    )
