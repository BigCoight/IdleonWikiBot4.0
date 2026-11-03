"""Cape Vine's data page: every cape the vine takes, and its rules joined with the map that
unlocks them and the companion that adds to their count."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_4.cape_vine.cape_vine_page_views import CapeVineRulesView
from idleonwikibot.subjects.cape_vine import CapeVine


def test_the_rules_join_the_unlock_map_and_the_companion(cut: Callable[[], Version]) -> None:
    rules = Source.for_version(cut()).repo(CapeVineRulesView).as_list
    assert [(one.unlock_map_name, one.companion_name, one.companion_bonus, one.companion_levelled) for one in rules] == [
        ("Frostbite Towndra", "Catherine", 10, 20)]
    assert [one.vine.unlock_map for one in rules] == [100]


def test_the_page_publishes_the_capes_and_the_rules() -> None:
    assert list(CapeVine.tables()) == ["capes"]
    assert list(CapeVine.page_values()) == ["rules"]
