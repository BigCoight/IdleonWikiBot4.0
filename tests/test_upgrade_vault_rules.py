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
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.misc.upgrade_vault_rules import read_vault_rules
from idleonwikibot.repos.misc.upgrades.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.upgrade_vault import UpgradeVault, total_cost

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
    assert read_vault_rules(parse(source).root_node, source) == {
        "plain": [1, 32],
        "special": {"0": {"mastery": 32, "extra": [[1.0, 25.0], [2.0, 50.0]], "every": None}},
        "ranges": [[32, 32], [61, 61]],
        "cost_growth": 1.1,
        "cost_growth_after": 61,
    }


def test_a_test_that_is_not_a_position_is_refused() -> None:
    source = rules(f"t<5?{LV}*{UV}:0")
    with pytest.raises(FactNotFound):
        read_vault_rules(parse(source).root_node, source)


def test_build_122_draws_every_cost_and_mastery(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    rows = VaultUpgradeRepo.load(version).as_list
    # Blue, green and red: the upgrades Vault Mastery I, II and III boost.
    assert [sum(1 for one in rows if one.mastery == m) for m in (32, 61, 89)] == [26, 17, 18]
    payload = json.loads(UpgradeVault(Source.for_version(version), "1.22").page().text)
    upgrades = payload["_tables"]["upgrades"]["rows"]
    # Every level of Bigger Damage to its own most is the wiki's figure; the page's total runs to the
    # most the Potluck bundle raises it to (its own 500, and 10).
    assert (upgrades[0]["own_max_level"], upgrades[0]["max_level"]) == (500, 510)
    assert round(total_cost(VaultUpgradeRepo.load(version).as_list[0])) == 4298553191
    assert round(upgrades[0]["total_cost"]) == 5620304580
    assert (upgrades[0]["mastery"], upgrades[16]["second"]) == (32, "Target, and Shield Stamps")
