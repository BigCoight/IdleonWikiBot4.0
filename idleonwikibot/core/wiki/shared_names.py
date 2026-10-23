"""Two items with a page never share a name: the check behind ``item_tables.toml``'s ``[wiki_names]``.

An item page, its picture and every ``{{ItemDisplay}}`` link are named by the wiki's name for
the item (:meth:`Source.item_name`). The game gives two items the same name now and then
(``Witch Hat``, ``EquipmentHats26`` and ``EquipmentHats145``), and the wiki cannot hold two
pages of one title: one of them takes a line in ``[wiki_names]``. An item has a page when the
Slab holds it; the rest (the Replica copies of trophies and nametags, the quest-only copies)
have none, so their names are free to repeat.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import wiki_names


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


def renamed(source: Source) -> dict[str, str]:
    """Each item ``[wiki_names]`` gives another name, by its id, with the name the game gives it."""
    names = source.repo(DisplayNameRepo)
    out = {}
    for line, wiki in wiki_names().items():
        kind, _, key = line.partition(":")
        game = names.resolved(NameSource.ITEM, key) if kind == NameSource.ITEM.value else None
        if game and game != wiki:
            out[key] = game
    return out


def misnamed(text: str, items: dict[str, str]) -> list[str]:
    """Where a JSON page names a renamed item by the game's name, beside the item's id.

    An object (or the key it sits under) that holds the id of an item in ``items`` and a value
    equal to that item's game name links the item to the page of another of that name: the
    page reads the game's name where it should read :meth:`Source.item_name`. Not JSON: nothing.
    """
    try:
        data = json.loads(text)
    except ValueError:
        return []
    found: list[str] = []

    def walk(value: Any, under: str) -> None:
        if isinstance(value, dict):
            plain = [one for one in value.values() if isinstance(one, str)]
            said = " ".join([under, *plain])
            for key, game in items.items():
                if re.search(rf"\b{re.escape(key)}\b", said) and game in plain:
                    found.append(f"{under or 'an object'} names {key} {game!r}")
            for name, one in value.items():
                walk(one, str(name))
        elif isinstance(value, list):
            for one in value:
                walk(one, under)

    walk(data, "")
    return found
