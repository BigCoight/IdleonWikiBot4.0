"""Super talents: which talents the game refuses, the unlock some wait for, and the page that lists them.

The bundle here is the talent tests and the unlock in the minifier's spelling, written for the test;
the build's own answers are checked on the newest build.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest
from pydantic import BaseModel, Field

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.new_account import build_profile
from idleonwikibot.core.logic.rule_environment import (
    Build,
    Environment,
    GameValue,
)
from idleonwikibot.core.wiki.blocks import holds
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.talents.super_talent_unlock import SUPER_TALENT_UNLOCK
from idleonwikibot.facts.talents.super_talents import SUPER_TALENTS
from idleonwikibot.models.talents.super_talent_unlock import SuperTalentUnlockRead
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.talents.super_talent import SuperTalent
from idleonwikibot.repos.talents.super_talent_unlock_repo import SuperTalentUnlockRepo
from idleonwikibot.repos.talents.talent_tree_repo import TalentTreeRepo
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.subjects.talents.super_talents import SuperTalents

BUNDLE = b"""
var Q={};
Q._customBlock_RunCodeOfTypeXforThingY=function(e,t){if("TalentBannedforAllLV"==e)return 4<=c.asNumber(t)&&6>=c.asNumber(t)||9==c.asNumber(t)?1:0;if("IsRGsuperAllowed"==e)return 1<=m._customBlock_RoyalG("ArmoryUpgBonus",7,0)?1:0;return 0};
Q._customBlock_Thingies=function(e,t,i){if("SuperTalentPTS_LVgiven"==e)return Math.round(50+m._customBlock_Thingies("LegendPTS_bonus",7,0));if("SuperTalentPTS_totaltospend"==e)return Math.min(20,Math.floor(Math.max(0,c.asNumber(a.engine.getGameAttribute("Lv0")[0])-400)/100));if("SuperTalentPTS_unlockedstatus"==e)return 1<=m._customBlock_Thingies("LegendPTS_bonus",39,0)?1:0;return 0};
Q.click=function(){(1==x._customBlock_RunCodeOfTypeXforThingY("TalentBannedforAllLV",""+this._SkillIconSelected)||20<=this._SkillIconSelected&&22>=this._SkillIconSelected&&0==x._customBlock_RunCodeOfTypeXforThingY("IsRGsuperAllowed","a"))&&(this._dummytext="x")};
"""


def _no_section(name: str) -> GameValue:
    """The test build holds no section."""
    raise KeyError(name)


class _Inner(BaseModel):
    real: bool


class _Holder(BaseModel):
    flag: bool
    inner: _Inner


class _Row(BaseModel):
    id: int


class _Rows(BaseModel):
    rows: list[_Row]


class _Tables(BaseModel):
    banned: _Rows
    needs_unlock: _Rows


class _Page(BaseModel):
    """The part of the data page these tests read."""

    tables: _Tables = Field(alias="_tables")


def _unlock() -> SuperTalentUnlockRead:
    return SUPER_TALENT_UNLOCK.validate(SUPER_TALENT_UNLOCK.read(parse(BUNDLE).root_node, BUNDLE))


@pytest.fixture(scope="module")
def rules() -> Rules:
    return SUPER_TALENTS.validate(SUPER_TALENTS.read(parse(BUNDLE).root_node, BUNDLE))


@pytest.fixture(scope="module")
def environment() -> Environment:
    return Environment(Build(_no_section, frozenset(), build_profile(None, [])), calls={})


def test_the_unlock_names_its_upgrade_and_level() -> None:
    read = _unlock()
    assert (read.upgrade, read.level) == (7, 1)


def test_the_ban_holds_for_the_numbers_it_names(rules: Rules, environment: Environment) -> None:
    banned = rules.rule("banned")
    assert [t for t in range(12) if banned.holds(environment, {"t": t})] == [4, 5, 6, 9]


def test_the_guardian_test_reads_the_talent_as_the_screen_binds_it(rules: Rules) -> None:
    guardian = rules.rule("guardian")
    assert guardian.inputs == () and "this._SkillIconSelected" in guardian.expression
    assert "IsRGsuperAllowed" in guardian.expression


def test_a_test_answering_true_or_false_holds_as_it_says(rules: Rules, environment: Environment) -> None:
    guardian = rules.rule("guardian")
    plain = type(guardian)(name="test", inputs=(), statements=(), expression="20<=this._SkillIconSelected&&22>=this._SkillIconSelected")
    assert [t for t in (19, 20, 22, 23) if plain.holds(environment, {"this._SkillIconSelected": t})] == [20, 22]


def test_every_talent_is_answered_and_none_is_both_banned_and_locked(newest: Callable[[], Version]) -> None:
    build = newest()
    rows = SuperTalent.load(build).as_list
    assert rows and all(one.banned is not None and one.needs_unlock is not None for one in rows)
    assert any(one.banned for one in rows) and any(one.needs_unlock for one in rows)
    assert not any(one.banned and one.needs_unlock for one in rows)


def test_the_unlock_is_an_armory_upgrade(newest: Callable[[], Version]) -> None:
    build = newest()
    unlock = SuperTalentUnlockRepo.load(build).as_list
    names = {str(one.name) for one in ArmoryUpgradeRepo.load(build).as_list}
    assert len(unlock) == 1 and unlock[0].upgrade_name in names and unlock[0].level >= 1


def test_the_page_lists_exactly_the_answered_talents(newest: Callable[[], Version]) -> None:
    build = newest()
    page = _Page.model_validate_json(SuperTalents(Source.for_version(build), build.version).page().text)
    rows = SuperTalent.load(build).as_list
    assert [one.id for one in page.tables.banned.rows] == [one.id for one in rows if one.banned and one.detail.real]
    assert [one.id for one in page.tables.needs_unlock.rows] == [one.id for one in rows if one.needs_unlock and one.detail.real]


def test_a_real_talent_has_a_name_and_a_blank_number_has_none(newest: Callable[[], Version]) -> None:
    rows = SuperTalent.load(newest()).as_list
    assert all(one.name for one in rows if one.detail.real)
    assert any(not one.detail.real for one in rows)


def test_a_table_keeps_the_rows_whose_every_field_holds() -> None:
    held = _Holder(flag=True, inner=_Inner(real=False))
    assert holds(held, "flag") and not holds(held, "inner.real") and not holds(held, "flag.real")


def test_a_talent_takes_the_first_tab_laying_it_out(newest: Callable[[], Version]) -> None:
    build = newest()
    first: dict[int, tuple[str, bool]] = {}
    for tree in TalentTreeRepo.load(build).as_list:
        for talent in tree.talents:
            first.setdefault(talent.id, (tree.name, tree.special))
    rows = {one.id: one for one in SuperTalent.load(build).as_list}
    assert first and all((rows[id].special, str(rows[id].tab).lower()) == (special, name.lower()) for id, (name, special) in first.items())
