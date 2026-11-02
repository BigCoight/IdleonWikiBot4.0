"""Reads the code never fills, and the vault upgrades whose reads disagree with their text."""

from __future__ import annotations

from collections.abc import Callable

import pytest
from tree_sitter import Node

from idleonwikibot.core.bonuses.scales import term_scales
from idleonwikibot.core.bonuses.terms import Term, code_terms
from idleonwikibot.core.bonuses.text_effect import (
    EXTRA,
    PART,
    SUMMED,
    UNREAD,
    Mismatch,
    mismatches,
    vault_reads,
)
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    FactNotFound,
    pointed,
    remembering,
)
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.facts.account.upgrade_vault.upgrade_vault_reads import (
    UPGRADE_VAULT_READS,
)
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.talents.talent_computed_lists import TALENT_COMPUTED_LISTS
from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

DNSM = 'a.engine.getGameAttribute("DNSM").h'


def test_a_table_read_keeps_its_literal_indexes_up_to_the_first_computed_one() -> None:
    terms = code_terms(f"function _(){{return {DNSM}.CalcTalentMAP.h[42][9] + {DNSM}.CalcTalentMAP.h[43][r]}}")
    assert terms == [Term("table", "CalcTalentMAP", (42, 9)), Term("table", "CalcTalentMAP", (43,))]


def test_a_term_multiplied_by_a_number_has_it_as_its_scale() -> None:
    scales = term_scales("function _(){return 1 + (.4 * m._customBlock_B(10) + m._customBlock_C(1)) / 100}")
    assert scales == {Term("call", "B", (10,)): {0.4}, Term("call", "C", (1,)): {1.0}}


FILL = (f"function f(){{{DNSM}.CalcTalentMAP=new l;var i=[];{DNSM}.CalcTalentDLz=i;"
        f"for(var s=0;{{n}}>s;)s++,{DNSM}.CalcTalentDLz.push(0);"
        f"{DNSM}.CalcTalentMAP.h[42]={DNSM}.CalcTalentDLz;{DNSM}.CalcTalentMAP.h[31]=0}}")


def _whole(code: str) -> tuple[Node, bytes]:
    raw = code.encode()
    return pointed(parse(raw), raw, WHOLE_FILE, None), raw


def test_a_talent_stored_as_a_list_a_loop_fills_has_the_loop_s_length() -> None:
    with remembering():
        assert TALENT_COMPUTED_LISTS.read(*_whole(FILL.replace("{n}", "9"))) == {"lengths": {"42": 9}}


def _vault_code(*reads: str) -> str:
    return "".join(f"w._customBlock_F{at}=function(){{return {one}}};" for at, one in enumerate(reads))


def test_vault_reads_name_their_upgrades_and_the_screen_reads_by_a_computed_index() -> None:
    with remembering():
        record = UPGRADE_VAULT_READS.read(*_whole(_vault_code(
            'x*(1+.4*m._customBlock_Summoning("VaultUpgBonus",10,0)/100)',
            'm._customBlock_Summoning("VaultUpgBonus",Math.round(s+t),0)')))
    assert table(record, "reads") == {"10": ['x*(1+.4*m._customBlock_Summoning("VaultUpgBonus",10,0)/100)']}


def test_vault_reads_by_computed_indexes_in_two_places_refuse() -> None:
    with remembering(), pytest.raises(FactNotFound, match="computed index"):
        UPGRADE_VAULT_READS.read(*_whole(_vault_code(
            'm._customBlock_Summoning("VaultUpgBonus",1,0)', 'm._customBlock_Summoning("VaultUpgBonus",e,0)',
            'm._customBlock_Summoning("VaultUpgBonus",t,0)')))


def _upgrade(text: str, reads: list[str] | None, extra: list[list[float]] | None = None) -> VaultUpgrade:
    row = VaultUpgrade.from_row(["Up", "8", "1.025", "0", "500", "1", "0", "0", "0", text, "_"])
    row.extra_levels, row.reads = extra, reads
    return row


def _kinds(found: list[Mismatch]) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for one in found:
        out.setdefault(one.key, set()).add(one.kind)
    return out


def test_vault_upgrades_are_judged_by_where_the_code_reads_them() -> None:
    vb = 'm._customBlock_Summoning("VaultUpgBonus",{},0)'
    upgrades = {
        0: _upgrade("+{% Dog", []),
        1: _upgrade("+{% more damage", [f"x*(1+(.4*{vb.format(1)}+k._customBlock_C(2))/100)"]),
        2: _upgrade("}x more DEF", [f"x*(1+({vb.format(2)}+k._customBlock_C(2)+k._customBlock_D(1))/100)"]),
        3: _upgrade("}x more Coins", [f"x*(1+{vb.format(3)}/100)"], [[1, 25], [1, 50]]),
        4: _upgrade("+{% Dog", None),
    }
    found = vault_reads(upgrades, {"C(2)": "Card"})
    assert _kinds(found) == {"0": {UNREAD}, "1": {PART}, "2": {SUMMED}, "3": {EXTRA}}
    summed = next(one for one in found if one.kind == SUMMED)
    assert "Card and 1 other bonus" in mismatch_note(summed)
    assert "0.4 × this bonus" in mismatch_note(next(one for one in found if one.kind == PART))
    note = mismatch_note(next(one for one in found if one.kind == EXTRA))
    assert "1 more a level past level 25 and 1 more a level past level 50" in note


def test_a_multiplier_summed_with_other_rows_in_the_flow_is_reported_with_them() -> None:
    def grant(key: str, text: str) -> StatBonusGrant:
        return StatBonusGrant(repository="R", key=key, name=key.upper(), term=f"One({key})", text=text,
                              stacks=["percent group"], group="S@1")

    stat = StatBonus(id="Stats.Def", name="Def", grants=[grant("a", "}x more DEF"), grant("b", "+{% DEF")])
    found = [one for one in mismatches([stat]) if one.kind == SUMMED]
    assert [(one.key, one.reaches) for one in found] == [("a", ("B",))]


def test_no_flow_grant_reads_a_computed_list_past_its_end(newest: Callable[[], Version]) -> None:
    repo = StatBonusRepo(newest())
    lengths = repo.fact(TALENT_COMPUTED_LISTS)
    if lengths is None:
        pytest.skip("no talent_computed_lists record on this build")
    read = [(stat.id, grant.key, grant.term.removeprefix("DNSM.CalcTalentMAP[").rstrip("]").split(", "))
            for stat in repo.as_list for grant in stat.grants if grant.term.startswith("DNSM.CalcTalentMAP[")]
    past = [one for one in read if len(one[2]) > 1 and one[1] in lengths.lengths
            and int(one[2][1]) >= lengths.lengths[one[1]]]
    assert past == []
