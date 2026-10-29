"""The shared build for tables that are a bare list of names.

The game keeps several small vocabularies -- obol rarities, obol shapes -- as a
flat list of words, and stores the *position* everywhere else. Reading them is
one loop, so three repositories with byte-identical bodies apart from the
section name would be three places to fix the same bug.

Called ``base.py`` because the registry skips that name, which is how an
abstract repository stays out of discovery.
"""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.obols.named_index import NamedIndex
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Value


class NamedListRepo(Repository[NamedIndex]):
    """A list of names, keyed by the name and ordered by the position.

    Subclasses declare only ``names`` and ``category``.

    **The position is data, not bookkeeping.** An obol's rarity reaches the save
    and the item tables as the number, and this list is the only thing that says
    which word the number means, so the index is carried on every row rather
    than being left implicit in the ordering.
    """

    #: The list of names, declared by each subclass.
    names: ClassVar[Value[Texts]]

    def build(self) -> None:
        for index, name in enumerate(self.names.values):
            self.add(name, NamedIndex(index=index, name=name))

