"""What a section's data says about each of its columns.

For every column: its values and their counts, a type suggestion **with the
evidence for it**, the repositories whose keys its values are, and the game's
handlers that read it. Every figure is counted from the section, never assumed.

**A suggestion is evidence, not a decision.** Where the values do not settle a
type -- every row holds ``1``, or most are numbers and three are words -- the
suggestion names no type and says why, which is the case for marking the
column ``asked``.

**Links are suggested only from repositories keyed by names.** A column of small
integers is 100% keys of every repository keyed by position -- `EvolvingBundles`
column 0 matches `TalentRepo` on 1.22 -- so a number-keyed repository is listed
with its share and never suggested.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.logic.handlers import load_handlers
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.tools.labelling.shapes import Shape, address

#: How many distinct values a column shows under its header.
VALUES_SHOWN = 12

#: The least share of a column's values that must be keys of a repository for
#: the link to be listed at all.
LINK_SHARE = 0.5

#: How many repositories a column lists as possible links.
LINKS_SHOWN = 4

#: Where the game substitutes a computed number into a text. `@` and `&` are line
#: breaks and are not markers.
MARKERS = frozenset("{}$^~[]")

INTEGER = re.compile(r"-?\d+")
NUMBER = re.compile(r"-?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?")
IDENTIFIER = re.compile(r"[a-z][a-z0-9_]*")


@dataclass(frozen=True, slots=True)
class Suggestion:
    """A type for a column, or none, and the evidence either way."""

    #: The type's name in `models.types` (or ``str``); empty where nothing settles it.
    type: str
    evidence: str


@dataclass(frozen=True, slots=True)
class LinkHint:
    """The share of a column's values that are keys of one repository."""

    repository: str
    matched: int
    of: int
    #: True for a repository keyed by names, whose match means something.
    suggested: bool

    @property
    def share(self) -> float:
        return self.matched / self.of if self.of else 0.0


@dataclass(frozen=True, slots=True)
class ColumnEvidence:
    """Everything the screen shows under one column's header."""

    index: int
    #: Rows long enough to have this column.
    count: int
    distinct: int
    #: The commonest values and how often each occurs, commonest first.
    values: list[tuple[str, int]]
    suggestion: Suggestion
    links: list[LinkHint]
    #: Handlers that read this column, by ``Behaviour.event``.
    readers: list[str]
    #: Non-empty text values, and how many of them carry a substitution marker:
    #: the `rows` and `marked` of a `bonus_fields.toml` entry.
    texts: int
    marked: int


@dataclass(frozen=True, slots=True)
class SectionEvidence:
    """A section's columns, and whether its readers could be looked up."""

    section: str
    rows: int
    width: int
    columns: list[ColumnEvidence]
    #: Handlers that read the section at a computed column, which may be any.
    computed_readers: list[str] = field(default_factory=list)
    #: Whether a handler record exists for this build. Without it no column
    #: has readers, which is not the same as no column being read.
    readers_known: bool = False


def text(value: Any) -> str:
    """A cell as the game wrote it, for counting and comparing."""
    return value if isinstance(value, str) else json.dumps(value)


def suggest(values: list[str]) -> Suggestion:
    """A type for these values, with the evidence; no type where they do not settle one."""
    total = len(values)
    if not total:
        return Suggestion("", "no row reaches this column")
    distinct = set(values)
    integers = sum(bool(INTEGER.fullmatch(one)) for one in values)
    numbers = sum(bool(NUMBER.fullmatch(one)) for one in values)
    if len(distinct) == 1:
        return Suggestion(
            "", f"every row holds {values[0]!r}: nothing here tells one type from another"
        )
    if distinct <= {"0", "1"}:
        return Suggestion("Flag", f"all {total} values are 0 or 1")
    if integers == total:
        low, high = min(map(int, values)), max(map(int, values))
        return Suggestion("Count", f"all {total} values are whole numbers, {low} to {high}")
    if numbers == total:
        return Suggestion(
            "Numeric", f"all {total} values are numbers; {total - integers} have a fraction"
        )
    if numbers:
        words = sorted({one for one in values if not NUMBER.fullmatch(one)})
        shown = ", ".join(repr(one) for one in words[:3])
        return Suggestion(
            "",
            f"{numbers} of {total} values are numbers and {total - numbers} are not "
            f"({shown}): a number type would refuse those rows",
        )
    if all(IDENTIFIER.fullmatch(one) for one in values):
        return Suggestion(
            "str",
            f"all {total} values are lower-case identifiers ({values[0]!r}): "
            f"`_` in an identifier is not a space",
        )
    spaced = sum("_" in one for one in values)
    if spaced:
        return Suggestion(
            "DisplayText", f"{spaced} of {total} values hold `_`, which the game draws as a space"
        )
    return Suggestion(
        "str", f"{total} values, none holding `_`: identifiers kept as the game wrote them"
    )


def links(values: list[str], keys: Mapping[str, frozenset[str]], named: frozenset[str]) -> list[LinkHint]:
    """The repositories whose keys most of these values are, best first."""
    present = [one for one in values if one not in ("", "0")]
    if not present:
        return []
    hints = [
        LinkHint(name, sum(one in held for one in present), len(present), name in named)
        for name, held in keys.items()
    ]
    kept = [one for one in hints if one.share >= LINK_SHARE]
    kept.sort(key=lambda one: (not one.suggested, -one.share, one.repository))
    return kept[:LINKS_SHOWN]


def section_evidence(
    section: str,
    rows: list[list[Any]],
    keys: Mapping[str, frozenset[str]],
    named: frozenset[str],
    readers: Mapping[str, list[str]] | None,
    shape: Shape | None = None,
) -> SectionEvidence:
    """Every column's evidence for the rows a shape reads from one section.

    Args:
        rows: The cells of each row the shape reads.
        keys: Each exported repository's keys, by class name.
        named: Which of those repositories are keyed by names.
        readers: Each read the handlers make, ``Section[a][b]``, to the
            handlers making it; None where the build has no handler record.
        shape: How the rows were read, which says where a read names a
            column; flat rows of the section where None.
    """
    shape = shape or Shape()
    width = max((len(row) for row in rows), default=0)
    columns = []
    for index in range(width):
        values = [text(row[index]) for row in rows if index < len(row)]
        counted = Counter(values)
        texts = [one for one in values if one and not NUMBER.fullmatch(one)]
        columns.append(
            ColumnEvidence(
                index=index,
                count=len(values),
                distinct=len(counted),
                values=counted.most_common(VALUES_SHOWN),
                suggestion=suggest(values),
                links=links(values, keys, named),
                readers=_reading(readers, section, address(shape, index)),
                texts=len(texts),
                marked=sum(any(mark in one for mark in MARKERS) for one in texts),
            )
        )
    computed = _reading(readers, section, address(shape, None), computed=True)
    return SectionEvidence(section, len(rows), width, columns, computed, readers is not None)


def _reading(
    readers: Mapping[str, list[str]] | None,
    section: str,
    at: list[str] | None,
    computed: bool = False,
) -> list[str]:
    """The handlers whose reads reach ``at``: ``*`` there matches any index.

    A read reaching further (``Hints[*][*][0][2]``) still reads the column. A
    computed column is a read that writes ``*`` where the column is.
    """
    if not readers or at is None:
        return []
    found: set[str] = set()
    for read, names in readers.items():
        name, _, rest = read.partition("[")
        parts = rest.rstrip("]").split("][") if rest else []
        if name != section or len(parts) < len(at):
            continue
        fits = all(want in ("*", part) for want, part in zip(at, parts, strict=False))
        if fits and (not computed or parts[len(at) - 1] == "*"):
            found.update(names)
    return sorted(found)


def repository_keys(repo_root: Path) -> tuple[dict[str, frozenset[str]], frozenset[str]]:
    """Each exported repository's keys, and which repositories are keyed by names.

    Reads ``exported/<label>/repo/``: a keyed file is a JSON object of rows. A
    repository whose keys are mostly numbers is keyed by position.
    """
    keys: dict[str, frozenset[str]] = {}
    named: set[str] = set()
    for path in generated_files.json_files(repo_root, recursive=True):
        data = json.loads(generated_files.read_bytes(path))
        if not isinstance(data, dict) or len(data) < 2:
            continue
        held = frozenset(map(str, data))
        keys[path.stem] = held
        if sum(bool(NUMBER.fullmatch(one)) for one in held) * 2 < len(held):
            named.add(path.stem)
    return keys, frozenset(named)


def column_readers(label: str, exported_root: Path) -> dict[str, list[str]] | None:
    """Each indexed read, ``Section[a][b]``, to the handlers making it; None without a record.

    A handler's reads are recorded with every computed index written ``*``, so a
    row index is always ``*`` and a column is a number where the code names it.
    """
    try:
        records = load_handlers(label, exported_root)
    except FileNotFoundError:
        return None
    found: dict[str, list[str]] = {}
    for name, record in records.items():
        for read in sorted({one for one in record.tables if "[" in one}):
            found.setdefault(read, []).append(name)
    return found


__all__ = [
    "ColumnEvidence",
    "LinkHint",
    "SectionEvidence",
    "Suggestion",
    "column_readers",
    "repository_keys",
    "section_evidence",
    "suggest",
]
