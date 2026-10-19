"""Account upgrades, minigame shops and class systems' data pages (batches 7 and 8 of W6), on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, expanded
from idleonwikibot.repos.equinox.equinox_upgrade_repo import EquinoxUpgradeRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.bonus_ballot import BonusBallot
from idleonwikibot.subjects.equinox import Equinox
from idleonwikibot.subjects.grimoire import Grimoire
from idleonwikibot.subjects.guilds import Guilds
from idleonwikibot.subjects.multi_meritocracy import MultiMeritocracy
from idleonwikibot.subjects.tesseract import Tesseract
from idleonwikibot.subjects.upgrade_vault import UpgradeVault
from idleonwikibot.subjects.weekly_battles import WeeklyBattles

BUILDERS = [
]


@pytest.mark.parametrize("builder", BUILDERS, ids=lambda b: b.__name__)
def test_each_page_is_listed_once(builder: Callable[..., Any]) -> None:
    assert data_pages.BUILDERS.count(builder) == 1


@pytest.mark.parametrize("subject", [BonusBallot, MultiMeritocracy, Equinox, Tesseract, UpgradeVault, Grimoire, WeeklyBattles, Guilds], ids=lambda s: s.__name__)
def test_each_declared_subject_is_found_once(subject: type[Subject]) -> None:
    assert data_pages.declared().count(subject) == 1


def _rows(subject: type[Subject], table: str, version: Version) -> list[dict[str, Any]]:
    payload = json.loads(subject(Source.for_version(version), "1.22").page().text)
    rows: list[dict[str, Any]] = payload["_tables"][table]["rows"]
    return rows


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(
        builder(Source.for_version(version), "1.22").text
    )
    return payload


def test_bonus_ballot_on_build_122(extracted: Callable[[str], Version]) -> None:
    bonuses = _rows(BonusBallot, "bonuses", extracted("1.22"))
    # Entry 0 is a copy of entry 1 the ballot never offers.
    assert [one["number"] for one in bonuses][:2] == [1, 2]
    assert len(bonuses) == 34


def test_multi_meritocracy_on_build_122(extracted: Callable[[str], Version]) -> None:
    bonuses = _rows(MultiMeritocracy, "bonuses", extracted("1.22"))
    assert len(bonuses) == 27
    assert (bonuses[0]["number"], bonuses[0]["bonus"]) == (1, 700)


def test_equinox_on_build_122(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    rows = {table: _rows(Equinox, table, version) for table in ("upgrades", "dreams", "nightmares")}
    assert len(rows["upgrades"]) == 14
    # The game's one list of challenges, drawn as dreams to position 36 and
    # nightmares from 37.
    assert (len(rows["dreams"]), len(rows["nightmares"])) == (36, 41)
    assert (rows["dreams"][-1]["number"], rows["nightmares"][0]["number"]) == (36, 37)
    # Column 2 is the highest level before clouds raise it: Equinox Dreams has 5.
    first = Source.for_version(version).repo(EquinoxUpgradeRepo).as_list[0]
    assert (str(first.name), first.max_level) == ("Equinox Dreams", 5)


def test_weekly_battles_on_build_122(extracted: Callable[[str], Version]) -> None:
    assert len(_rows(WeeklyBattles, "tasks", extracted("1.22"))) == 25
    kinds = [one["type"] for one in _rows(WeeklyBattles, "actions", extracted("1.22"))]
    assert [kinds.count(kind) for kind in ("ATTACK", "BUFF", "MISC")] == [9, 8, 5]


def test_guilds_on_build_122(extracted: Callable[[str], Version]) -> None:
    # The bonuses' calculator boxes are drawn by the module, from the table it reads.
    page = json.loads(Guilds(Source.for_version(extracted("1.22")), "1.22").page().text)
    bonuses = expanded(page["_tables"]["bonuses"])
    assert len(bonuses) == 18
    # Guild Gifts needs nothing; Stat Runes needs Guild Gifts at level 2.
    assert bonuses[0]["needs"] is None
    assert (bonuses[1]["needs"], bonuses[1]["needsLevel"]) == ("Guild Gifts", 2)
    # Each { is the game's scaling; Wait A Minute's add is one a level.
    assert bonuses[1]["curve"] == {"kind": "decay", "x1": 40, "x2": 50}
    assert bonuses[17]["curve"] == {"kind": "add", "per": 1}
    # Bonus GP: } is 100 less the decay, ] the level plus 10, and the cut text
    # is finished with the screen's second line.
    gp = next(one for one in bonuses if one["name"] == "Bonus GP for small guilds")
    assert gp["inverseCurve"] == {"kind": "decay", "x1": -200, "x2": 50, "base": 100}
    assert gp["membersCurve"] == {"kind": "add", "per": 1, "base": 10}
    assert gp["screenText"].endswith("or less... Upgrading this DECREASES the bonus % GP, but raises the Cap")
    assert bonuses[0]["screenText"].endswith("to your... Storage Chest every week.")
    assert "screenText" not in bonuses[1] and "inverseCurve" not in bonuses[1]


def test_upgrade_vault_on_build_122(extracted: Callable[[str], Version]) -> None:
    upgrades = _rows(UpgradeVault, "upgrades", extracted("1.22"))
    assert len(upgrades) == 90
    # Needing no upgrades first, it is there initially; the Potluck bundle raises its own 500 by 10.
    assert (upgrades[0]["name"], upgrades[0]["own_max_level"], upgrades[0]["max_level"], upgrades[0]["requires"]) == (
        "Bigger Damage", 500, 510, None)


def test_class_systems_on_build_122(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    grim = _rows(Grimoire, "upgrades", version)
    tess = _rows(Tesseract, "upgrades", version)
    # The Tesseract's four unwritten slots (These pages are missing...) are left out of 63.
    assert (len(grim), len(tess)) == (55, 59)
    # 999999 is the game's "no highest level".
    assert grim[0]["max_level"] is None and tess[0]["max_level"] is None
