"""AreaNodeRepo: every skilling node the characters in each area work."""

from __future__ import annotations

from idleonwikibot.models.general.maps.area_feature import AreaFeature
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo


class AreaNodeRepo(Repository[AreaFeature]):
    """Each area's skilling nodes (`SkillingNode.works_in`), each by its name with its skill and its
    yield as ``id`` and ``drop``, in the nodes' order."""

    place = Place("Maps", plumbing=True)

    maps: MapRepo
    nodes: SkillingNodeRepo

    def build(self) -> None:
        for one in self.maps.as_list:
            for node in self.nodes.as_list:
                if one.area and node.works_in(one.area):
                    row = AreaFeature.on(one, "node", node.name, id=node.id, skill=node.skill, drop=node.id)
                    self.add(row.key, row)
