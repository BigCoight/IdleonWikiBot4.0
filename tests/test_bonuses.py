"""What feeds a stat: the game's formula, its terms, and the rows their keys read.

The formulas are checked on snippets written the way the minified bundle writes
them; the repository on build 1.22, against the rows the wiki's Mining list
names.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.places import Place, rule_places
from idleonwikibot.core.bonuses.resolve import Resolver, Source, bonus_terms
from idleonwikibot.core.bonuses.terms import Term, code_terms
from idleonwikibot.core.bonuses.vocabulary import Working
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import (
    STAT_FORMULAS,
    StatFormulasRecord,
    StatRule,
    block_rules,
    function_bodies,
)
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_1.star_signs.star_sign_keys import STAR_SIGN_KEYS
from idleonwikibot.models.world_6.sneaking.sneaking_item import SneakingGemstone
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_3.worship.prayers.worship_prayer_repo import (
    WorshipPrayerRepo,
)
from idleonwikibot.repos.world_6.compass.compass_upgrade_repo import CompassUpgradeRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo

DNSM = 'a.engine.getGameAttribute("DNSM")'


def _terms(code: str) -> list[str]:
    return [str(one) for one in code_terms(f"function _(){{return {code}}}")]


# ----------------------------------------------------------------------
# Terms
# ----------------------------------------------------------------------


def test_a_call_is_one_term_whatever_object_it_is_called_on() -> None:
    # The minifier calls the same block through `m.` in one rule and `w.` in the
    # next. A term keyed by its receiver would be two terms for one bonus.
    found = _terms('m._customBlock_StampBonusOfTypeX("BaseMinEff")+'
                   'w._customBlock_StampBonusOfTypeX("BaseMinEff")')
    assert found == ["StampBonusOfTypeX('BaseMinEff')"]


def test_a_table_is_read_by_key_and_by_index() -> None:
    found = _terms(f"{DNSM}.h.AlchBubbles.h.MinEff+{DNSM}.h.StarSigns.h[69]")
    assert found == ["DNSM.AlchBubbles['MinEff']", "DNSM.StarSigns[69]"]


def test_a_computed_argument_is_not_a_key() -> None:
    assert _terms("m._customBlock_Holes(\"B_UPG\",t,1)") == ["Holes('B_UPG', ·, 1)"]


def test_a_value_the_rule_writes_and_reads_back_is_its_own_working() -> None:
    # Mining Efficiency sets `SkillStatsDN` and reads it back two lines later.
    # Reporting it as a term would send somebody looking for a bonus that is the
    # formula's own scratch total.
    code = (f"function _(){{{DNSM}.h.SkillStatsDN=0;"
            f"{DNSM}.h.SkillStatsDN+=4;return {DNSM}.h.SkillStatsDN*{DNSM}.h.BoxRewards.h.x}}")
    assert [str(one) for one in code_terms(code)] == ["DNSM.BoxRewards['x']"]


def test_a_local_bound_to_the_table_is_followed() -> None:
    code = f"function _(){{var t={DNSM};return t.h.GfoodBonusMULTI}}"
    assert [str(one) for one in code_terms(code)] == ["DNSM.GfoodBonusMULTI"]


def test_a_save_read_keeps_its_literal_indexes() -> None:
    assert _terms('a.engine.getGameAttribute("Lv0")[1]') == ["save.Lv0[1]"]


def _formulas() -> Formulas:
    return Formulas.from_record(StatFormulasRecord(blocks={
        "SkillStats": {
            "MiningEfficiency": StatRule(inputs=[], statements=[], expression=
                'x._customBlock_SkillStats("AllEfficiencies")*k._customBlock_GetTalentNumber(1,85)'),
            "AllEfficiencies": StatRule(inputs=[], statements=[], expression='w._customBlock_EtcBonuses("48")'),
        },
        "Holes": {"B_UPG": StatRule(inputs=["t", "i"], statements=[], expression="t")},
    }, refused={}))


def test_a_stat_reads_another_stat_as_a_reference_and_the_chain_is_kept() -> None:
    formulas = _formulas()
    leaves = {str(one.term): one.via for one in formulas.leaves("SkillStats.MiningEfficiency")}
    assert leaves == {"GetTalentNumber(1, 85)": (),
                      "EtcBonuses('48')": ("SkillStats.AllEfficiencies",)}


def test_a_dispatch_the_resolver_knows_is_not_followed_as_a_stat() -> None:
    # `Holes("B_UPG", 49, 15)` names a stored rule, but it is a building's row,
    # not a total. Followed, it would put the whole cavern into every stat that
    # reads one building.
    formulas = _formulas()
    term = Term("call", "Holes", ("B_UPG", 49, 15))
    assert formulas.reference(term) == "Holes.B_UPG"
    source = Source(call="Holes", dispatch="B_UPG", key=1, repository="R", evidence="e")
    leaves = formulas.leaves("Holes.B_UPG", stop=lambda one: source.reads(one))
    assert leaves == []
    resolver = Resolver({}, [source], [])
    assert resolver.source_of(term) is source


def test_a_stored_rule_reads_back_as_the_code_it_was_stored_from() -> None:
    assert StatRule(inputs=[], statements=["a=1"], expression="a").code == "function _(){a=1;return a}"
    assert StatRule(inputs=[], statements=["a=1"], expression=None).code == "function _(){a=1}"


# ----------------------------------------------------------------------
# Resolving
# ----------------------------------------------------------------------

ROWS: dict[str, dict[str, Any]] = {
    "ItemRepo": {
        "TestObj13": {"displayName": "Viking Cap", "specific": {"misc1": "10% Mining Efficincy"}},
        "EquipmentHats1": {"displayName": "Plain Hat", "specific": {"misc1": "3% Drop Rate"}},
    },
    "EtcBonusRepo": {"10": {"id": 10, "bonus": "% MINING EFFICINCY"}},
    "PostOfficeBoxUpgradeRepo": {"Dwarven Supplies": {"name": "Dwarven Supplies", "bonuses": [
        {"bonusKey": "MinEffPct"}, {"bonusKey": "a"}, {"bonusKey": "MiningAFK"}]}},
    "AlchemyBubbleRepo": {
        "Power Cauldron: HEARTY DIGGY": {"cauldron": "Power Cauldron", "bonusKey": "MinEff"},
        "Vials: VOID VIAL": {"cauldron": "Vials", "bonusKey": "MinEff"},
    },
    "GameClassRepo": {"HUNTER": {"index": 21, "name": "HUNTER"}},
    "MonumentRewardRepo": {"0:0": {"monument": 0}, "0:1": {"monument": 0}},
}


def _resolver(*sources: Source) -> Resolver:
    return Resolver(ROWS, sources, [Working(call="getLOG", reason="arithmetic")])


def test_a_misc_stat_is_found_by_the_text_the_game_keys_it_under() -> None:
    # `EtcBonuses("10")` reads IDforETCbonus[10], "% MINING EFFICINCY", and the
    # items whose misc stat is that text. A "Mining" word match would also take
    # the Mining Statue, which this does not.
    source = Source(call="EtcBonuses", repository="ItemRepo", match="specific.misc1",
                    via_repository="EtcBonusRepo", via_match="id", via_value="bonus",
                    normalise="misc", evidence="e")
    _, rows = _resolver(source).rows(Term("call", "EtcBonuses", ("10",)))
    assert [one.key for one in rows] == ["TestObj13"]


def test_a_key_in_a_list_gives_the_rows_slot() -> None:
    source = Source(table="BoxRewards", repository="PostOfficeBoxUpgradeRepo",
                    match="bonuses[].bonusKey", evidence="e")
    _, rows = _resolver(source).rows(Term("table", "BoxRewards", ("MiningAFK",)))
    assert [(one.key, one.slot) for one in rows] == [("Dwarven Supplies", 2)]


def test_one_repository_holding_two_tables_is_read_one_table_at_a_time() -> None:
    # The bubbles and the vials share a repository and a key vocabulary: both
    # have `MinEff`. Unfiltered, Mining Efficiency's bubble term would list the
    # Void Vial twice, once as a bubble.
    bubbles = Source(table="AlchBubbles", repository="AlchemyBubbleRepo", match="bonusKey",
                     where="cauldron!=Vials", evidence="e")
    vials = Source(table="AlchVials", repository="AlchemyBubbleRepo", match="bonusKey",
                   where="cauldron=Vials", evidence="e")
    resolver = _resolver(bubbles, vials)
    assert [r.key for r in resolver.rows(Term("table", "AlchBubbles", ("MinEff",)))[1]] == [
        "Power Cauldron: HEARTY DIGGY"]
    assert [r.key for r in resolver.rows(Term("table", "AlchVials", ("MinEff",)))[1]] == [
        "Vials: VOID VIAL"]


def test_a_packed_key_is_unpacked_into_row_and_slot() -> None:
    source = Source(table="FamBonusQTYs", key_divisor=2, repository="GameClassRepo",
                    match="index", evidence="e")
    _, rows = _resolver(source).rows(Term("table", "FamBonusQTYs", (42,)))
    assert [(one.key, one.slot) for one in rows] == [("HUNTER", 0)]


def test_a_key_of_two_arguments_is_joined() -> None:
    source = Source(call="Holes", dispatch="MonumentROGbonuses", key=[1, 2],
                    repository="MonumentRewardRepo", match="#key", evidence="e")
    _, rows = _resolver(source).rows(Term("call", "Holes", ("MonumentROGbonuses", 0, 1)))
    assert [one.key for one in rows] == ["0:1"]


def test_a_computed_key_reads_no_row() -> None:
    source = Source(call="Holes", dispatch="MonumentROGbonuses", key=[1, 2],
                    repository="MonumentRewardRepo", match="#key", evidence="e")
    found, rows = _resolver(source).rows(Term("call", "Holes", ("MonumentROGbonuses", None, 1)))
    assert found is source and rows == []


def test_a_term_two_tables_hold_is_read_in_each_by_its_own_keys() -> None:
    # MainframeBonus below 100 is the lab board; from 100 it is the jewels.
    rows: dict[str, dict[str, dict[str, Any]]] = {
        "LabBonusRepo": {"Animal Farm": {"number": 0}},
        "LabJewelRepo": {"Amethyst Rhinestone": {"name": "A"}, "Second": {"name": "B"}}}
    board = Source(call="MainframeBonus", key_max=100, repository="LabBonusRepo",
                   match="number", evidence="e")
    jewel = Source(call="MainframeBonus", key_min=100, key_offset=100,
                   repository="LabJewelRepo", match="#position", evidence="e")
    resolver = Resolver(rows, [board, jewel], [])
    assert [r.key for r in resolver.rows(Term("call", "MainframeBonus", (0,)))[1]] == ["Animal Farm"]
    assert [r.key for r in resolver.rows(Term("call", "MainframeBonus", (101,)))[1]] == ["Second"]


def test_a_working_term_is_known_not_to_be_a_source() -> None:
    resolver = _resolver()
    assert resolver.is_working(Term("call", "getLOG", (None,)))
    assert resolver.source_of(Term("call", "getLOG", (None,))) is None


def test_every_source_in_the_file_has_evidence_and_a_repository() -> None:
    sources, working = bonus_terms()
    assert sources and working
    for one in sources:
        assert one.evidence.strip() and one.repository
    # A term may read several tables (DungeonStats sums the passives and the
    # RNG items), or one table by either of two arguments (NinjaBonus's charm
    # number); one table described twice by the same argument is a duplicate.
    described = [(one.call, one.table, one.dispatch, one.prefix, str(one.key), one.key_min, one.key_max,
                  one.repository, one.rule, one.where) for one in sources]
    assert len(described) == len(set(described)), "a term is described twice"


def test_an_entry_with_no_evidence_is_refused(monkeypatch: pytest.MonkeyPatch) -> None:
    import idleonwikibot.core.bonuses.resolve as resolve

    monkeypatch.setattr(resolve, "load", lambda name: {"source": [{"call": "X", "repository": "R"}]})
    with pytest.raises(ValueError):
        resolve.bonus_terms()


# ----------------------------------------------------------------------
# The facts
# ----------------------------------------------------------------------

BUNDLE = (
    'q._customBlock_SkillStats=function(e,t){'
    'if("MiningEfficiency"==e)return k._customBlock_GetTalentNumber(1,85);'
    'if("AFKmine"==e){a.engine.getGameAttribute("DNSM").h.AFK=1;}'
    'return 0};'
    'q._customBlock_CritChance=function(e){return w._customBlock_EtcBonuses("23")};'
    'q._customBlock_StarThing=function(){'
    f'if(D.contains({DNSM}.h.StarSignsDL,"4")){{var B={DNSM}.h.StarSigns,'
    f'x=5+c.asNumber({DNSM}.h.StarSigns.h.MiningEff);B.h.MiningEff=x;'
    f'C=20+c.asNumber({DNSM}.h.StarSigns.h.MultiOre)}}'
    'return 0};'
)


def test_every_branch_of_a_stat_block_is_stored() -> None:
    source = BUNDLE.encode()
    bodies = function_bodies(parse(source).root_node, source)
    rules, refused = block_rules(bodies["SkillStats"], source, "SkillStats")
    assert set(rules) == {"MiningEfficiency", "AFKmine"} and refused == {}
    assert "GetTalentNumber(1,85)" in str(rules["MiningEfficiency"])


def test_a_branch_that_sets_values_is_kept_without_an_expression() -> None:
    # The away gains write into DNSM and return nothing. Refusing them would
    # lose every AFK stat; reading a returned value from them would invent one.
    source = BUNDLE.encode()
    bodies = function_bodies(parse(source).root_node, source)
    rules, _ = block_rules(bodies["SkillStats"], source, "SkillStats")
    assert table(rules, "AFKmine")["expression"] is None


def test_a_block_without_a_dispatch_is_one_rule_under_its_own_name() -> None:
    source = BUNDLE.encode()
    bodies = function_bodies(parse(source).root_node, source)
    rules, _ = block_rules(bodies["CritChance"], source, "CritChance")
    assert list(rules) == ["CritChance"]


def test_the_fact_names_a_missing_block_and_keeps_the_rest() -> None:
    source = BUNDLE.encode()
    record = STAT_FORMULAS.read(parse(source).root_node, source)
    assert set(table(record, "blocks")) == {"SkillStats", "CritChance"}
    assert "AFKgains" in table(record, "refused")


def test_a_star_signs_keys_are_read_in_its_bonuses_order() -> None:
    source = BUNDLE.encode()
    record = table(STAR_SIGN_KEYS.read(parse(source).root_node, source))
    assert record["signs"] == {"4": ["MiningEff", "MultiOre"]}


def test_a_star_signs_key_read_by_a_quoted_name_is_kept() -> None:
    # Breedabilli adds to StarSigns.h["57a"] and ["57b"]: a key starting with a
    # digit is written quoted, and was missed, so its sign fed no stat.
    source = (f'function f(){{if(D.contains({DNSM}.h.StarSignsDL,"57")){{var T={DNSM}.h.StarSigns,'
              f'M=35+c.asNumber({DNSM}.h.StarSigns.h["57a"]);T.h["57a"]=M;'
              f'var S=15+c.asNumber({DNSM}.h.StarSigns.h["57b"])}}return 0}}').encode()
    assert table(STAR_SIGN_KEYS.read(parse(source).root_node, source))["signs"] == {"57": ["57a", "57b"]}


def test_no_star_sign_block_refuses_the_fact() -> None:
    source = b"function f(){return 1}"
    with pytest.raises(FactNotFound):
        STAR_SIGN_KEYS.read(parse(source).root_node, source)


# ----------------------------------------------------------------------
# The repository, on 1.22
# ----------------------------------------------------------------------


@pytest.fixture(scope="module")
def mining(cut: Callable[..., Version]) -> Any:
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    return StatBonusRepo.load(cut()).require("SkillStats.MiningEfficiency")


def test_mining_efficiency_reaches_the_rows_the_wikis_list_names(mining: Any) -> None:
    # The wiki's "Mining Power & Efficiency" list, read 2026-10-05: each of
    # these is a term of the game's formula. Big Pick is not (an active skill),
    # and the Mining Statue feeds Mining Power, which the formula includes.
    names = {one.name for one in mining.grants}
    assert {"Brute Efficiency", "Copper Collector", "Tool Proficiency", "Iron Ore Card",
            "Void Ore Card", "Viking Cap", "Mining Overalls", "Cavern Trekkers",
            "Rough Rockers", "Golden Peanut", "Dwarfo Beardus", "Pickaxe Stamp",
            "Cool Diggy Tool Stamp", "Dwarven Supplies"} <= names
    assert "TotalStats.Mining_Power" in mining.includes


def test_mining_efficiency_reaches_what_the_wikis_list_leaves_out(mining: Any) -> None:
    # The other direction: sources the formula reads and the list does not
    # name. A list built by hand misses these; a list built by matching words
    # misses the ballot, whose text says "Mining EXP gain and Mining Efficiency"
    # only on a row the word route never reached.
    terms = {one.term for one in mining.grants}
    assert {"GetTalentNumber(1, 142)", "GetSetBonus('COPPER_SET', 'Bonus', 0, 0)",
            "Summoning('VotingBonusz', 7, 0)", "RiftStuff('RiftSkillBonus,0', 1)",
            "Holes('MonumentROGbonuses', 0, 0)"} <= terms


def test_a_bubble_and_a_vial_with_one_key_are_each_read_once(mining: Any) -> None:
    by_term = {(one.term, one.name) for one in mining.grants}
    assert ("DNSM.AlchBubbles['MinEff']", "HEARTY DIGGY") in by_term
    assert ("DNSM.AlchVials['MinEff']", "VOID VIAL") in by_term
    assert ("DNSM.AlchBubbles['MinEff']", "VOID VIAL") not in by_term


def test_a_rows_text_is_the_field_that_states_the_effect_this_term_reads() -> None:
    # An item read for its misc stat says the misc stat, not its description;
    # a post office box's bonus is the slot's own line.
    etc = Source(call="EtcBonuses", repository="ItemRepo", match="specific.misc1",
                 via_repository="EtcBonusRepo", via_match="id", via_value="bonus",
                 normalise="misc", text="#match", evidence="e")
    box = Source(table="BoxRewards", repository="PostOfficeBoxUpgradeRepo",
                 match="bonuses[].bonusKey", text="bonuses[].bonusKey", evidence="e")
    resolver = _resolver(etc, box)
    assert [r.text for r in resolver.rows(Term("call", "EtcBonuses", ("10",)))[1]] == [
        "10% Mining Efficincy"]
    assert [r.text for r in resolver.rows(Term("table", "BoxRewards", ("MiningAFK",)))[1]] == [
        "MiningAFK"]


def test_a_term_in_a_percent_factor_is_told_from_an_added_one() -> None:
    # TotalStats("AGI") is (flat terms) * (1 + (percent terms)/100): which half a
    # bonus is in comes from where it sits in the game's arithmetic, never from
    # a "%" in its text.
    from idleonwikibot.core.bonuses.terms import code_percent

    code = ("function _(){return (1+(k._customBlock_GetTalentNumber(1,368)+w._customBlock_EtcBonuses(\"25\"))/100)"
            "*(m._customBlock_StampBonusOfTypeX(\"BaseAGI\")+2*p._customBlock_AchieveStatus(3))}")
    assert {str(one) for one in code_percent(code)} == {"GetTalentNumber(1, 368)", "EtcBonuses('25')"}


def test_an_unnamed_rule_a_stat_reads_gives_its_rows_to_the_stat(
    cut: Callable[..., Version],
) -> None:
    # Drop Rate reads Holes2("Cglunko_DR"), a piece of its own formula with no
    # name of its own: its Cove upgrades are Drop Rate's rows. LUK is a stat of
    # its own and stays an include.
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    drop = StatBonusRepo.load(cut()).require("TotalStats.Drop_Rarity")
    assert any(one.via == "Holes2.Cglunko_DR" for one in drop.grants)
    assert all(one.where == "cavern 17" for one in drop.grants if one.via == "Holes2.Cglunko_DR")
    assert "TotalStats.LUK" in drop.includes
    assert not any(one.startswith(("Holes2.", "Breeding.")) for one in drop.includes)


MAP = 'a.engine.getGameAttribute("CurrentMap")'
CAVERN = 'a.engine.getGameAttribute("Holes")[0][a.engine.getGameAttribute("GetPlayersUsernames").indexOf(a.engine.getGameAttribute("UserInfo")[0])]'


def _places(body: str) -> dict[str, list[str]]:
    found = rule_places("function _(){" + body + "}")
    out: dict[str, list[str]] = {}
    for term, places in found.terms.items():
        for place in places:
            out.setdefault(str(place) if place else "", []).append(str(term))
    return out


def test_a_dungeon_branch_replaces_the_stat_and_the_other_side_counts_everywhere_else() -> None:
    found = rule_places(
        "function _(){return -1!=p._customBlock_Dungon()?p._customBlock_DungeonStat(\"FOODHP\")"
        ":q._customBlock_GoldFoodBonuses(\"HealthFoods\")+w._customBlock_EtcBonuses(\"9\")}")
    assert {str(term): [str(one) for one in places] for term, places in found.terms.items()} == {
        "DungeonStat('FOODHP')": ["dungeon"],
        "GoldFoodBonuses('HealthFoods')": ["None"],
        "EtcBonuses('9')": ["None"],
    }
    assert found.replaces == {Place("dungeon"): True}


def test_a_cavern_overwriting_the_total_replaces_it() -> None:
    # Drop Rate's shape: the total is written, then overwritten in The Cove by
    # a value that does not read it.
    t = f"{DNSM}.h.TotStatMAP"
    found = rule_places(
        f"function _(){{return t={t},i=w._customBlock_EtcBonuses(\"2\")+w._customBlock_CardBonusREAL(10),t.h[e]=i,"
        f"216=={MAP}&&17=={CAVERN}&&(t={t},i=m._customBlock_Holes2(\"Cglunko_DR\",0,0),t.h[e]=i),{t}.h[e]}}")
    assert found.replaces == {Place("cavern", 17): True}
    assert [str(one) for one in found.terms[Term("call", "Holes2", ("Cglunko_DR", 0, 0))]] == ["cavern 17"]


def test_a_branch_per_world_adds_and_says_its_maps() -> None:
    found = rule_places(
        f"function _(){{return {DNSM}.h.KpKDumm=0,100<={MAP}&&150>{MAP}?(s={DNSM},r=w._customBlock_EtcBonuses(\"68\"),"
        f"s.h.KpKDumm=r):50<={MAP}&&100>{MAP}&&(s={DNSM},r=w._customBlock_EtcBonuses(\"70\"),s.h.KpKDumm=r),"
        f"300<={MAP}?{DNSM}.h.KpKDumm2=0:(s={DNSM},r=k._customBlock_GetTalentNumber(1,141),s.h.KpKDumm2=r),"
        f"1+(c.asNumber({DNSM}.h.KpKDumm)+c.asNumber({DNSM}.h.KpKDumm2)+w._customBlock_EtcBonuses(\"96\"))/100}}")
    terms = {str(term): [str(one) for one in places] for term, places in found.terms.items()}
    assert terms["EtcBonuses('68')"] == ["maps 100-150"]
    assert terms["EtcBonuses('70')"] == ["maps 50-100"]
    assert terms["GetTalentNumber(1, 141)"] == ["maps 0-300"]
    assert terms["EtcBonuses('96')"] == ["None"]
    assert not any(found.replaces.values())


def test_a_return_under_a_map_fixes_the_stat_there() -> None:
    found = rule_places(
        f"function _(){{if(43=={MAP})return 10;;return w._customBlock_EtcBonuses(\"31\")+w._customBlock_CardBonusREAL(5)}}")
    assert found.replaces == {Place("map", 43): True}
    assert found.fixed == {Place("map", 43): 10.0}


def test_a_hit_on_a_boss_is_a_target_not_a_place() -> None:
    found = rule_places(
        "function _(){return r=a.engine.getGameAttribute(\"MonsterDefinitionsGET\"),"
        "-1!=(\"\"+h.string(r.h[_].h.SpecialType)).indexOf(\"a\")&&(i=k._customBlock_StampBonusOfTypeX(\"BossDmg\")),i}")
    assert found.targets == {Term("call", "StampBonusOfTypeX", ("BossDmg",)): "boss"}
    assert found.replaces == {}


def test_a_guard_the_code_cannot_split_says_nothing_about_a_place() -> None:
    # A negated `&&` is an `||`: neither part holds on its own.
    found = rule_places(
        f"function _(){{return 100<={MAP}&&150>{MAP}?0:w._customBlock_EtcBonuses(\"2\")}}")
    assert [str(one) for one in found.terms[Term("call", "EtcBonuses", ("2",))]] == ["None"]


def test_places(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    repo = StatBonusRepo.load(cut())
    drop = repo.require("TotalStats.Drop_Rarity")
    places = {one.id: one for one in drop.places}
    assert places["cavern 17"].name == "The Cove" and places["cavern 17"].replaces
    assert {one.repository for one in drop.grants if one.where == "cavern 17"} == {"CoveUpgradeRepo"}
    assert places["dungeon"].replaces and places["dungeon"].includes == ["TotalStats.LUK"]
    crit = {one.id: one for one in repo.require("CritChance.CritChance").places}
    assert crit["map 43"].name == "The Royal Castle" and crit["map 43"].fixed == 10
    kills = {one.id: one for one in repo.require("ArbitraryCode.KillPerKill").places}
    assert {"maps 50-100", "maps 300-350", "maps 0-300"} <= set(kills)
    assert not any(one.replaces for one in kills.values())


def test_a_curve_is_the_games_scaling() -> None:
    from idleonwikibot.models._core.common.level_curve import LevelCurve
    from idleonwikibot.models._core.formula import evaluate

    # The game's add with an x2, and reduce, at three levels.
    rising = LevelCurve.of_scaling("add", 1, 0.02)
    assert rising is not None and rising.kind == "addRising"
    assert all(abs(rising.at(level) - evaluate("add", 1, 0.02, level)) < 1e-9 for level in (1, 10, 100))
    falling = LevelCurve.of_scaling("reduce", 600, 2)
    assert falling is not None and falling.at(10) == 580


def test_the_repositories_hold_the_bonus_curves(cut: Callable[..., Version]) -> None:

    loader = Loader.for_version(cut())
    prayer = loader.get(WorshipPrayerRepo).as_list[1]
    # prayersReal: round(q * max(1, 1 + (level - 1) / 10)).
    assert prayer.bonus_curve is not None and prayer.curse_curve is not None
    assert abs(prayer.bonus_curve.at(11) - prayer.base_quantity * 2) < 1e-9
    gem = loader.get(SneakingItemRepo).by_key["NjGem0"]
    assert isinstance(gem, SneakingGemstone) and gem.bonus_curve is not None and gem.bonus_curve.kind == "decay"
    assert all(one.bonus_curve is not None for one in loader.get(CompassUpgradeRepo).as_list)


# ----------------------------------------------------------------------
# What a rule stores instead of returns
# ----------------------------------------------------------------------


def test_the_talents_that_raise_a_max_level_are_a_stat_of_their_own(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    repo = StatBonusRepo.load(cut())
    raised = repo.require("TotalTalentPoints.TotalTalentPoints#SkillLevelsMAX")
    points = repo.require("TotalTalentPoints.TotalTalentPoints")
    assert raised.name == "Talent Max Level"
    by_name = {(one.name, one.into_name) for one in raised.grants}
    assert {("STR Summore", "Fist of Rage"), ("Beefy Bottles", "Critikill"),
            ("Buncha Banana", "Toilet Paper Postage"), ("Quest KAPOW!", "Quest KAPOW!")} <= by_name
    assert len(raised.grants) == 21
    # None of them adds a point, and the bubbles that give the tabs points stay.
    left = {one.name for one in points.grants}
    assert not left & {one.name for one in raised.grants}
    assert {"FAST BOI TALENT", "BUFF BOI TALENT", "SMART BOI TALENT"} <= left


# ----------------------------------------------------------------------
# Branches chosen by a number
# ----------------------------------------------------------------------

NUMBERED = (
    'x._customBlock_ExpMulti=function(e){if(0==e){var t=1;return t+w._customBlock_EtcBonuses("4")}'
    'return 9==e?m._customBlock_Summoning("WinBonus",23,0):'
    '(a.engine.getGameAttribute("DNSM").h.Z=0,1==e?x._customBlock_SkillStats("MiningEXPmulti"):'
    '5==e?1+k._customBlock_StampBonusOfTypeX("AlchExp")/100:1)};'
    'x._customBlock_ForgeStats=function(e){return 0==e?a.engine.getGameAttribute("FurnaceLevels")[0]:'
    '2==e?5*c.asNumber(a.engine.getGameAttribute("FurnaceLevels")[2])+30*x._customBlock_RunCodeOfTypeXforThingY("CardLv","Godshard")+100:1};'
)


def test_a_block_chosen_by_a_number_has_one_rule_per_number() -> None:
    from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import numeric_branches

    source = NUMBERED.encode()
    bodies = function_bodies(parse(source).root_node, source)
    exp = numeric_branches(bodies["ExpMulti"], source)
    assert set(exp) == {"0", "9", "1", "5"}
    # The statements a comma sequence holds run for the links after it.
    assert exp["5"]["statements"] == ['a.engine.getGameAttribute("DNSM").h.Z=0']
    assert "AlchExp" in str(exp["5"]["expression"]) and "AlchExp" not in str(exp["1"]["expression"])
    forge = numeric_branches(bodies["ForgeStats"], source)
    assert set(forge) == {"0", "2"} and "Godshard" in str(forge["2"]["expression"])


def test_a_call_with_a_number_names_the_branch_it_asks_for() -> None:

    formulas = Formulas(rules={"ExpMulti.5": StatRule(inputs=[], statements=[], expression="1")})
    assert formulas.reference(Term("call", "ExpMulti", (5.0,))) == "ExpMulti.5"
    assert formulas.reference(Term("call", "ExpMulti", (None,))) is None


def test_exp_and_forge_stats_are_split_by_branch(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    repo = StatBonusRepo.load(cut())
    alchemy = repo.require("ExpMulti.5")
    assert alchemy.name == "Alchemy EXP"
    assert {"Brainstew Stamps", "Happy Dude", "Cauldron"} <= {one.name for one in alchemy.grants}
    classes = {one.name for one in repo.require("ExpMulti.0").grants}
    assert not classes & {one.name for one in alchemy.grants}
    speed = {one.name for one in repo.require("ForgeSpeeed.ForgeSpeeed").grants}
    bars = {one.name for one in repo.require("ForgeEtcDetails.BarsMade").grants}
    assert {"Crude Oil", "Radioactive Waste", "Godshard Ore Card"} <= speed
    assert {"Toxic Sludge", "Magma Barrel", "Plasma Barrel"} <= bars
    assert "Crude Oil" not in bars and "Toxic Sludge" not in speed


def test_what_every_skills_away_gain_shares_is_a_stat_of_its_own(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    repo = StatBonusRepo.load(cut())
    shared = repo.require("AFKgainrates.AllSkills")
    assert shared.name == "All Skill AFK Gains"
    terms = {one.term for one in shared.grants}
    # The Mining branch reads the shared total and adds its own terms to it.
    mining = {one.term for one in repo.require("AFKgainrates.Mining").grants}
    assert terms <= mining and mining - terms
    assert "ArcadeBonus(6)" in terms and "DNSM.AlchBubbles['MinFshAFK']" not in terms
    assert "DNSM.AlchBubbles['MinFshAFK']" in mining


def test_what_the_game_sums_over_what_is_worn_is_one_bonus_per_item(cut: Callable[..., Version]) -> None:
    from idleonwikibot.models.items.worn_stat import WornTotal
    from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

    repo = StatBonusRepo.load(cut())
    strength = [one for one in repo.require("TotalStats.STR").grants if one.equipment]
    names = {one.name for one in strength}
    assert {"Farmer Brim", "Demon Horns"} <= names
    assert all(one.equipment == "STR" and one.stacks for one in strength)
    # Bags and obols are not worn in the rows the loop sums; the obols have a list of their own.
    assert not {one.key for one in strength} & {"InvBag1", "ObolBronzeEXP"}
    # Weapon Power's worn total holds no dungeon item (Dung Power's) and no cosmetic replica.
    power = [one for one in repo.require("TotalStats.Weapon_Power").grants if one.term.startswith(f"{WornTotal.WORN}[")]
    assert power and all(one.stacks == ["multiplier"] and "Dung" not in one.key and "Replica" not in one.key for one in power)
