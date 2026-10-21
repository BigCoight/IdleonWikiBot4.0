"""Claims the bot holds about the game, checked against a build on every update.

A repository reads a ragged section's entry by name (``section_index``); the entry's
``first`` in ``overrides/names/section_indexes/`` says what its first element is.
A build that moves the entry contradicts it here, before a table publishes another
list's values.
"""

from __future__ import annotations

import importlib
from typing import Any

from idleonwikibot.core.tools.checks.constants_scan import declared
from idleonwikibot.core.wiki.source import Source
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


def _load(path: str) -> Any:
    module, _, name = path.partition(":")
    return getattr(importlib.import_module(module), name)


def sentinel_claims(version: Version) -> list[str]:
    """Each repository field that holds a value at or beyond a typed threshold that is not one of
    the sentinels recorded for it (``repo``, ``field`` and ``sentinels`` in ``constants.toml``).

    The threshold is the constant itself: a "no limit" max level is any value from it up, and the
    claim is that the build writes only the recorded sentinels there. A real value that crosses
    the threshold in a later build is reported instead of being drawn as "no limit".
    """
    out: list[str] = []
    source = Source.for_version(version)
    for key, entry in declared().items():
        if "sentinels" not in entry:
            continue
        threshold: Any = _load(key)
        allowed = {float(one) for one in entry["sentinels"]}
        repo: Any = _load(str(entry["repo"]))
        for row in source.repo(repo).as_list:
            value = getattr(row, str(entry["field"]), None)
            if value is None:
                continue
            if float(value) >= float(threshold) and float(value) not in allowed:
                out.append(f"{key}: {entry['repo']}.{entry['field']} holds {value}, "
                           f"not one of the recorded sentinels {sorted(allowed)}")
                break
    return out


def claims(version: Version) -> list[str]:
    """Every claim a build contradicts, each with where it is recorded."""
    return index_claims(version) + sentinel_claims(version)
