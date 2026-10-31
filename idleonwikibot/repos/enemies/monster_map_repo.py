"""Which monster lives on which map."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.enemies.map_data import MapData
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import maps_per_world, worlds
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.general.maps.map_portal_repo import MapPortalRepo


class MonsterMapRepo(Repository[MapData]):
    """Every map, keyed by the monster that lives on it.

    Two views that deliberately differ. The **ordered** one holds all 327 maps in
    the game's order, because that order is what the other map tables index into.
    The **keyed** one holds 119 entries, one per monster, pointing at the first
    map that monster appears on -- which is what the wiki looks an enemy up by.

    A monster on several maps goes through ``append`` rather than ``add`` for the
    repeats, so the base class does not report ~200 duplicate keys. An enemy with
    two maps is ordinary; drowning the problem list would hide the ones that
    are not.
    """

    targets = Section(Texts, "MapAFKtarget", one=True)
    place = Place("Enemies", plumbing=True)
    names_from = NameSource.MONSTER

    maps: MapNameRepo
    portals: MapPortalRepo

    def build(self) -> None:
        names = worlds()
        per_world = maps_per_world()
        seen: set[str] = set()
        for index, enemy in enumerate(self.targets.values):
            world = index // per_world
            if world >= len(names):
                self.version.problem(
                    f"MapAFKtarget[{index}] falls in world {world + 1}, past the "
                    f"{len(names)} named in overrides/tables/enemy_tables.toml"
                )
                continue
            if index >= len(self.maps):
                # The same guard as the one above, for the other table this
                # reads by position. `MapAFKtarget` outruns `MapName` on builds
                # older than about 1.05, and reaching past the end raises
                # IndexError -- which kills an unattended sweep of the depot's
                # history rather than costing it one row.
                self.version.problem(
                    f"MapAFKtarget[{index}] has no map: MapName holds "
                    f"{len(self.maps)}"
                )
                continue
            portals = self.portals.get(str(index))
            entry = MapData(
                enemy=enemy,
                world=names[world],
                map=self.maps.at(index),
                portal_requirements=portals.portal_requirements if portals else [],
            )
            if enemy in seen:
                # A monster on a second map. Ordered-only, so it does not take
                # the key the first one holds, but it is the same monster and
                # gets the same name -- otherwise the ordered export would show
                # it unnamed while the keyed one shows it named.
                self.append_named(enemy, entry)
                continue
            seen.add(enemy)
            self.add(enemy, entry)
