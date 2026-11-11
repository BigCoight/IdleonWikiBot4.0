"""Nugget Regen: the shovel's dig count, read from the Gaming screen's own code."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.plumbing.bonus_index.screen_formulas import (
    SCREEN_FORMULAS,
    SITES,
)
from idleonwikibot.facts.shapes.rules import enclosing
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names

NUGGET_REGEN = "NuggetRegen"

#: The dig's count as the game writes it: the percent sum, then a multiplier, inside one rounding.
DIG = (b'this._DN1=Math.round(this._DN1*(1+(25*m._customBlock_RandomEvent("FractalIslandBonus",4,999)'
       b'+(q._customBlock_GetBribeBonus("37")+p._customBlock_ArcadeBonus(31)))/100)'
       b'*(1+m._customBlock_Summoning("VotingBonusz",22,0)/100)),0<this._DN1&&1')


def test_the_site_reads_the_whole_count_around_its_term() -> None:
    at = DIG.index(b"m._customBlock_RandomEvent")
    site = parse(DIG).root_node.descendant_for_byte_range(at, at + len(b'm._customBlock_RandomEvent("FractalIslandBonus",4,999)'))
    assert site is not None
    found = enclosing(site, DIG)
    text = DIG[found.start_byte : found.end_byte]
    assert text.startswith(b"Math.round(") and text.endswith(b"/100))")
    assert b"GetBribeBonus" in text and b"ArcadeBonus" in text and b"VotingBonusz" in text


def test_the_stat_is_declared_by_its_site() -> None:
    assert NUGGET_REGEN in SITES
    assert "Nugget Regen" in stat_names().values()


def test_a_build_whose_code_no_longer_matches_is_reported_not_skipped(newest: Callable[[], Version]) -> None:
    version = newest()
    loader = Loader(version)
    found = loader.get(StatBonusRepo).by_key
    held = loader.get(StatBonusRepo).fact(SCREEN_FORMULAS)
    rule = f"Screen.{NUGGET_REGEN}"
    assert held is None or rule not in held.refused, f"the shovel-dig code no longer matches: {held.refused[rule] if held else ''}"
    if held is None or NUGGET_REGEN not in held.blocks["Screen"]:
        pytest.skip("the newest build's facts do not hold the site yet (extract --facts-only)")
    grants = {one.repository for one in found[rule].grants}
    assert {"BribeRepo", "ArcadeBonus", "FractalIslandBonusFacts", "BallotBonusRepo"} <= grants
