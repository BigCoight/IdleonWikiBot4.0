"""The sources the game's code names: the handlers that grant an item, and the maps and worlds they run in."""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.repos._core.handler_sections import (
    RESOURCES_SECTION,
    SCENE_PREFIX,
    SCENES_SECTION,
)
from idleonwikibot.repos._core.overrides import code_grant_names, worlds
from idleonwikibot.repos.items import rewards

if TYPE_CHECKING:
    from idleonwikibot.repos._core.version import Version
    from idleonwikibot.repos.general.maps.map_repo import MapRepo
    from idleonwikibot.repos.items.item_code_grant_repo import ItemCodeGrantRepo


class ItemSourceCodeRoutes:
    """The sources the game's code names: the handlers that grant an item, and the maps and worlds they run in."""

    if TYPE_CHECKING:
        def _table(self, section: str) -> dict[int, str]: ...
        code: ItemCodeGrantRepo
        maps: MapRepo
        version: Version

    def _map(self, index: str) -> tuple[str, SourceNamedBy]:
        """The name of the map a shop stands on, by the index the shop carries."""
        for candidate in self.maps.as_list:
            if str(candidate.id) == index:
                return str(candidate.name), SourceNamedBy.Map
        return "", SourceNamedBy.Unnamed

    def _world(self, shop: int) -> tuple[str, SourceNamedBy]:
        """The world a task shop belongs to, by its position in the section.

        The shops are laid out in world order and each one says which world it
        is: one line of every shop reads "All <world> Mobs respawn". A shop
        inserted out of order would rename every later one, which is why the
        alignment is checked against the game's own text rather than assumed.
        """
        names = worlds()
        if 0 <= shop < len(names):
            return names[shop], SourceNamedBy.World
        return "", SourceNamedBy.Unnamed

    def _handler_names(self) -> dict[str, tuple[str, SourceNamedBy]]:
        """Every handler this build can name, and how each name was arrived at.

        Two routes, and neither shows the handler itself. A person's entry in
        `overrides/names/code_grants.toml` says what a handler is; a scene
        handler numbers a map, and the game's own scene and map tables spell that
        out without anybody's help.

        **A written entry carries the name Stencyl's table gave its number, and
        that is checked here.** The number is the identity and the name is the
        evidence, so an entry whose evidence no longer matches is describing
        something else: it is dropped with a problem recorded, never carried.
        Where the table is absent there is nothing to check against and the entry
        stands, for the reason :meth:`_table` gives.
        """
        actors = self._table(RESOURCES_SECTION)
        scenes = self._table(SCENES_SECTION)
        resolved: dict[str, tuple[str, SourceNamedBy]] = {}
        for one in code_grant_names().values():
            table = scenes if one.handler.startswith(SCENE_PREFIX) else actors
            number = _numbered(one.handler)
            shipped = table.get(number) if number is not None else None
            if shipped is not None and shipped != one.actor:
                self.version.problem(
                    f"overrides/names/code_grants.toml calls {one.handler} "
                    f"{one.actor!r}; the game's table now names that number "
                    f"{shipped!r}, so the entry describes something else"
                )
                continue
            resolved[one.handler] = (one.name, SourceNamedBy.Handler)
        for reference in self._references():
            if reference in resolved or not reference.startswith(SCENE_PREFIX):
                continue
            number = _numbered(reference)
            internal = scenes.get(number, "") if number is not None else ""
            row = self.maps.get(internal) if internal else None
            if row is not None:
                resolved[reference] = (str(row.name), SourceNamedBy.Scene)
        return resolved

    def _references(self) -> set[str]:
        """Every handler `ItemCodeGrantRepo` records, once each."""
        return {
            str(grant.reference)
            for entry in self.code.as_list
            for grant in entry.grants
        }

    def _code(self, found: dict[str, list[ItemSource]]) -> None:
        names = self._handler_names()
        rewards.code_grants(self.code, names, self._places(names), found)

    def _places(
        self, names: dict[str, tuple[str, SourceNamedBy]]
    ) -> dict[str, SourceKind]:
        """The named handlers that are places, to the kind each publishes as.

        Only a handler whose name survived the evidence check counts, and a
        `publish_as` that is no `SourceKind` is reported and ignored.
        """
        places: dict[str, SourceKind] = {}
        for handler, one in code_grant_names().items():
            if not one.publish_as or handler not in names:
                continue
            try:
                places[handler] = SourceKind(one.publish_as)
            except ValueError:
                self.version.problem(
                    f"overrides/names/code_grants.toml publishes {handler} as "
                    f"{one.publish_as!r}, which is no source kind"
                )
        return places


#: How the bundle names an actor type's own behaviour and a map's own behaviour.
#: The number in each is an id one of the game's own tables gives a name to -- a
#: resource id in the first, a scene id in the second -- which is what makes a
#: handler nameable at all.
ACTOR_PREFIX = "scripts.ActorEvents_"


def _numbered(handler: str) -> int | None:
    """The id in ``scripts.ActorEvents_124._customBlock_dungeonKill``, or None.

    Split on the two separators rather than matched with an expression. The shape
    is a known prefix, digits and a dot, and a pattern written against the game's
    own symbols is what the tree-sitter rule exists to keep out of this codebase.
    """
    for prefix in (ACTOR_PREFIX, SCENE_PREFIX):
        if handler.startswith(prefix):
            number = handler[len(prefix) :].split(".", 1)[0]
            return int(number) if number.isdigit() else None
    return None
