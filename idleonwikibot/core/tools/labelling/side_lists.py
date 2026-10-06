"""The entries a labelled table adds to the hand-kept lists, written as text.

Three files under ``overrides/names/``: ``renamed.toml`` (a field's old and new
exported name), ``bonus_fields.toml`` (what a text field states) and
``item_routes.toml`` (what a repository's item ids mean). Each is a file a
person edits by hand, comments and order included, so an entry is inserted as
text into the place it belongs and nothing else in the file moves; reading and
re-serialising the TOML would drop every comment.

Names here are **exported** names, camelCase, as the files spell them.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass

#: A `[[field]]` or `[[route]]` entry's start.
BLOCK = re.compile(r"^\[\[(\w+)\]\]\s*$", re.MULTILINE)


@dataclass(frozen=True, slots=True)
class BonusEntry:
    """One `bonus_fields.toml` entry, every key it needs."""

    repository: str
    path: str
    verdict: str
    shape: str
    rows: int
    marked: int
    reason: str


@dataclass(frozen=True, slots=True)
class RouteEntry:
    """One `item_routes.toml` entry."""

    repository: str
    verdict: str
    fields: str
    sample: int
    reason: str


def add_field_renames(text: str, repository: str, renamed: dict[str, str]) -> str:
    """Record ``old = "new"`` under ``[fields.<repository>]``, chains folded.

    An earlier entry whose new name is now renamed again is pointed at the
    newest name, so a chain ``a -> b``, ``b -> c`` is written ``a -> c`` and
    ``b -> c``; an entry that would rename a name to itself is removed.
    """
    header = f"[fields.{repository}]"
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == header), None)
    if start is None:
        return _new_table(lines, header, renamed)
    end = start + 1
    while end < len(lines) and lines[end].strip() and not lines[end].startswith("["):
        end += 1
    held = [_pair(line) for line in lines[start + 1 : end]]
    table = {old: renamed.get(new, new) for old, new in held}
    table.update(renamed)
    body = [f'{old} = "{new}"' for old, new in table.items() if old != new]
    return "\n".join([*lines[: start + 1], *body, *lines[end:]]) + "\n"


def _pair(line: str) -> tuple[str, str]:
    key, _, value = line.partition("=")
    return key.strip(), json.loads(value.strip())


def _new_table(lines: list[str], header: str, renamed: dict[str, str]) -> str:
    """A new ``[fields.X]`` table, placed among the others in name order."""
    table = [header, *(f'{old} = "{new}"' for old, new in renamed.items()), ""]
    headers = [
        i for i, line in enumerate(lines) if line.startswith("[fields.") and line.strip() > header
    ]
    at = headers[0] if headers else len(lines)
    if not headers and lines and lines[-1].strip():
        table.insert(0, "")
        table.pop()
    return "\n".join([*lines[:at], *table, *lines[at:]]).rstrip("\n") + "\n"


def _blocks(text: str, kind: str) -> list[tuple[int, int]]:
    """The character span of each ``[[kind]]`` entry, to the next entry or the end."""
    starts = [match.start() for match in BLOCK.finditer(text)]
    spans = []
    for number, start in enumerate(starts):
        end = starts[number + 1] if number + 1 < len(starts) else len(text)
        if text.startswith(f"[[{kind}]]", start):
            spans.append((start, end))
    return spans


def _value(block: str, key: str) -> str | None:
    found = re.search(rf"^{key}\s*=\s*(.+)$", block, re.MULTILINE)
    return json.loads(found.group(1)) if found else None


def rename_bonus_paths(text: str, repository: str, renamed: dict[str, str]) -> str:
    """Point the repository's `bonus_fields.toml` entries at renamed fields.

    A path's first segment is the row's own field; a nested path keeps the rest.
    """
    for start, end in reversed(_blocks(text, "field")):
        block = text[start:end]
        if _value(block, "repository") != repository:
            continue
        path = _value(block, "path") or ""
        head, rest = _split_path(path)
        if head in renamed:
            new = f"{renamed[head]}{rest}"
            block = re.sub(r"^path\s*=.*$", f"path = {json.dumps(new)}", block, flags=re.MULTILINE)
            text = text[:start] + block + text[end:]
    return text


def _split_path(path: str) -> tuple[str, str]:
    """``bonuses[].x3`` -> (``bonuses``, ``[].x3``): the row's own field, and the rest."""
    found = re.match(r"(\w+)(.*)", path)
    return (found.group(1), found.group(2)) if found else (path, "")


def add_bonus_field(text: str, entry: BonusEntry) -> str:
    """Append one ``[[field]]`` entry, or replace the one for the same field."""
    lines = [
        "[[field]]",
        f"repository = {json.dumps(entry.repository)}",
        f"path = {json.dumps(entry.path)}",
        f"verdict = {json.dumps(entry.verdict)}",
        f"shape = {json.dumps(entry.shape)}",
        f"rows = {entry.rows}",
        f"marked = {entry.marked}",
        f"reason = {json.dumps(entry.reason, ensure_ascii=False)}",
    ]
    return _put(text, "field", ("repository", entry.repository), ("path", entry.path), lines)


def add_route(text: str, entry: RouteEntry) -> str:
    """Append one ``[[route]]`` entry, or replace the repository's existing one."""
    lines = [
        "[[route]]",
        f"repository = {json.dumps(entry.repository)}",
        f"verdict = {json.dumps(entry.verdict)}",
        f"fields = {json.dumps(entry.fields)}",
        f"sample = {entry.sample}",
        f"reason = {json.dumps(entry.reason, ensure_ascii=False)}",
    ]
    return _put(text, "route", ("repository", entry.repository), None, lines)


def rename_route_fields(text: str, repository: str, renamed: dict[str, str]) -> str:
    """Rename fields in the repository's ``[[route]]`` ``fields`` list."""
    for start, end in reversed(_blocks(text, "route")):
        block = text[start:end]
        if _value(block, "repository") != repository:
            continue
        names = [one.strip() for one in (_value(block, "fields") or "").split(",")]
        listed = ", ".join(renamed.get(one, one) for one in names)
        block = re.sub(r"^fields\s*=.*$", f"fields = {json.dumps(listed)}", block, flags=re.MULTILINE)
        text = text[:start] + block + text[end:]
    return text


def _put(
    text: str,
    kind: str,
    first: tuple[str, str],
    second: tuple[str, str] | None,
    lines: list[str],
) -> str:
    """Replace the entry matching ``first`` (and ``second``), or append a new one."""
    entry = "\n".join(lines) + "\n"
    for start, end in _blocks(text, kind):
        block = text[start:end]
        if _value(block, first[0]) != first[1]:
            continue
        if second is not None and _value(block, second[0]) != second[1]:
            continue
        trailing = block[len(block.rstrip("\n")) :]
        return text[:start] + entry.rstrip("\n") + (trailing or "\n") + text[end:]
    return text.rstrip("\n") + "\n\n" + entry


__all__ = [
    "BonusEntry",
    "RouteEntry",
    "add_bonus_field",
    "add_field_renames",
    "add_route",
    "rename_bonus_paths",
    "rename_route_fields",
]
