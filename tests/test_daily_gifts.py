"""The Daily Gifts sets, plushies and codes, read from rows the game ships."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.daily_gifts.daily_gift_code_repo import DailyGiftCodeRepo
from idleonwikibot.repos.account.daily_gifts.daily_gift_plushie_repo import (
    DailyGiftPlushieRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_set_repo import DailyGiftSetRepo

SETS = [["Plushie4", "EquipmentNametag45", "EquipmentCape24", "EquipmentHats152", "Plushie3", "Plushie2",
         "Plushie1", "Plushie0", "Misc", "Mining_Efficiency|pct", "Mining_EXP_Gain|multi", "Ore_Carry_Cap|base",
         "Mining_AFK_Rate|pct", "1000", "500", "100", "25"]]
PLUSHIES = [["0", "Mushie", "3", "f", "f", "+{_$,0,200", "+{_$,0,500", "+{_$_(Daily),0,100", "_", "_", "_"],
            ["0", "Moonmoon", "0", "f", "f", "+{_$,1,300", "+{_$,0,5000",
             "All_Mining_Plushies_give_2x_Daily_Bonus_", "_", "_", "_"]]
CODES = [["DIGDUGWOW", "5_Mining_Gifts"]]


def _build(tmp_path: Path) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir()
    for name, rows in (("GiftsSets", SETS), ("GiftsPlushies", PLUSHIES), ("GiftCodes", CODES)):
        (directory / f"{name}.json").write_text(json.dumps(rows), encoding="utf-8")
    return Version("1.00", tmp_path)


def test_a_set_names_its_bonuses_and_how_each_applies(tmp_path: Path) -> None:
    mining = DailyGiftSetRepo.load(_build(tmp_path)).as_list[0]
    assert (str(mining.bonus_0.stat), mining.bonus_0.kind) == ("Mining Efficiency", "pct")
    assert (str(mining.bonus_2.stat), mining.bonus_2.kind) == ("Ore Carry Cap", "base")
    assert mining.colour_step_3 == 25


def test_a_plushie_level_is_its_bonus_and_amount_or_text_alone(tmp_path: Path) -> None:
    mushie, moonmoon = DailyGiftPlushieRepo.load(_build(tmp_path)).as_list
    assert (mushie.level_1.bonus, mushie.level_1.amount, mushie.level_1.daily) == (0, 500, False)
    assert mushie.level_2.daily
    assert moonmoon.plushie == 1
    assert moonmoon.level_2.bonus is None and "2x Daily Bonus" in str(moonmoon.level_2.text)


def test_a_code_keeps_its_letters(tmp_path: Path) -> None:
    (code,) = DailyGiftCodeRepo.load(_build(tmp_path)).as_list
    assert (code.code, str(code.reward)) == ("DIGDUGWOW", "5 Mining Gifts")


def test_a_set_lists_its_rewards_in_the_odds_order(tmp_path: Path) -> None:
    mining = DailyGiftSetRepo.load(_build(tmp_path)).as_list[0]
    assert mining.rewards()[0] == "Plushie4" and mining.rewards()[-1] == "Misc" and len(mining.rewards()) == 9

