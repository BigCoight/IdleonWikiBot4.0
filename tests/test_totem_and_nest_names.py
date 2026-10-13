"""The names the game gives outside a table's own list: Worship totems and catching nests, on 1.22."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world1.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.world3.worship_totem_repo import WorshipTotemRepo


def test_totems_are_named_by_the_list_and_their_achievements(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    names = [one.name for one in Source.for_version(version).repo(WorshipTotemRepo).as_list]
    assert names == ["Goblin Gorefest", "Wakawaka War", "Acorn Assault", "Frosty Firefight", "Clash of Cans",
                     "Citric Conflict", "Breezy Battle", ""]
    assert not version.problems_by_repository().get("WorshipTotemRepo")


def test_each_catching_node_is_named_by_its_nest(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    nests = {one.id: one.nest for one in Source.for_version(version).repo(SkillingNodeRepo).as_list if one.nest}
    assert len(nests) == 15
    assert nests["Bug1"] == "Fly Nest"
    assert nests["Bug15"] == "Litter Nest"
    assert not version.problems_by_repository().get("SkillingNodeRepo")
