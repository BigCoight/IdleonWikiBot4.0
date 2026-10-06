"""A notes page's calls, read as ``Module:Notes`` reads them, and the audit of a subject's notes.

A notes page (``Data:X Notes``) is one template call per note, which editors
type: ``{{TableNote|<table>|<row>|<column>=<text>}}``. The page's text is the
storage; `note_calls` reads it by the rules ``Module:Notes`` keeps, so what the
bot checks is what the wiki draws:

- ``[[...]]`` and ``{{...}}`` inside an argument are kept whole;
- arguments are trimmed, as MediaWiki trims named ones;
- text inside ``<!-- -->``, ``<pre>`` or ``<nowiki>`` is not read;
- a call that does not close before the next call to the same template is not
  read, and is reported with the line it starts on.

**The audit holds the notes rule**: a table stands with its notes page emptied
of game facts. A note filling a declared column the data leaves empty for its
row is a value only the notes page holds, and is refused: the fact belongs in
the data. A note in a column the table declares the editors' (`Note`), its
``note``, ``row`` or ``raw`` line, or a note replacing a value the data draws,
is the editors' own.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

#: What a note may set besides a column: the line under the row, the row's own
#: attributes, a row drawn before it.
OWN_FIELDS = frozenset({"note", "row", "raw"})


@dataclass(frozen=True)
class NoteCall:
    """One call: its positional arguments, its named ones, and its line."""

    args: tuple[str, ...]
    named: dict[str, str] = field(default_factory=dict)
    line: int = 0


def _blank(match: re.Match[str]) -> str:
    return re.sub(r"[^\n]", " ", match.group(0))


def _split(body: str) -> list[str]:
    """A call's body split at the ``|`` not inside ``[[ ]]`` or ``{{ }}``."""
    parts, start, links, templates, at = [], 0, 0, 0, 0
    while at < len(body):
        two = body[at:at + 2]
        if two == "{{":
            templates, at = templates + 1, at + 2
        elif two == "}}" and templates:
            templates, at = templates - 1, at + 2
        elif two == "[[":
            links, at = links + 1, at + 2
        elif two == "]]" and links:
            links, at = links - 1, at + 2
        elif body[at] == "|" and not links and not templates:
            parts.append(body[start:at])
            start = at = at + 1
        else:
            at += 1
    parts.append(body[start:])
    return parts


def _closing(text: str, start: int) -> int | None:
    depth, at = 0, start
    while at < len(text):
        two = text[at:at + 2]
        if two == "{{":
            depth, at = depth + 1, at + 2
        elif two == "}}":
            if depth == 0:
                return at
            depth, at = depth - 1, at + 2
        else:
            at += 1
    return None


def note_calls(text: str, template: str = "TableNote") -> tuple[list[NoteCall], list[str]]:
    """Every call to ``template`` on a page, in order, and a line for each unreadable one."""
    text = re.sub(r"<!--.*?-->", _blank, text, flags=re.S)
    text = re.sub(r"<pre[^>]*>.*?</pre>", _blank, text, flags=re.S | re.I)
    text = re.sub(r"<nowiki>.*?</nowiki>", _blank, text, flags=re.S | re.I)
    first = template[0]
    # Either case of the first letter, and a space or an underscore between words.
    rest = "".join("[ _]" if one in " _" else re.escape(one) for one in template[1:])
    pattern = re.compile(r"\{\{\s*[" + first.upper() + first.lower() + "]" + rest + r"\s*([|}])")
    calls: list[NoteCall] = []
    problems: list[str] = []
    at = 0
    while found := pattern.search(text, at):
        line = text.count("\n", 0, found.start()) + 1
        if found.group(1) == "}":
            at = found.end()
            continue
        stop = _closing(text, found.end())
        following = pattern.search(text, found.end())
        if stop is None or (following and following.start() < stop):
            problems.append(f"line {line}: a {template} call has no closing braces")
            at = found.end()
            continue
        positional: list[str] = []
        named: dict[str, str] = {}
        for part in _split(text[found.end():stop]):
            key = re.match(r"^\s*([^=|\[\]{}]*?)\s*=(.*)$", part, re.S)
            if key and key.group(1):
                named[key.group(1)] = key.group(2).strip()
            else:
                positional.append(part.strip())
        calls.append(NoteCall(tuple(positional), named, line))
        at = stop + 2
    return calls, problems


def audit(tables: Mapping[str, Mapping[str, Any]], calls: Sequence[NoteCall], page: str) -> list[str]:
    """The notes that fill a value the data leaves empty, or name no row or column.

    Args:
        tables: Each declared table by its name, as its data page declares it
            (``columns`` and ``rows``), whose notes are on this page.
        calls: The page's ``TableNote`` calls.
        page: The page's title, for the messages.
    """
    found: list[str] = []
    for call in calls:
        if len(call.args) < 2 or call.args[0] not in tables:
            continue
        name, key = call.args[0], call.args[1]
        if key.startswith("before "):
            continue
        declared = tables[name]
        row = next((one for one in declared["rows"] if str(one.get(declared["key"])) == key), None)
        if row is None:
            found.append(f"{page} line {call.line}: {name}|{key} matches no row")
            continue
        # A data-only table's columns are its module's: its notes are checked by row.
        if "columns" not in declared:
            continue
        columns = {one.get("id"): one for one in declared.get("columns", []) if one.get("id")}
        for column, text in call.named.items():
            if column in OWN_FIELDS or not text:
                continue
            if column not in columns:
                found.append(f"{page} line {call.line}: {name}|{key} sets {column}, which the table does not declare")
            elif columns[column]["kind"] != "note" and _empty(row, columns[column]):
                found.append(f"{page} line {call.line}: {name}|{key} fills {column}, which the data leaves "
                             f"empty; the value belongs in the data")
    return found


def _empty(row: Mapping[str, Any], column: Mapping[str, Any]) -> bool:
    """Whether a row has nothing for a column: every field the column reads is empty."""
    names = [column["field"]] if column.get("field") else []
    names += [value["field"] for value in column.values()
              if isinstance(value, Mapping) and isinstance(value.get("field"), str)]
    if not names:
        return False
    return all(row.get(one) in (None, "", [], {}) for one in names)


__all__ = ["NoteCall", "OWN_FIELDS", "audit", "note_calls"]
