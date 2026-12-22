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

**A hat a monster shares its name with takes its type**, as the game writes it
(:data:`TYPED`): the ``Snowman`` hat is ``Snowman (Premium Helmet)``, the monster's page
keeping ``Snowman``.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.items.item_detail import ItemDetail
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import placeholder_names, wiki_names
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo


class TitledBy(StrEnum):
    """Which rule gave a title: a dungeon copy's suffix, a hat's type, or the wiki's own choice."""

    DUNGEON = "dungeon"
    TYPED = "typed"
    WIKI = "wiki"


class ItemTitle(Model):
    """One id and its title, keyed by namespace and id together (``item:Fish1D``): 52 ids are in two namespaces."""

    key: str
    title: str
    titled_by: TitledBy

    class Meta:
        match_on = "key"
        hide = ("key",)


#: How the game marks a dungeon copy of an item: its craft category, the start of its
#: type (``Dungeon Evaporate``, ``Dungeon Food``) or the start of its id (``DungEquipmentHats4``).
DUNGEON_CATEGORY = "DUNGEON"
DUNGEON_TYPE = "Dungeon"
DUNGEON_KEY = "Dung"

#: What a dungeon copy's title adds to the game's name.
DUNGEON_SUFFIX = "(Dungeon)"

#: The item types whose item takes its type where it shares a monster's name.
TYPED = frozenset({"Premium Helmet"})


def is_dungeon_copy(detail: ItemDetail) -> bool:
    """Whether the game marks ``detail`` as an item of the dungeons."""
    return (str(detail.craft_category) == DUNGEON_CATEGORY or str(detail.type).startswith(DUNGEON_TYPE)
            or str(detail.internal_name).startswith(DUNGEON_KEY))


def dungeon_copies(details: Iterable[ItemDetail]) -> dict[str, str]:
    """``item:<id>`` to ``<name> (Dungeon)``, for each dungeon copy one ordinary item shares its name with."""
    blank = placeholder_names()
    held: dict[str, tuple[list[str], list[str]]] = defaultdict(lambda: ([], []))
    for one in details:
        name = str(one.display_name)
        if name and name.strip().lower() not in blank:
            held[name][is_dungeon_copy(one)].append(str(one.internal_name))
    return {f"item:{copies[0]}": f"{name} {DUNGEON_SUFFIX}"
            for name, (ordinary, copies) in held.items() if len(ordinary) == 1 and len(copies) == 1}


def typed_items(details: Iterable[ItemDetail], monsters: Iterable[str]) -> dict[str, str]:
    """``item:<id>`` to ``<name> (<type>)``, for each item of a type in :data:`TYPED` a monster's name matches."""
    held = set(monsters)
    return {f"item:{one.internal_name}": f"{one.display_name} ({one.type})"
            for one in details if str(one.type) in TYPED and str(one.display_name) in held}


class ItemTitleRepo(View[ItemTitle]):
    """``namespace:id`` to the wiki's title, where it is not the game's name: the rules, then ``[wiki_names]``.

    Keyed as `DisplayNameRepo` is; an id not here is titled by the game's name.
    """

    sections = ()
    place = Place("Items")
    source = "derived"

    details: ItemDetailRepo
    names: DisplayNameRepo

    def build(self) -> None:
        details = self.details.as_list
        monsters = (one.display_name for key, one in self.names.items()
                    if key.startswith(f"{NameSource.MONSTER.value}:"))
        titled = [(dungeon_copies(details), TitledBy.DUNGEON), (typed_items(details, monsters), TitledBy.TYPED),
                  (wiki_names(), TitledBy.WIKI)]
        held: dict[str, tuple[str, TitledBy]] = {}
        for titles, by in titled:
            for key, title in titles.items():
                held[key] = (title, by)
        for key, (title, by) in held.items():
            self.add(key, ItemTitle(key=key, title=title, titled_by=by))


def title_of(titles: ItemTitleRepo, names: DisplayNameRepo, namespace: NameSource, internal: str) -> str:
    """What the wiki calls one id: its title, else the game's name, else the id itself (a real
    reference a person can look up, visibly wrong on a page where an invented name would not be)."""
    titled = titles.get(f"{namespace.value}:{internal}")
    if titled is not None:
        return titled.title
    found = names.resolved(namespace, internal)
    if not found or found.strip().lower() in placeholder_names():
        return internal
    return found
