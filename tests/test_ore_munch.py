"""The Ore Munchers' foods, read from rows the game ships."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_1.ore_muncher.ore_munch_food_repo import OreMunchFoodRepo

MUNCH = [[["Sparkie_Bites", "100", "1.15", "5", "Multiplies_your_Mining_EXP_Gain_by_}x"],
          ["Bauble_Brownie_Sundae_with_Sprinkles", "5000", "1.14", "0", "Munch_munch_munch..._hmmm?"]]]


def test_a_food_grows_its_bonus_by_level_and_a_food_giving_nothing_is_kept_out(tmp_path: Path) -> None:
    directory = tmp_path / "1.00"
    directory.mkdir()
    (directory / "OreMunch.json").write_text(json.dumps(MUNCH), encoding="utf-8")
    foods = OreMunchFoodRepo.load(Version("1.00", tmp_path)).by_key
    bites = foods["0:0"]
    assert (bites.base_cost, bites.cost_growth, bites.bonus_per_level) == (100, 1.15, 5)
    assert bites.bonus_curve is not None and bites.bonus_curve.per == 5
    assert "0:1" not in foods
