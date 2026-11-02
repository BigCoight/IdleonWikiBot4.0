"""Bonuses the game names nowhere: their entries, and the stat lists they join.

The entries are checked against ``bonus_terms.toml`` without any build; the
Lumi Gains list on build 1.23.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.bonuses.resolve import bonus_terms
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.named_bonus_repo import NamedBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo


def test_every_named_bonus_has_evidence_and_a_source() -> None:
    entries = load("named_bonuses")["bonus"]
    assert all(one.get("evidence") for one in entries)
    keys = {one["key"] for one in entries}
    sources, _ = bonus_terms()
    pointed = [one for one in sources if one.repository == "NamedBonusRepo"]
    # Every source names a field the entries hold, and every entry is matched by its key.
    assert {one.match for one in pointed} == {"#key", "#all"}
    assert all(one.match == "#key" or one.where == f"key={one.table}" for one in pointed)
    assert len(pointed) == len(keys)


def test_lumi_gains_lists_every_source(cut: Callable[..., Version]) -> None:
    loader = Loader.for_version(cut())
    assert len(loader.get(NamedBonusRepo).by_key) == len(load("named_bonuses")["bonus"])
    lumi = loader.get(StatBonusRepo).by_key["MenagerieStuff.LumiGainRate"]
    named = {grant.name for grant in lumi.grants if grant.repository == "NamedBonusRepo"}
    assert named == {"Alpha Omega Pack", "Imperial Power Pack", "Pack of Magnificence", "Pink Jelly", "Menagerie Build 4"}
    # The Crucible's two Lumi bonuses are the game's own rows, not names of the wiki's.
    crucible = [grant for grant in lumi.grants if grant.repository == "BreedingArenaBonusRepo"]
    assert len(crucible) == 2 and all("LUMI" in grant.text.upper() for grant in crucible)
    # Every term of the game's Lumi formula is listed or is the base rate, but the save count the
    # menagerie boost is multiplied by (``BoostQTY(1) * Menagerie[0][2]``), which no game list names.
    assert [(one.term, one.reason) for one in lumi.unresolved] == [("save.Menagerie[0, 2]", "no source")]
    assert len({(grant.repository, grant.key) for grant in lumi.grants}) == 20


#: Each named Lumi source: the term the rule reads, and for a count kept in the save the
#: rule that reads it, its input and the place in Menagerie[0] holding one of it (a Pink
#: Jelly bought, one level of the fourth build).
LUMI_TERMS = {
    "Have_ban_k": ('Thingies("Have_ban_k",0,0)', None),
    "Have_ban_l": ('Thingies("Have_ban_l",0,0)', None),
    "Have_ban_m": ('Thingies("Have_ban_m",0,0)', None),
    "PinkJellyBonus": ('MenagerieStuff("PinkJellyBonus",0,0)', ("PinkJellyBonus", 0, 4)),
    "ConstBuildBONUSES:3": ('MenagerieStuff("ConstBuildBONUSES",3,0)', ("ConstBuildBONUSES", 3, 14)),
}


def test_named_amounts_are_the_games(cut: Callable[..., Version]) -> None:
    """The amount each named Lumi source's text states is what the game's Lumi rule gives for one of it."""
    import re

    from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import (
        MENAGERIE_RULES,
    )
    from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
        MenagerieBoostRepo,
    )
    from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rules import (
        INPUTS,
        RANK,
        expression,
        run,
    )

    loader = Loader.for_version(cut())
    rules = loader.get(MenagerieBoostRepo).fact(MENAGERIE_RULES)
    assert rules is not None
    rate = expression(rules, "LumiGainRate")
    terms = {name for name, _ in LUMI_TERMS.values()}
    others = ['Thingies("CoralKidUpgBonus",10,0)', 'GamingStatType("SuperBitType",69,0)', "ArcadeBonus(73)",
              'Ninja("EmporiumBonus",47,0)', 'MenagerieStuff("BoostQTY",1,0)', 'ResearchStuff("Grid_Bonus",165,0)',
              'ResearchStuff("Grid_Bonus",164,0)', 'Thingies("ClamWorkBonus",8,0)', 'Thingies("ZenithMarketBonus",11,0)',
              'Breeding("PetArenaCrucBonus","0",4,0)', 'Breeding("PetArenaCrucBonus","0",14,0)',
              'AtomCollider("AtomBonuses",16,0)', 'Thingies("DancingCoralBonus",6,0)', 'DNSM.h.AlchVials.h["7lumiadd"]',
              'RunCodeOfTypeXforThingY("CardLv","w7b10")']
    nothing = dict.fromkeys(terms | set(others), 0) | {RANK: 1}

    def at(term: str, value: float) -> float:
        from idleonwikibot.core.logic.run_rule import run_rule

        found = run_rule(rate, INPUTS, (0, 0), nothing | {term: value})
        assert isinstance(found, int | float)
        return float(found)

    base = at(next(iter(terms)), 0)
    texts = {one["key"]: one["text"] for one in load("named_bonuses")["bonus"]}
    for key, (term, one_of) in LUMI_TERMS.items():
        saved = None if one_of is None else {"Menagerie[0]": [0] * one_of[2] + [1]}
        value = 1.0 if one_of is None else float(run(rules, one_of[0], one_of[1], bindings=saved))
        effect = at(term, value) / base
        stated = re.match(r"^\+?(\d+(?:\.\d+)?)(%|x)", texts[key])
        assert stated, texts[key]
        figure = float(stated.group(1))
        expected = figure if stated.group(2) == "x" else 1 + figure / 100
        assert abs(effect - expected) < 1e-9, (key, effect, texts[key])


def test_sailing_loot_value_is_a_stat_of_its_own(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names

    # 1.23 takes the captains' loot bonus out of the additive bracket: `BoatValue` multiplies it
    # beside `LootMulti`, which holds the rest, so the multiplier has a name of its own.
    assert stat_names()["Sailing.LootMulti"] == "Loot Value"
    loot = Loader.for_version(cut()).get(StatBonusRepo).by_key["Sailing.LootMulti"]
    assert len(loot.grants) >= 10 and loot.unresolved == []


def test_the_anvil_and_the_bubble_cauldron_lists_read_town_skill_production(
    cut: Callable[..., Version],
) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names

    by_name = {name: rule for rule, name in stat_names().items()}
    stats = Loader.for_version(cut()).get(StatBonusRepo).by_key
    # The anvil's speed is `ProdSpdBonus * (1 + Town Skill Production / 100)`: a total with no game row of its own.
    anvil = stats[by_name["Anvil Production Speed"]]
    assert by_name["Anvil Production Speed"] == "AnvilProduceStats.ProductionSpeed"
    assert "SkillStats.TownProdSpeedPCT" in anvil.includes and len(anvil.grants) >= 5
    # A bubble brews at the player's brew speed times its cauldron's bonuses: the list is that product.
    bubble = stats[by_name["Bubble Cauldron Speed"]]
    assert by_name["Bubble Cauldron Speed"] == "Screen.BubbleBrewing"
    assert "CauldronStats.ResearchSpeed" in bubble.includes
    assert {"COPPER CORONA", "MUSHROOM SOUP"} <= {grant.name for grant in bubble.grants}
