"""What raises each Equinox upgrade's most levels, read from ``Dreamstuff("UpgMaxLV")``.

The reader is checked on snippets written the way the minified bundle writes
them; the published rows on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_3.equinox.equinox_upgrade_max import EQUINOX_UPGRADE_MAX
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_3.equinox.equinox import Equinox

OWN = 'c.asNumber(a.engine.getGameAttribute("CustomLists").h.DreamUpg[0|t][2])'


def read(arms: str) -> dict[str, Json]:
    source = f'p._customBlock_Dreamstuff=function(e,t){{if("UpgMaxLV"==e)return {arms}}}'.encode()
    return table(EQUINOX_UPGRADE_MAX.read(parse(source).root_node, source))


def test_clouds_the_win_bonus_and_the_super_bit_are_read_per_upgrade() -> None:
    record = read(f'3==t?Math.round({OWN}+(3*m._customBlock_Dreamstuff("CloudBonus",6))):'
                  f'4==t?Math.round({OWN}+(m._customBlock_Summoning("WinBonus",24,0)'
                  f'+10*m._customBlock_GamingStatType("SuperBitType",35,0)+5*m._customBlock_Dreamstuff("CloudBonus",12)))'
                  f':Math.round({OWN})')
    assert record == {"upgrades": {
        "3": {"clouds": [[7, 3]], "win_bonus": None, "super_bit": None},
        "4": {"clouds": [[13, 5]], "win_bonus": 24, "super_bit": [35, 10]},
    }}


def test_an_addition_of_another_kind_is_refused() -> None:
    with pytest.raises(FactNotFound, match="none of the kinds read"):
        read(f'3==t?Math.round({OWN}+m._customBlock_Thingies("Other",1)):Math.round({OWN})')


def test_each_upgrade_publishes_its_most_after_each_cloud(cut: Callable[..., Version]) -> None:
    page = json.loads(Equinox(Source.for_version(build := cut()), build.version).page().text)
    rows = {row["name"]: row for row in page["_tables"]["upgrades"]["rows"]}
    scims = rows["Matching Scims"]
    assert scims["max_level"] == 8
    assert scims["max_clouds"] == [{"cloud": 13, "max": 13}, {"cloud": 19, "max": 23}, {"cloud": 35, "max": 33},
                                   {"cloud": 40, "max": 43}]
    assert scims["max_super_bit"] == "Equinox Unending"
    assert scims["max_super_bit_levels"] == 10
    assert scims["max_win_bonus"] == "+{ Equinox Max LV"
    assert rows["Equinox Dreams"]["max_clouds"] is None


def test_a_dream_names_the_talent_its_cloud_opens(cut: Callable[..., Version]) -> None:
    rows = Equinox(Source.for_version(build := cut()), build.version).challenges()
    # Dream 5's reward is the game's "New Star Talent"; the talent's book route is that cloud.
    assert [(one["number"], one["reward"], one["talent"]) for one in rows if one["talent"]] == [
        (5, "New Star Talent", "Dreamer Damage")]
