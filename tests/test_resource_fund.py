"""The Resource Fund's investments, bonus lines and costs, read from rows the game ships."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.resource_fund.resource_fund_bonus_line_repo import (
    COSTS,
    ResourceFundBonusLineRepo,
    ResourceFundCostRepo,
)
from idleonwikibot.repos.world_1.resource_fund.resource_fund_investment_repo import (
    ResourceFundInvestmentRepo,
)

FUND = [[["Starting_Copper_Investment", "Copper", "0", "0", "10", "_"],
         ["Small_Stash_of_Copper", "Copper", "1", "2", "15", "_"]]]
LINES = ["+{_Base_Choppin_Efficiency", "+{%_Filler"]
SKILLS = ["Mining", "Smithing", "Choppin"]
#: Each skill's panel, blank: the line repository reads only the names.
PANELS = [["_"], ["_"], ["_"]]


def _build(tmp_path: Path) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir()
    info = [LINES for _ in range(COSTS)] + [["10", "100"]]
    (directory / "ResourceFund.json").write_text(json.dumps(FUND), encoding="utf-8")
    (directory / "ResourceFundInfo.json").write_text(json.dumps(info), encoding="utf-8")
    (directory / "SkillNames.json").write_text(json.dumps(SKILLS), encoding="utf-8")
    (directory / "SkillDescriptions.json").write_text(json.dumps(PANELS), encoding="utf-8")
    return Version("1.00", tmp_path)


def test_an_investment_names_its_cost_tier_and_bonus_line(tmp_path: Path) -> None:
    second = ResourceFundInvestmentRepo.load(_build(tmp_path)).by_key["0:1"]
    assert (second.cost_tier, second.bonus_line, second.bonus) == (1, 2, 15)


def test_a_filler_line_is_padding(tmp_path: Path) -> None:
    lines = ResourceFundBonusLineRepo.load(_build(tmp_path))
    assert "0:0" in lines.by_key and "0:1" not in lines.by_key


def test_a_fund_is_named_by_the_skill_its_lines_name(tmp_path: Path) -> None:
    assert ResourceFundBonusLineRepo.load(_build(tmp_path)).by_key["0:0"].skill == "Choppin"


def test_the_cost_entry_is_costs_by_tier(tmp_path: Path) -> None:
    costs = ResourceFundCostRepo.load(_build(tmp_path)).by_key
    assert (costs["0"].cost, costs["1"].cost) == (10, 100)
