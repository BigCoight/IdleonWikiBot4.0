"""Stats a screen or an event computes inline, Fractal Island's bonuses, and the rows only they read."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.rules import enclosing
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names
from idleonwikibot.repos.world_2.island_expeditions.fractal_island_bonus_facts import (
    FractalIslandBonusFacts,
)

#: Builds the bonus index (every repository) over a cut: about 30 seconds once per worker.
pytestmark = pytest.mark.bonus_index


def test_a_site_reads_the_expression_around_its_term() -> None:
    code = b'x=Math.round(c.asNumber(A.h.T)+(5+p._customBlock_ArcadeBonus(15))),y=1'
    at = code.index(b"p._customBlock_ArcadeBonus")
    site = parse(code).root_node.descendant_for_byte_range(at, at + len(b"p._customBlock_ArcadeBonus(15)"))
    assert site is not None
    # Out through the grouping bracket and the wrapper, to the assignment and the separator.
    found = enclosing(site, code)
    assert code[found.start_byte : found.end_byte] == b"Math.round(c.asNumber(A.h.T)+(5+p._customBlock_ArcadeBonus(15)))"


def test_a_sequence_site_reads_the_whole_comma_sequence() -> None:
    code = b'for(1<=p._customBlock_A(1)&&(i=1),1==p._customBlock_B(2)&&(i=2),g=0;28>g;)g++'
    at = code.index(b"p._customBlock_B")
    site = parse(code).root_node.descendant_for_byte_range(at, at + len(b"p._customBlock_B(2)"))
    assert site is not None
    found = enclosing(site, code, sequence=True)
    assert code[found.start_byte : found.end_byte] == b"1<=p._customBlock_A(1)&&(i=1),1==p._customBlock_B(2)&&(i=2),g=0"
    assert code[enclosing(site, code).start_byte : enclosing(site, code).end_byte] == b"1==p._customBlock_B(2)&&(i=2)"


def test_fractal_island_bonuses_by_their_hours(cut: Callable[..., Version]) -> None:
    rows = Source.for_version(cut()).repo(FractalIslandBonusFacts).as_list
    assert [one.hours for one in rows] == [24, 200, 750, 2500, 1e4, 2e4, 4e4, 6e4]
    assert str(rows[3].text) == "1.20x Chance to find Sailing Artifacts"


def test_the_rows_only_an_inline_rule_reads_are_grants(cut: Callable[..., Version]) -> None:
    repo = Source.for_version(cut()).repo(StatBonusRepo)
    rule = {name: key for key, name in stat_names().items()}

    def keys(stat: str, repository: str) -> list[str]:
        found = repo.get(rule[stat])
        assert found is not None, stat
        return [str(one.key) for one in found.grants if one.repository == repository]

    assert keys("Alchemy Bubble Slots", "BribeRepo") == ["Changing the Code"]
    assert keys("Shrine EXP When Moved", "JadeEmporiumUpgrade") == ["Shrine Collective Bargaining Agreement"]
    assert keys("Shrine EXP Away From Its Map", "LegendTalentRepo") == ["Shrine World Order Bill"]
    assert keys("Crafted Item Stats", "BribeRepo") == ["Godlier Creation"]
    assert keys("Worship Tower Defence Starting Points", "PostOfficeBox") == ["Crate of the Creator"]
    assert keys("Cog Inventory Slots", "BribeRepo") == ["Taxidermied Cog Pouches"]
    assert keys("Minimum Book Level", "BribeRepo") == ["Library Double Agent"]
    assert keys("Printer Sample Size", "TaskShopUpgradeRepo") == ["2:4"]
    assert keys("Daily Coral", "ClamworksPromotionRepo") == ["5"]
    assert keys("Artifact Chance", "FractalIslandBonusFacts") == ["3"]
    assert len(keys("Worship Totem HP", "GamingSuperbit")) == 2
    assert keys("Cooking Speed", "GemShopItemRepo") == keys("Cooking Fire Speed", "GemShopItemRepo") != []
    # The daily ribbons: their count, each one's rank-up chance, and the ranks added on top.
    assert keys("Daily Ribbons", "LegendTalentRepo") == ["Blue Ribbon Certification"]
    assert keys("Daily Ribbons", "EventShopUpgradeRepo") == ["Ribbon Connoisseur"]
    assert keys("Ribbon Rank Up Chance", "GrimoireUpgradeRepo") == ["Ribbon Winning"]
    assert len(keys("Ribbon Bonus Ranks", "CookingMasteryRepo")) == 1


def test_a_merit_bonus_reads_both_of_its_lines(cut: Callable[..., Version]) -> None:
    repo = Source.for_version(cut()).repo(StatBonusRepo)
    rule = {name: key for key, name in stat_names().items()}
    found = repo.get(rule["Printer Sample Size"])
    assert found is not None
    merit = [one.text for one in found.grants if one.repository == "TaskShopUpgradeRepo"]
    assert merit == ["+0.5% Printer Sample Size per purchase. Make the Federal Reserve jealous!"]
