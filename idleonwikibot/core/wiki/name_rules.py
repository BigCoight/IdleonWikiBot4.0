"""What the wiki titles a thing the game names alike with another: the rules first, then the wiki's choices.

A wiki has one page per title and the game ships a name twice now and then. Where a rule
of the game's own data settles which one gives way, the title is worked out here; where
the wiki chose (an event and year, a word for what a thing is), the choice is a line of
``item_tables.toml``'s ``[wiki_names]``, which stands over a rule.

**A dungeon copy takes ``(Dungeon)``.** The game ships a second row for the dungeon
version of an item and gives it the same name (``Fish1D`` is ``Goldfish``, as ``Fish1``
is). Where exactly one ordinary item and exactly one dungeon copy hold a name, the copy
takes the suffix and the ordinary item keeps the plain name. A name two dungeon items
hold (``Eclectic Ordeal I``) or three (``Wooden Spear``) is left to ``[wiki_names]``.

**An item a monster shares its name with takes the word for its type**, where the wiki
has one (:data:`TYPE_WORDS`): the ``Snowman`` hat is ``Snowman (Hat)``, the monster's page
keeping ``Snowman``.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from idleonwikibot.models.item.item_detail import ItemDetail
from idleonwikibot.repos.overrides import placeholder_names, wiki_names

#: How the game marks a dungeon copy of an item: its craft category, the start of its
#: type (``Dungeon Evaporate``, ``Dungeon Food``) or the start of its id (``DungEquipmentHats4``).
DUNGEON_CATEGORY = "DUNGEON"
DUNGEON_TYPE = "Dungeon"
DUNGEON_KEY = "Dung"

#: What a dungeon copy's title adds to the game's name.
DUNGEON_SUFFIX = "(Dungeon)"

#: The wiki's word for an item type, where an item of it shares a monster's name.
TYPE_WORDS = {"Premium Helmet": "Hat"}


def is_dungeon_copy(detail: ItemDetail) -> bool:
    """Whether the game marks ``detail`` as an item of the dungeons."""
    return (str(detail.craft_category) == DUNGEON_CATEGORY or str(detail.type).startswith(DUNGEON_TYPE)
            or str(detail.internal_name).startswith(DUNGEON_KEY))


def dungeon_copies(details: Iterable[ItemDetail]) -> dict[str, str]:
    """``item:<id>`` to ``<name> (Dungeon)``, for each dungeon copy one ordinary item shares its name with."""
    blank = placeholder_names()
    held: dict[str, tuple[list[str], list[str]]] = defaultdict(lambda: ([], []))
    for one in details:
        name = str(one.display_name or "")
        if name and name.strip().lower() not in blank:
            held[name][is_dungeon_copy(one)].append(str(one.internal_name))
    return {f"item:{copies[0]}": f"{name} {DUNGEON_SUFFIX}"
            for name, (ordinary, copies) in held.items() if len(ordinary) == 1 and len(copies) == 1}


def typed_items(details: Iterable[ItemDetail], monsters: Iterable[str]) -> dict[str, str]:
    """``item:<id>`` to ``<name> (<word>)``, for each item of a type in :data:`TYPE_WORDS` a monster's name matches."""
    held = set(monsters)
    return {f"item:{one.internal_name}": f"{one.display_name} ({TYPE_WORDS[str(one.type)]})"
            for one in details if str(one.type) in TYPE_WORDS and str(one.display_name or "") in held}


def titles(details: Iterable[ItemDetail], monsters: Iterable[str] = ()) -> dict[str, str]:
    """``namespace:id`` to the wiki's title, where it is not the game's name: the rules, then ``[wiki_names]``.

    ``monsters`` are the names the game gives its monsters."""
    held = list(details)
    return {**dungeon_copies(held), **typed_items(held, monsters), **wiki_names()}
