"""Two items with a page never share a name: the check behind ``item_tables.toml``'s ``[wiki_names]``.

An item page, its picture and every ``{{ItemDisplay}}`` link are named by the wiki's name for
the item (:meth:`Source.item_name`). The game gives two items the same name now and then
(``Witch Hat``, ``EquipmentHats26`` and ``EquipmentHats145``), and the wiki cannot hold two
pages of one title: one of them takes a line in ``[wiki_names]``. An item has a page when the
Slab holds it; the rest (the Replica copies of trophies and nametags, the quest-only copies)
have none, so their names are free to repeat.
"""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.item.item_repo import ItemRepo


def slab_names(source: Source) -> dict[str, list[str]]:
    """Each wiki name held by more than one item in the Slab, with those items' ids in Slab order."""
    held: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for key, one in source.repo(ItemRepo).items():
        if one.slab_order is not None:
            held[source.item_name(key)].append((int(one.slab_order), key))
    return {name: [key for _order, key in sorted(ones)] for name, ones in held.items() if len(ones) > 1}


def problems(source: Source) -> list[str]:
    """One line per name two Slab items still share, naming the item that should take another."""
    return [f"items {', '.join(keys)} share the name {name!r}: give {', '.join(keys[1:])} a [wiki_names] line"
            for name, keys in sorted(slab_names(source).items())]
