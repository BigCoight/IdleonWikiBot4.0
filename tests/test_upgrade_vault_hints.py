"""The Upgrade Vault's hints, read from the screen's run of arms.

The reader is checked on snippets written the way the minified bundle writes
them.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.account.upgrade_vault.upgrade_vault_hints import (
    UPGRADE_VAULT_HINTS,
)
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo

FIRST = 'this._DT1="These_talent_points_are_just_for_the_1st_Tab."'
CLASS = 'a.engine.getGameAttribute("CharacterClass")'


def read(arms: str) -> dict[str, Json]:
    source = f'function f(e){{if(this._DT1="none",e.setFont(c.getFont(109)),{arms},"none"!=this._DT1)g()}}'.encode()
    return table(UPGRADE_VAULT_HINTS.read(parse(source).root_node, source))


def test_each_arm_gives_its_row_its_hint() -> None:
    record = read(f'1==this._GenINFO[166]&&({FIRST}),6==this._GenINFO[166]?this._DT1="Second":'
                  f'10==this._GenINFO[166]&&(this._DT1="Third")')
    assert record == {"hints": {"1": ["These_talent_points_are_just_for_the_1st_Tab."], "6": ["Second"],
                                "10": ["Third"]}}


def test_an_arm_testing_several_rows_gives_each_its_hint() -> None:
    record = read(f'1==this._GenINFO[166]&&({FIRST}),14==this._GenINFO[166]||20==this._GenINFO[166]?'
                  f'this._DT1="Pow":this._DT1=this._DT1')
    assert table(record, "hints")["14"] == ["Pow"]
    assert table(record, "hints")["20"] == ["Pow"]


def test_an_arm_testing_the_class_gives_one_hint_per_class() -> None:
    record = read(f'1==this._GenINFO[166]&&({FIRST}),4==this._GenINFO[166]&&(6>{CLASS}?this._DT1="Beginner":'
                  f'18>{CLASS}?this._DT1="Warrior":this._DT1="Mage")')
    assert table(record, "hints")["4"] == ["Beginner", "Warrior", "Mage"]


def test_filler_is_no_hint() -> None:
    record = read(f'1==this._GenINFO[166]&&({FIRST}),999==this._GenINFO[166]&&(this._DT1="filler")')
    assert "999" not in table(record, "hints")


def test_two_arms_on_one_row_are_refused() -> None:
    with pytest.raises(FactNotFound, match="row 1"):
        read(f'1==this._GenINFO[166]&&({FIRST}),1==this._GenINFO[166]&&(this._DT1="Again")')


ROWS = [
    ["Bigger_Damage", "8", "1.025", "0", "500", "1", "0", "0", "0", "+{_Damage._Monsters_hate_this_upgrade!", "_"],
    ["Natural_Talent_製_(Tap_for_Info)", "14", "1.15", "0", "200", "1", "7", "0", "0",
     "+{_Talent_Points._Go_spend_them!", "_"],
]


def test_each_vault_row_takes_its_hints_by_position(tmp_path: Path) -> None:
    sections = {"UpgradeVault": ROWS, "_customblocks": {"upgrade_vault_hints": {"hints": {"1": ["Spend_them."]}}}}
    (tmp_path / "1.00").mkdir()
    for name, payload in sections.items():
        (tmp_path / "1.00" / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    version = Version("1.00", tmp_path)
    rows = VaultUpgradeRepo.load(version).as_list
    assert [one.hints for one in rows] == [None, ["Spend them."]]
