"""``new-repo --rule`` writes a declared repository: the rule, its source, and nothing typed by hand."""

from __future__ import annotations

import argparse

import pytest

from idleonwikibot.core.cli import new_declared

FOUNTAIN = "idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo:FountainUpgradeRepo"
GAMBIT = "idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo:GambitBonusRepo"


def _args(rule: str, over: str, stepped: bool = False) -> argparse.Namespace:
    return argparse.Namespace(name="Drafted", rule=rule, over=over, stepped=stepped)


def test_a_price_is_written_as_its_declaration_alone() -> None:
    declared = new_declared.resolved(_args("idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules:CAVERNS_SHOP_COSTS.Cost_FountainUPG", FOUNTAIN))
    source = new_declared.repository_source(declared)
    assert 'place = Place("The Caverns", "Fountain")' in source
    assert 'declared = Rule(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo, mode=Mode.PRICED)' in source
    compile(source, "drafted_repo.py", "exec")
    compile(new_declared.test_source(declared), "test_drafted_repo.py", "exec")


def test_a_price_in_another_page_input_names_it() -> None:
    declared = new_declared.resolved(_args("idleonwikibot.facts.world_5.the_caverns.gambit_rules:GAMBIT_RULES.GambitBonuses", GAMBIT))
    assert 'over=GambitBonusRepo, input="gambitPoints", mode=Mode.PRICED)' in new_declared.repository_source(declared)


def test_a_stepped_rule_is_written_as_stepped() -> None:
    declared = new_declared.resolved(_args("idleonwikibot.facts.world_5.the_caverns.cavern_rules:CAVERN_RULES.WellOpal_cost", FOUNTAIN, True))
    assert 'declared = Rule(CAVERN_RULES, "WellOpal_cost", over=FountainUpgradeRepo, mode=Mode.STEPPED)' in new_declared.repository_source(declared)


@pytest.mark.parametrize(("rule", "over"), [
    ("idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules:CAVERNS_SHOP_COSTS.NoSuchBranch", FOUNTAIN),
    ("idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules:CAVERNS_SHOP_COSTS.Cost_FountainUPG", "idleonwikibot.repos._core.rule_declaration:Rule"),
    ("no_module_here", FOUNTAIN),
])
def test_a_rule_or_source_that_names_nothing_stops_the_run(rule: str, over: str) -> None:
    with pytest.raises(new_declared.Unresolved):
        new_declared.resolved(_args(rule, over))
