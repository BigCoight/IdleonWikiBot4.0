"""Which sections of the bundle are indexed as groups, and which are ragged tables."""

from __future__ import annotations

import re

from idleonwikibot import paths
from idleonwikibot.core.store import generated_files

#: A read of a section's outer index, literal or computed.
OUTER_INDEX = re.compile(rb"\.h\.(\w+)\[([^\]\[]*(?:\[[^\]]*\][^\]\[]*)*)\]")

#: A computed index that adds a constant (``56+t``) addresses a position in one flat
#: list; one that does not (``0|i``) picks a member out of a set of parallel groups.
_OFFSET = re.compile(r"^(Math\.round\()?\d+\+|\+\d+\)?$")


def selected_sections(source: bytes, sections: set[str]) -> set[str]:
    """Sections whose outer index the game computes to pick one group of parallel ones.

    ``TaskShopDesc`` holds one list per world and the game reads ``[world]``. A
    rule that reads ``TaskShopDesc[0][row]`` is reading a row inside World 1's
    group, so its name says what the rule does with a row and not what group 0 is.
    A whole-entry read (``DeathNoteMobs[3].includes(x)``) is the same: it tests a
    member.
    """
    found: set[str] = set()
    for match in OUTER_INDEX.finditer(source):
        section = match.expand(rb"\g<1>").decode()
        index = match.expand(rb"\g<2>").decode()
        if section in sections and not index.isdigit() and not _OFFSET.search(index):
            found.add(section)
    return found


def ragged_sections(version: str, sections: set[str]) -> set[str]:
    """Sections whose entries are tables of differing shape.

    Only these have meaningful indexes: a uniform section is subscripted by row,
    and a row is not an entry.
    """
    ragged: set[str] = set()
    for name in sections:
        rows = generated_files.read_json(paths.SECTIONS_ROOT / version / f"{name}.json")
        if not (isinstance(rows, list) and rows):
            continue
        entries = [row for row in rows if isinstance(row, list)]
        if len(entries) == len(rows) and len({len(entry) for entry in entries}) > 1:
            ragged.add(name)
    return ragged
