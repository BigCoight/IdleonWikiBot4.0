"""The Upgrade Vault's bonus and cost rules, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the repository and the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing
from idleonwikibot.facts.account.upgrade_vault.upgrade_vault_rules import (
    UPGRADE_VAULT_RULES,
)
from idleonwikibot.models._core.tiered_upgrade import VaultUpgrade
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.plumbing.rules.vault_most_facts import VaultMostFacts
from idleonwikibot.subjects.account.upgrade_vault import UpgradeVault

LV = 'c.asNumber(a.engine.getGameAttribute("UpgVault")[Math.round(t)])'
UV = 'c.asNumber(a.engine.getGameAttribute("CustomLists").h.UpgradeVault[0|t][5])'


def mastery(m: int) -> str:
    return f'(1+m._customBlock_Summoning("VaultUpgBonus",{m},0)/100)'


def rules(tests: str) -> bytes:
    bonus = (
        f'if("VaultUpgBonus"==e)return-1==c.getCurrentSceneName().indexOf("Tutorial")?32==t||1==t||999==t?{LV}*{UV}'
        f":0==t?({LV}*{UV}+(Math.max(0,{LV}-25)+2*Math.max(0,{LV}-50)))*{mastery(32)}"
        f":{tests}:0;"
    )
    cost = f'if("VaultUpgCost"==e)return Math.pow(1.1,Math.max(0,t-61))*{LV};'
    return f"function b(e,t){{{bonus}{cost}}}".encode()


def test_the_groups_the_tiers_and_the_cost_growth_are_read() -> None:
    source = rules(f"32>t?{LV}*{UV}*{mastery(32)}:61>t?{LV}*{UV}*{mastery(61)}:0")
    assert UPGRADE_VAULT_RULES.read(parse(source).root_node, source) == {
        "plain": [1, 32],
        "special": {"0": {"mastery": 32, "extra": [[1.0, 25.0], [2.0, 50.0]], "every": None}},
        "ranges": [[32, 32], [61, 61]],
        "cost_growth": 1.1,
        "cost_growth_after": 61,
    }


def test_a_test_that_is_not_a_position_is_refused() -> None:
    source = rules(f"t<5?{LV}*{UV}:0")
    with pytest.raises(FactNotFound):
        UPGRADE_VAULT_RULES.read(parse(source).root_node, source)


def test_draws_every_cost_and_mastery(cut: Callable[..., Version]) -> None:
    version = cut()
    rows = [one for one in VaultUpgradeRepo.load(version).as_list if isinstance(one, VaultUpgrade)]
    # Blue, green and red: the upgrades Vault Mastery I, II and III boost.
    assert [sum(1 for one in rows if one.mastery == m) for m in (32, 61, 89)] == [26, 17, 18]
    payload = json.loads(UpgradeVault(Source.for_version(version), version.version).page().text)
    upgrades = payload["_tables"]["upgrades"]["rows"]
    # Every level of Bigger Damage to its own most is the wiki's figure; the page's total runs to the
    # most the Potluck bundle raises it to (its own 500, and 10).
    assert (upgrades[0]["own_max_level"], upgrades[0]["max_level"]) == (500, 510)
    own_total = cost_formula.total(upgrades[0]["cost_formula"], 0, upgrades[0]["own_max_level"])
    assert round(own_total) == 4298553191
    assert round(upgrades[0]["total_cost"]) == 5620304580
    assert (upgrades[0]["mastery"], upgrades[16]["second"]) == (32, "Target, and Shield Stamps")


def test_what_raises_each_upgrade_agrees_with_the_upgrades_none_of_it_reaches(newest: Callable[[], Version]) -> None:
    try:
        page = json.loads(UpgradeVault(Source.for_version(newest()), "newest").page().text)
    except FactMissing as error:
        pytest.skip(f"the newest build's facts were read before this page's: {error}")
    rows = page["_tables"]["upgrades"]["rows"]
    exempt = set(page["_tables"]["max_levels"]["values"]["vault"]["exemptNames"])
    assert rows and exempt
    assert {row["name"] for row in rows if not row.get("raised_by")} == exempt
    for row in rows:
        for one in row.get("raised_by") or []:
            assert one["name"] and one["page"] and one["adds"] > 0, row["name"]
        traded = any(one.get("per") == "trade" for one in row.get("raised_by") or [])
        # An upgrade Glimbo trades for has no most; every other one's most is its own plus what raises it.
        assert (row["max_level"] is None) == traded, row["name"]
        if not traded:
            assert row["max_level"] == row["own_max_level"] + sum(one["adds"] for one in row.get("raised_by") or [])


def test_the_most_rule_lists_upgrades_the_vault_holds(newest: Callable[[], Version]) -> None:
    from idleonwikibot.repos.account.upgrade_vault.vault_most_upgrade_repo import (
        UPGRADES,
        VaultMostUpgradeRepo,
    )

    source = Source.for_version(newest())
    rule = source.repo(VaultMostFacts).row()
    if rule is None:
        pytest.skip("the newest build's facts were read before vault_most_rule")
    assert rule.list == UPGRADES
    listed = [one.upgrade for one in source.repo(VaultMostUpgradeRepo).as_list]
    assert listed and len(set(listed)) == len(listed)
    assert max(listed) < len(source.repo(VaultUpgradeRepo).as_list)
