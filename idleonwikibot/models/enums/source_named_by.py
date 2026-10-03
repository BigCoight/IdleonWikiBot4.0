"""How a source came by the name it shows."""

from __future__ import annotations

from enum import StrEnum


class SourceNamedBy(StrEnum):
    """Which route gave a source its display name, or why it has none.

    Recorded on every source so a reader can tell a name the game states from a
    name nobody has, and so the two kinds of empty ``name`` are not confused.
    :attr:`Kind` is a source that never needed a name -- the anvil is the anvil
    -- and :attr:`Unnamed` is one nothing in the shipped data spells out. A
    count of empty names that does not separate those two says nothing.

    **Nothing here is inferred from the wiki.** Every value below names a table
    the game ships, or a person writing in ``overrides/``.
    """

    #: The reference is a monster's registration key and ``MonsterRepo`` gives
    #: that key a name.
    Monster = "Monster"
    #: The reference is a map index and ``MapRepo`` gives that index a name.
    Map = "Map"
    #: The reference is a task shop's position and the shop's own lines name the
    #: world it belongs to, in the order the world list holds.
    World = "World"
    #: The grant is compiled into a *map's* own behaviour, and the game's scene
    #: and map tables spell that map out. Derived, like :attr:`Map`, from a
    #: number the game itself gives a name to.
    Scene = "Scene"
    #: A person read the handler the grant is compiled into and said what it is.
    #: The handler's own text is never shown: it is a symbol, and this is the
    #: only route by which one becomes something a reader can act on.
    Handler = "Handler"
    #: The row the source was read from spells the name out itself -- a quest's
    #: title, a gem shop entry's heading, a post office box's own name.
    Row = "Row"
    #: The reference is an item id and the item table names it: the event box
    #: opened, the item used.
    Item = "Item"
    #: A person wrote the name in ``overrides/tables/custom_sources.toml``.
    Written = "Written"
    #: The kind is the whole answer and there is no second thing to name. An
    #: anvil recipe comes from the anvil; naming it after the item it makes says
    #: the item's name back to a reader who is already on the item's page.
    Kind = "Kind"
    #: Nothing in the shipped data names it. The reference is kept so the claim
    #: can still be checked, and the gap is counted rather than filled.
    Unnamed = "Unnamed"
