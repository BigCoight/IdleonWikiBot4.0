"""The shared build for tables that are a bare list of names.

The game keeps several small vocabularies -- obol rarities, obol shapes -- as a
flat list of words, and stores the *position* everywhere else. Reading them is
one loop, so three repositories with byte-identical bodies apart from the
section name would be three places to fix the same bug.

Called ``base.py`` because the registry skips that name, which is how an
abstract repository stays out of discovery.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.named_index import NamedIndex
from idleonwikibot.repos.base import Repository


class NamedListRepo(Repository[NamedIndex]):
    """A list of names, keyed by the name and ordered by the position.

    Subclasses declare only ``sections`` and ``category``.

    **The position is data, not bookkeeping.** An obol's rarity reaches the save
    and the item tables as the number, and this list is the only thing that says
    which word the number means, so the index is carried on every row rather
    than being left implicit in the ordering.
    """

    category = "Misc"

    def build(self) -> None:
        rows: Any = self.section()
        if not isinstance(rows, list):
            self.version.problem(
                f"{self.sections[0]} is a {type(rows).__name__}, not the list of "
                f"names this repository reads"
            )
            return
        for index, name in enumerate(rows):
            self.add(str(name), NamedIndex(index=index, name=str(name)))
