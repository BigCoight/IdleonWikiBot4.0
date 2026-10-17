"""Bonuses the game names nowhere: their entries, and the stat lists they join.

The entries are checked against ``bonus_terms.toml`` without any build; the
Lumi Gains list on build 1.23.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.bonuses.resolve import bonus_terms
from idleonwikibot.repos.base import Loader
from idleonwikibot.repos.misc.named_bonus_repo import NamedBonusRepo
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.version import Version


def test_every_named_bonus_has_evidence_and_a_source() -> None:
    entries = load("named_bonuses")["bonus"]
    assert all(one.get("evidence") for one in entries)
    keys = {one["key"] for one in entries}
    sources, _ = bonus_terms()
    pointed = [one for one in sources if one.repository == "NamedBonusRepo"]
    # Every source names a field the entries hold, and every entry is matched by its key.
    assert {one.match for one in pointed} == {"#key"}
    assert len(pointed) == len(keys) == 7


def test_build_123_lumi_gains_lists_every_source(extracted: Callable[[str], Version]) -> None:
    loader = Loader.for_version(extracted("1.23"))
    assert len(loader.get(NamedBonusRepo).by_key) == 7
    lumi = loader.get(StatBonusRepo).by_key["MenagerieStuff.LumiGainRate"]
    named = {grant.name for grant in lumi.grants if grant.repository == "NamedBonusRepo"}
    assert named == {
        "Gem Shop Bundle K", "Gem Shop Bundle L", "Gem Shop Bundle M", "Pink Jelly", "Menagerie Build 4",
        "Crucible Bonus 5", "Crucible Bonus 15",
    }
    # Every term of the game's Lumi formula is listed or is the base rate: none is left unresolved.
    assert lumi.unresolved == []
    assert len({(grant.repository, grant.key) for grant in lumi.grants}) == 20
