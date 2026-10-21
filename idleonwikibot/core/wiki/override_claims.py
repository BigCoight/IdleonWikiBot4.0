"""Claims the bot holds about the game, checked against a build on every update.

A repository reads a ragged section's entry by name (``section_index``); the entry's
``first`` in ``overrides/names/section_indexes/`` says what its first element is.
A build that moves the entry contradicts it here, before a table publishes another
list's values.
"""

from __future__ import annotations

from idleonwikibot.repos.overrides import section_index_names
from idleonwikibot.repos.version import Version


def index_claims(version: Version) -> list[str]:
    """Each entry a repository reads by name that this build no longer holds as recorded."""
    out: list[str] = []
    for one in section_index_names():
        if one.first is None or not version.has_section(one.section):
            continue
        section = version.section(one.section)
        where = f"{one.section}[{one.index}] ({one.name})"
        if len(section) <= one.index:
            out.append(f"{where}: the section has {len(section)} entries")
            continue
        entry = section[one.index]
        held = entry[0] if isinstance(entry, list) and entry else None
        if held != one.first:
            out.append(f"{where}: starts with {held!r}, recorded as {one.first!r}")
    return out


def claims(version: Version) -> list[str]:
    """Every claim a build contradicts, each with where it is recorded."""
    return index_claims(version)
