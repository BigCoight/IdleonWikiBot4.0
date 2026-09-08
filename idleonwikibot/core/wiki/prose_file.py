"""Writing down the prose the wiki has now, exactly as the wiki has it.

This is the file `wiki_pages.toml` is not: that one is hand-maintained and holds
a cache somebody scraped once, and this one is written by a run against the live
wiki. **The two are kept apart on purpose.** Reporting how far the cached copy
has
drifted needs both sides to still exist, and a scrape that overwrote the older
copy could say what changed once and never again.

**Nothing here decides what a page should say.** It records what a page does
say, and every value it writes is the wiki's own bytes.

**The round trip is checked before the file is kept.** What is rendered is read
back with the same reader that will read it in earnest, and a value that does
not come back identical stops the run. That check exists because of a specific
failure: the last scrape called ``str.strip("$$NEWLINE$$")``, which takes its
argument as a *set of characters*, so every value beginning with ``$``, ``N``,
``E``, ``W``, ``L`` or ``I`` lost its first letter and nobody found out until 37
of them had to be repaired by hand.
"""

from __future__ import annotations

import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

#: Characters TOML will not take raw inside a basic string, beyond the ones
#: with a short escape of their own.
CONTROL = frozenset(chr(one) for one in [*range(0x20), 0x7F]) - {"\t"}

HEADER = """\
# What the wiki says about a thing, read off the wiki itself.
#
# The game ships an NPC's dialogue and a monster's health. It does not ship the
# sentence saying where the NPC stands or how a boss is summoned. That prose was
# written by people on the wiki, and this file is what those pages said when it
# was last read.
#
# **This file is the only source of a note.** `wiki_pages.toml` still holds the
# cache 3.0 scraped years ago, and nothing reads its notes: the only prose an
# older copy can supply is prose the wiki no longer has, which is somebody's
# deletion and not a gap to fill in. It is kept for what it is still the source
# of -- the page titles and the equipment sets -- and so that a run can still
# say what changed since.
#
# ## What is here
#
#   [[npc]]    name    the NPC, as `NpcRepo` keys it
#   [[item]]   name    the item, by the game's own name and not its display
#                      name -- two items have shared a display name
#   [[enemy]]  name    the monster, by the game's own name, for the same reason
#
#              notes   the paragraph under the infobox, as the page writes it.
#                      **Absent only where the page's infobox has no `notes`
#                      parameter at all**; an empty one is written as `""`,
#                      because the wiki's own pages overwhelmingly carry the
#                      parameter and leave it blank -- 1,674 of the 1,755 item
#                      pages read do -- and a page that never had one is a
#                      different claim from a page that has one and says
#                      nothing.
#              quests  one row per quest the page writes a note for. NPCs only.
#
# **A row's presence means the page was read.** A page that does not exist on
# the wiki yet gets no row at all, so nothing here claims to have read one.
#
# A quest **absent** from `quests` and a quest present with an empty `notes` are
# different answers, and the page renders them differently: absent writes a
# single space, present-and-empty writes nothing. Absent means nobody wrote a
# note; empty means somebody looked and there was nothing to say. A live page
# that carries a single space says the first, and it is recorded as an absence.
#
# ## What a new entry needs
#
# Nothing typed by hand. This file is a record of what the wiki said, so an
# entry that was not read off a page does not belong in it -- put it in
# `wiki_pages.toml`, which is where a person's own claim goes.
#
# Every value written here is read back and compared before the file is kept, so
# no value can lose its first character the way the last scrape's did.
#
# WRITTEN BY CODE: yes, by `wiki-prose`, which rewrites the whole file.
"""


class NotRoundTripped(ValueError):
    """A rendered value did not read back as itself."""


@dataclass(frozen=True, slots=True)
class Entry:
    """One thing's prose, as one page said it."""

    #: What the section is keyed by. Never the page title.
    key: str
    #: The paragraph, or None where the page has none.
    notes: str | None = None
    #: Quest title to its note, holding only the quests the page writes one for.
    quests: dict[str, str] = field(default_factory=dict)


def recorded(note: str | None) -> bool:
    """Whether a note a page holds for one quest gets a row of its own.

    Three of the four answers a page can give mean *nobody has written one*, and
    this file spells that as a row that is not there:

    ==========================  =========================================
    what the page's row says    what it means
    ==========================  =========================================
    no ``notes`` parameter      nobody wrote one -- no row
    a single space              nobody wrote one -- no row
    nothing at all              somebody looked and had nothing to say
    anything else               what somebody wrote
    ==========================  =========================================

    The third is a row with an empty note, and it is not the same claim as the
    first two. Folding them together would say every unwritten note had been
    checked.
    """
    return note is not None and (note == "" or bool(note.strip()))


def render(sections: Mapping[str, Sequence[Entry]]) -> str:
    """The whole file, header and all.

    Args:
        sections: Entries by section name, each already in the order they
            should appear. The order is the caller's: a section resorted here
            would make every run's diff a reshuffle.
    """
    out = [HEADER]
    for name, entries in sections.items():
        for entry in entries:
            out.append(_entry(name, entry))
    return "".join(out)


def _entry(section: str, entry: Entry) -> str:
    lines = [f"\n[[{section}]]\n", f"name = {_string(entry.key)}\n"]
    if entry.notes is not None:
        lines.append(f"notes = {_string(entry.notes)}\n")
    if entry.quests:
        lines.append("quests = [\n")
        for name, note in entry.quests.items():
            lines.append(f"  {{ name = {_string(name)}, notes = {_line(note)} }},\n")
        lines.append("]\n")
    return "".join(lines)


def _string(value: str) -> str:
    """A TOML string holding this value exactly.

    A value with newlines in it is written as a multi-line string, because a
    paragraph is what a person reading this file has come to read. One that
    *begins* with a newline is not: TOML drops the newline immediately after the
    opening delimiter, which would take the value's first character with it.
    """
    if "\n" in value and not value.startswith("\n"):
        return '"""\n' + _escaped(value, keep_newlines=True) + '"""'
    return _line(value)


def _line(value: str) -> str:
    """A TOML basic string on one line."""
    return '"' + _escaped(value, keep_newlines=False) + '"'


def _escaped(value: str, *, keep_newlines: bool) -> str:
    """The value with everything TOML would misread escaped, and nothing else.

    Every quote is escaped even inside a multi-line string, where TOML would
    take one or two of them raw: three in a row would close the string, and
    counting how many are safe is a rule that is wrong once.
    """
    short = {"\\": "\\\\", '"': '\\"', "\r": "\\r", "\b": "\\b", "\f": "\\f"}
    out: list[str] = []
    for character in value:
        if character == "\n":
            out.append("\n" if keep_newlines else "\\n")
        elif character == "\t":
            out.append("\t" if keep_newlines else "\\t")
        elif character in short:
            out.append(short[character])
        elif character in CONTROL:
            out.append(f"\\u{ord(character):04X}")
        else:
            out.append(character)
    return "".join(out)


def write(path: Path, sections: Mapping[str, Sequence[Entry]]) -> Path:
    """Render the file and keep it, once it has been proved to read back.

    Raises:
        NotRoundTripped: If any value does not come back identical. The file is
            not written: a scrape that has damaged what it read is worse than
            no scrape, because the damage looks like an edit somebody made.
    """
    text = render(sections)
    _check(text, sections)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _check(text: str, sections: Mapping[str, Sequence[Entry]]) -> None:
    """Read the rendered file back and compare it with what it meant to say."""
    read: dict[str, Any] = tomllib.loads(text)
    for name, entries in sections.items():
        rows = read.get(name, [])
        if len(rows) != len(entries):
            raise NotRoundTripped(
                f"{name}: wrote {len(entries)} entries and read back {len(rows)}"
            )
        for entry, row in zip(entries, rows, strict=True):
            _check_entry(name, entry, row)


def _check_entry(section: str, entry: Entry, row: dict[str, Any]) -> None:
    _same(f"{section} name", entry.key, row.get("name"))
    # `None` and `""` are two claims and the file spells them differently, so
    # the check reads the key's presence rather than its value's truth.
    _same(
        f"{section} {entry.key} notes",
        entry.notes,
        row.get("notes"),
    )
    written = {str(one["name"]): str(one["notes"]) for one in row.get("quests", [])}
    if list(written) != list(entry.quests):
        raise NotRoundTripped(
            f"{section} {entry.key}: quest names read back as {list(written)}"
        )
    for quest, note in entry.quests.items():
        _same(f"{section} {entry.key} quest {quest}", note, written[quest])


def _same(what: str, meant: object, read: object) -> None:
    if meant != read:
        raise NotRoundTripped(f"{what}: wrote {meant!r} and read back {read!r}")
