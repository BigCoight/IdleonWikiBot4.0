"""Which tables with no rows on the older build that build's code already held.

A table can be new to the changelog only because the newer build is the first it
could be read from. The older build's bundle says which: the descriptions of the
rows are written in it, or, for a table with too little text to tell, every data
section the repository declares is named in it. Anything else counts as new.
"""

from __future__ import annotations

import re
from collections.abc import Iterator, Mapping, Sequence

from idleonwikibot.core.diff.data import ExportDiff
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


def held_by(rows: Sequence[JsonLike], sections: Sequence[str], bundle: bytes) -> bool:
    """Whether ``bundle`` already held a table of these rows, read from these sections."""
    texts = list(dict.fromkeys((text for row in rows for text in _descriptions(row)), True))[:_SAMPLE]
    if len(texts) >= _ENOUGH:
        plain = bundle.translate(bytes.maketrans(b"_", b" ")).lower()
        return sum(text.encode() in plain for text in texts) * 2 >= len(texts)
    return bool(sections) and all(re.search(rb"\b" + re.escape(one.encode()) + rb"\b", bundle) for one in sections)


def _sections() -> dict[str, list[str]]:
    return {
        repo.__name__: sorted({*repo.sections, *(name for name, _ in declared_sections(repo))} - {""})
        for repo in all_repositories()
    }


def already_held(diff: ExportDiff, rows_before: dict[str, int], bundle: bytes) -> list[str]:
    """The repositories of ``diff`` with no rows on the older build whose data that build held."""
    sections = _sections()
    return sorted(
        one.name
        for one in diff.repos
        if not rows_before.get(one.name)
        and one.added
        and held_by(rows_of(one, one.added), sections.get(one.name, []), bundle)
    )
