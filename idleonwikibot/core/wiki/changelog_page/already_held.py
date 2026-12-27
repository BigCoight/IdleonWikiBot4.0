"""Which rows of a table with none on the older build that build's code already held.

A table can be new to the changelog only because the newer build is the first it
could be read from. Each of its rows is judged by the older build's bundle: held
where the row's descriptions and name are written in it, new where one is not. A
row with no description of its own follows its table: held where most of the
table's descriptions are written there, or, for a table with too little text to
tell, where every data section the repository declares is named there.
"""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import replace

from idleonwikibot.core.diff.data import ExportDiff, RepoDiff
from idleonwikibot.core.extract.game_values import JsonLike
from idleonwikibot.core.wiki.changelog_page.held import rows_of
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.declared_sections import declared_sections
from idleonwikibot.repos._core.registry import all_repositories

#: A field holding a row's own name or a place's: a thing is named before the system that uses it exists.
_NAMES = frozenset({"name", "displayName", "internalName", "map", "world", "area"})
#: The shortest text taken for a description, in characters and in spaces.
_LENGTH, _SPACES = 18, 3
#: The descriptions looked for, and how many it takes to judge a table by them.
_SAMPLE, _ENOUGH = 60, 3


def _descriptions(value: JsonLike) -> Iterator[str]:
    if isinstance(value, str):
        said = spaced(value).strip().lower()
        if len(said) >= _LENGTH and said.count(" ") >= _SPACES:
            yield said
    elif isinstance(value, Mapping):
        for key, one in value.items():
            if key not in _NAMES:
                yield from _descriptions(one)
    elif isinstance(value, Sequence):
        for one in value:
            yield from _descriptions(one)


def _plain(bundle: bytes) -> bytes:
    return bundle.translate(bytes.maketrans(b"_", b" ")).lower()


def _written(said: Sequence[str], plain: bytes) -> bool:
    """Whether at least half of ``said`` is written in the build."""
    return sum(text.encode() in plain for text in said) * 2 >= len(said)


def _name(row: JsonLike) -> str:
    if not isinstance(row, Mapping):
        return ""
    said = row.get("name") or row.get("displayName")
    return spaced(said).strip().lower() if isinstance(said, str) else ""


def held_by(rows: Sequence[JsonLike], sections: Sequence[str], bundle: bytes) -> bool:
    """Whether ``bundle`` already held a table of these rows, read from these sections."""
    texts = list(dict.fromkeys((text for row in rows for text in _descriptions(row)), True))[:_SAMPLE]
    if len(texts) >= _ENOUGH:
        return _written(texts, _plain(bundle))
    return bool(sections) and all(re.search(rb"\b" + re.escape(one.encode()) + rb"\b", bundle) for one in sections)


def held_rows(rows: Sequence[JsonLike], sections: Sequence[str], bundle: bytes) -> list[bool]:
    """For each row, whether ``bundle`` already held it.

    Names count against a row only where the build writes most of the table's
    names: a name the bot composes is written in no build.
    """
    plain = _plain(bundle)
    table = held_by(rows, sections, bundle)
    names = [name for row in rows if (name := _name(row))]
    telling = bool(names) and _written(names, plain)
    found: list[bool] = []
    for row in rows:
        said = list(dict.fromkeys(_descriptions(row), True))
        named = not (telling and (name := _name(row))) or name.encode() in plain
        found.append(named and (_written(said, plain) if said else table))
    return found


def _sections() -> dict[str, list[str]]:
    return {
        repo.__name__: sorted({*repo.sections, *(name for name, _ in declared_sections(repo))} - {""})
        for repo in all_repositories()
    }


def already_held(diff: ExportDiff, rows_before: dict[str, int], bundle: bytes) -> dict[str, list[str]]:
    """By repository of ``diff`` with no rows on the older build, the added rows that build held."""
    sections = _sections()
    found: dict[str, list[str]] = {}
    for one in diff.repos:
        if rows_before.get(one.name) or not one.added:
            continue
        keys = [key for key in one.added if key in one.rows]
        said = held_rows(rows_of(one, keys), sections.get(one.name, []), bundle)
        if held := [key for key, was in zip(keys, said, strict=True) if was]:
            found[one.name] = held
    return dict(sorted(found.items()))


def without_held(diff: ExportDiff, existed: Mapping[str, Sequence[str]]) -> tuple[ExportDiff, list[str]]:
    """``diff`` without the rows the older build held, and the tables that leaves with nothing."""
    repos: list[RepoDiff] = []
    emptied: list[str] = []
    for repo in diff.repos:
        if not (keys := set(existed.get(repo.name, ()))):
            repos.append(repo)
            continue
        left = replace(repo, added=[key for key in repo.added if key not in keys])
        repos.append(left)
        if not (left.added or left.changed or left.removed):
            emptied.append(repo.name)
    return ExportDiff(diff.old_version, diff.new_version, repos), emptied
