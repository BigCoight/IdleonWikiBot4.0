"""Game data that changed between two builds while no repository reading it changed its export.

A patch that adds a value to an entry a repository reads, where the repository's rows stay
the same, is data the bot does not publish: the export, the changelog and a send's dry run
all say "unchanged". This lists each such entry.

**An entry is a section's first level**: a list's position or a mapping's key, named by
``overrides/names/section_indexes/`` where it has a name (``Research[52] MenagerieMissionTexts``).

**Its readers are the repositories that ask for it by name** (``section_indexes``), and where
nobody names it, every repository that reads the section. Only sections some repository reads
are compared: a section nobody reads is the "Not yet read" list's, and the code facts
(``_customblocks``) are the update report's changed facts.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Collection, Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.coverage.column_reads import ColumnReads
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.overrides.sections import (
    named_by,
    named_in,
    section_index_names,
)
from idleonwikibot.repos._core.version import Version

#: The part's file, in the build's changelog folder.
PART = "changed_unread.md"


@dataclass(frozen=True, slots=True)
class ChangedEntry:
    """One entry whose raw value differs between two builds."""

    section: str
    #: The position or key.
    entry: str
    #: Its ``section_indexes`` name, or empty.
    name: str
    #: The repositories reading it, by class name.
    readers: list[str]

    @property
    def spelling(self) -> str:
        named = f" {self.name}" if self.name else ""
        return f"{self.section}[{self.entry}]{named}"


def _entries(value: Json) -> dict[str, str]:
    """A section's first level, each entry as canonical JSON."""
    if isinstance(value, list):
        return {str(at): json.dumps(one, sort_keys=True) for at, one in enumerate(value)}
    if isinstance(value, dict):
        return {str(key): json.dumps(one, sort_keys=True) for key, one in value.items()}
    return {"": json.dumps(value, sort_keys=True)}


def _value(version: Version, section: str) -> Json | None:
    try:
        return value_of(version, Shipped, section).values
    except (SectionNotFound, FileNotFoundError):
        return None


def entry_readers(
    repository_modules: Mapping[str, Collection[str]], section_readers: Callable[[str], Iterable[str]]
) -> Callable[[str, str], list[str]]:
    """Who reads one entry: the repositories naming it, else every repository reading its section.

    Args:
        repository_modules: Each module's repository class names.
        section_readers: The repositories that read a section at all.
    """

    def readers(section: str, entry: str) -> list[str]:
        if entry.isdigit() and named_in(section):
            named = {repo for module in named_by(section, int(entry)) for repo in repository_modules.get(module, ())}
            if named:
                return sorted(named)
        return sorted(section_readers(section))

    return readers


def _in_order(entry: str) -> tuple[int, str]:
    """Positions by number, then keys."""
    return len(entry), entry


def changed_entries(
    old: Version, new: Version, sections: Iterable[str], readers: Callable[[str, str], list[str]]
) -> list[ChangedEntry]:
    """Every entry of ``sections`` held by both builds whose raw value differs, with its readers."""
    names = {(one.section, str(one.index)): one.name for one in section_index_names()}
    found: list[ChangedEntry] = []
    for section in sorted(sections):
        before, after = _value(old, section), _value(new, section)
        if before is None or after is None:
            continue
        was, now = _entries(before), _entries(after)
        for entry in sorted(was.keys() & now.keys(), key=_in_order):
            if was[entry] != now[entry]:
                found.append(ChangedEntry(section, entry, names.get((section, entry), ""), readers(section, entry)))
    return found


def between(previous: str | None, version: Version, reads: ColumnReads) -> dict[str, list[str]]:
    """The changed entries of every section a repository read on ``version``, against ``previous``:
    each by its spelling, to its readers."""
    from idleonwikibot.repos._core.registry import all_repositories

    if previous is None:
        return {}
    modules: dict[str, list[str]] = {}
    for repo in all_repositories():
        modules.setdefault(repo.__module__, []).append(repo.__name__)
    readers = entry_readers(modules, reads.readers)
    sections = reads.sections() - {FACTS_SECTION}
    found = changed_entries(Version(previous, version.sections_root), version, sections, readers)
    return {one.spelling: one.readers for one in found}


def unread(entries: Mapping[str, list[str]], changed_repositories: Collection[str]) -> dict[str, list[str]]:
    """The entries, by spelling, no reader of which changed its export."""
    changed = set(changed_repositories)
    return {entry: readers for entry, readers in entries.items() if not changed & set(readers)}


def part_markdown(label: str, previous: str | None, entries: Mapping[str, list[str]]) -> str:
    """The changelog's part listing the changed but unread entries."""
    lines = [f"# Changed but unread: {previous} -> {label}", "",
             f"{len(entries)} entries changed while no repository reading them changed its export.", ""]
    lines += [f"- `{entry}`: read by {', '.join(readers) or 'no repository'}" for entry, readers in entries.items()]
    return "\n".join(lines) + "\n"


def write_part(label: str, previous: str | None, entries: Mapping[str, list[str]], exported_root: Path) -> Path:
    """Write the part beside the changelog's pages."""
    path = exported_root / label / "changelog" / PART
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(part_markdown(label, previous, entries), encoding="utf-8", newline="\n")
    return path
