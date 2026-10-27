"""Readers of ``tables/item_tables.toml``, ``enemy_tables.toml`` and ``drop_inserts.toml``."""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache

from idleonwikibot.repos._core.overrides.loader import load


@lru_cache(maxsize=1)
def skill_names() -> frozenset[str]:
    """Skills an item's power column can belong to.

    A set rather than a list: the only question ever asked of it is whether the
    last word of an item's internal name is one of these.
    """
    return frozenset(str(name) for name in load("item_tables")["skills"])


@lru_cache(maxsize=1)
def tool_skills() -> dict[str, str]:
    """Item type -> the skill that type's power belongs to."""
    return {str(k): str(v) for k, v in load("item_tables")["tool_skills"].items()}


@lru_cache(maxsize=1)
def pouches() -> dict[str, tuple[str, ...]]:
    """Carry-bag class -> the item categories that bag holds."""
    return {
        str(k): tuple(str(v) for v in values)
        for k, values in load("item_tables")["pouches"].items()
    }


@lru_cache(maxsize=1)
def stamp_books() -> tuple[str, ...]:
    """The three stamp books, in the order ``StampDescriptions`` lists them."""
    return tuple(str(name) for name in load("item_tables")["stamps"])


def world_named(name: str) -> str:
    """``World N`` as that world's name (``places.toml``'s title); any other name as it is."""
    from idleonwikibot.repos._core.places import world_names

    found = re.fullmatch(r"World (\d+)", name)
    return world_names()[int(found.group(1)) - 1] if found else name


@lru_cache(maxsize=1)
def card_sets() -> tuple[str, ...]:
    """The card sets, in the order ``CardStuff`` lists them; a world's set is its world's name."""
    return tuple(world_named(str(name)) for name in load("item_tables")["card_sets"])


@lru_cache(maxsize=1)
def obol_families() -> dict[str, str]:
    """Obol name suffix -> the family it stands for."""
    return {str(k): str(v) for k, v in load("item_tables")["obol_families"].items()}


@lru_cache(maxsize=1)
def wiki_names() -> dict[str, str]:
    """`namespace:id` -> what the wiki calls it, where that differs.

    **Read by the renderer, never by a repository.** `DisplayNameRepo` holds
    what the game calls a thing and the exported data keeps saying that; a wiki
    has one page per title and the game ships the same name twice, so the
    disambiguation happens on the way out.

    Keyed by namespace and id together, the way the resolver keys a row: 52 ids
    are in both the item and monster tables, and keying by the name instead
    renames every thing that shares it rather than the one that needs it.
    """
    return {str(k): str(v) for k, v in load("item_tables")["wiki_names"].items()}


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
    return int(load("enemy_tables")["maps_per_world"])


@lru_cache(maxsize=1)
def nav_categories() -> frozenset[str]:
    """Card sets that stand for a place an enemy can be navigated through.

    A set rather than a list: the only question asked of it is whether a card's
    category is one of these.
    """
    return frozenset(world_named(str(name)) for name in load("enemy_tables")["nav_categories"])


@lru_cache(maxsize=1)
def crystals() -> dict[str, str]:
    """Card set -> the crystal monster of the world that set stands for."""
    return {world_named(str(k)): str(v) for k, v in load("enemy_tables")["crystals"].items()}


@lru_cache(maxsize=1)
def ignored_enemies() -> frozenset[str]:
    """Names in a drop table that are never recorded as the source of an item."""
    return frozenset(str(name) for name in load("enemy_tables")["ignored_enemies"])


@lru_cache(maxsize=1)
def bosses() -> tuple[str, ...]:
    """Boss internal-name prefixes, in the order ``BossDetails`` lists them."""
    return tuple(str(name) for name in load("enemy_tables")["bosses"])


@lru_cache(maxsize=1)
def difficulties() -> tuple[str, ...]:
    """The difficulty letters a boss is fought at, in ``BossDetails`` order."""
    return tuple(str(name) for name in load("enemy_tables")["difficulties"])


@lru_cache(maxsize=1)
def boss_attacks() -> dict[str, tuple[str, ...]]:
    """Boss prefix -> the identified attack names, by position.

    Short lists are normal and are not padded. The game ships damage numbers
    with no names, so an attack nobody has identified simply has no entry: the
    damage is kept and the name is left off.
    """
    table = load("enemy_tables")["boss_attacks"]
    return {str(k): tuple(str(v) for v in names) for k, names in table.items()}


@dataclass(frozen=True, slots=True)
class DropInsert:
    """One drop the engine splices in after the data tables have loaded.

    Exactly one of :attr:`table` and :attr:`monster` names the destination --
    a drop table for the obols, a monster for the crystals and the DNA guns.
    """

    item: str
    chance: float
    quantity: int
    evidence: str
    #: Drop table to splice into, e.g. ``"SuperDropTable1"``. Empty for a
    #: monster insert.
    table: str = ""
    #: Monster to splice onto, e.g. ``"pincermin"``. Empty for a table insert.
    monster: str = ""
    #: What gates the splice, where the engine wraps it in a condition. Goes on
    #: the drop's ``quest_link``, which is the column the game itself uses for
    #: anything a drop depends on.
    condition: str = ""


@lru_cache(maxsize=1)
def drop_inserts() -> tuple[DropInsert, ...]:
    """Drops the game adds at run time, in the order the file lists them.

    Raises:
        ValueError: If an entry is missing a field, names neither a table nor a
            monster, or names both. A half-written insert would put a real drop
            on the wrong table, which is indistinguishable in the export from
            the game having moved it.
    """
    inserts: list[DropInsert] = []
    for entry in load("drop_inserts").get("insert", []):
        try:
            insert = DropInsert(
                item=str(entry["item"]),
                chance=float(entry["chance"]),
                quantity=int(entry["quantity"]),
                evidence=str(entry["evidence"]),
                table=str(entry.get("table", "")),
                monster=str(entry.get("monster", "")),
                condition=str(entry.get("condition", "")),
            )
        except KeyError as missing:
            raise ValueError(f"A drop insert has no {missing} field: {entry}") from None
        if bool(insert.table) == bool(insert.monster):
            raise ValueError(
                f"The drop insert for {insert.item!r} must name exactly one of "
                f"`table` and `monster`, not neither and not both."
            )
        inserts.append(insert)
    return tuple(inserts)
