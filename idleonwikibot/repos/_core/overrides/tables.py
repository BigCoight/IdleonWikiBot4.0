"""Readers of ``tables/item_tables.toml``, ``enemy_tables.toml`` and ``drop_inserts.toml``."""

from __future__ import annotations

import re
from functools import lru_cache

from idleonwikibot.models.overrides.tables.drop_inserts import DropInsert, DropInsertsFile
from idleonwikibot.models.overrides.tables.enemy_tables import EnemyTablesFile
from idleonwikibot.models.overrides.tables.item_tables import ItemTablesFile
from idleonwikibot.repos._core.overrides.files import override_file


def _items() -> ItemTablesFile:
    return override_file(ItemTablesFile)


def _enemies() -> EnemyTablesFile:
    return override_file(EnemyTablesFile)


@lru_cache(maxsize=1)
def skill_names() -> frozenset[str]:
    """Skills an item's power column can belong to.

    A set rather than a list: the only question ever asked of it is whether the
    last word of an item's internal name is one of these.
    """
    return frozenset(_items().skills)


@lru_cache(maxsize=1)
def tool_skills() -> dict[str, str]:
    """Item type -> the skill that type's power belongs to."""
    return dict(_items().tool_skills)


@lru_cache(maxsize=1)
def pouches() -> dict[str, tuple[str, ...]]:
    """Carry-bag class -> the item categories that bag holds."""
    return {bag: tuple(held) for bag, held in _items().pouches.items()}


@lru_cache(maxsize=1)
def stamp_books() -> tuple[str, ...]:
    """The three stamp books, in the order ``StampDescriptions`` lists them."""
    return tuple(_items().stamps)


def world_named(name: str) -> str:
    """``World N`` as that world's name (``places.toml``'s title); any other name as it is."""
    from idleonwikibot.repos._core.places import world_names

    found = re.fullmatch(r"World (\d+)", name)
    return world_names()[int(found.group(1)) - 1] if found else name


@lru_cache(maxsize=1)
def card_sets() -> dict[str, str]:
    """Each card set's name by the monster of its first card in ``CardStuff``, in the card album's order;
    a world's set is its world's name."""
    return {first: world_named(name) for first, name in _items().card_sets.items()}


@lru_cache(maxsize=1)
def obol_families() -> dict[str, str]:
    """Obol name suffix -> the family it stands for."""
    return dict(_items().obol_families)


@lru_cache(maxsize=1)
def wiki_names() -> dict[str, str]:
    """`namespace:id` -> what the wiki calls it, where that differs.

    **Read by `ItemTitleRepo` only.** `DisplayNameRepo` holds what the game calls
    a thing and the exported data keeps saying that; a wiki has one page per title
    and the game ships the same name twice, so the titles are a repository of their
    own, applied on the way out (`Source.named`).

    Keyed by namespace and id together, the way the resolver keys a row: 52 ids
    are in both the item and monster tables, and keying by the name instead
    renames every thing that shares it rather than the one that needs it.
    """
    return dict(_items().wiki_names)


@lru_cache(maxsize=1)
def worlds() -> tuple[str, ...]:
    """The worlds, in the order the map tables lay them out (``places.toml``'s)."""
    from idleonwikibot.repos._core.places import world_names

    return world_names()


@lru_cache(maxsize=1)
def maps_per_world() -> int:
    """How many map slots the game reserves per world.

    A map's world is its index divided by this. The unused slots are padded
    with the placeholder name ``Z``, so the divisor is fixed rather than being
    the count of real maps in each world.
    """
    return _enemies().maps_per_world


@lru_cache(maxsize=1)
def nav_categories() -> frozenset[str]:
    """Card sets that stand for a place an enemy can be navigated through.

    A set rather than a list: the only question asked of it is whether a card's
    category is one of these.
    """
    return frozenset(world_named(name) for name in _enemies().nav_categories)


@lru_cache(maxsize=1)
def crystals() -> dict[str, str]:
    """Card set -> the crystal monster of the world that set stands for."""
    return {world_named(card_set): monster for card_set, monster in _enemies().crystals.items()}


@lru_cache(maxsize=1)
def ignored_enemies() -> frozenset[str]:
    """Names in a drop table that are never recorded as the source of an item."""
    return frozenset(_enemies().ignored_enemies)


@lru_cache(maxsize=1)
def bosses() -> tuple[str, ...]:
    """Boss internal-name prefixes, in the order ``BossDetails`` lists them."""
    return tuple(_enemies().bosses)


@lru_cache(maxsize=1)
def difficulties() -> tuple[str, ...]:
    """The difficulty letters a boss is fought at, in ``BossDetails`` order."""
    return tuple(_enemies().difficulties)


@lru_cache(maxsize=1)
def boss_attacks() -> dict[str, tuple[str, ...]]:
    """Boss prefix -> the identified attack names, by position.

    Short lists are normal and are not padded. The game ships damage numbers
    with no names, so an attack nobody has identified simply has no entry: the
    damage is kept and the name is left off.
    """
    return {boss: tuple(names) for boss, names in _enemies().boss_attacks.items()}


@lru_cache(maxsize=1)
def drop_inserts() -> tuple[DropInsert, ...]:
    """Drops the game adds at run time, in the order the file lists them.

    Raises:
        pydantic.ValidationError: If an entry is missing a field.
        ValueError: If an entry names neither a table nor a monster, or names both. A half-written insert would put a real drop
            on the wrong table, which is indistinguishable in the export from
            the game having moved it.
    """
    inserts = override_file(DropInsertsFile).insert
    for insert in inserts:
        if bool(insert.table) == bool(insert.monster):
            raise ValueError(
                f"The drop insert for {insert.item!r} must name exactly one of "
                f"`table` and `monster`, not neither and not both."
            )
    return tuple(inserts)
