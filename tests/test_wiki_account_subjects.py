"""Account upgrades, minigame shops and class systems' data pages (batches 7 and 8 of W6), on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import (
    bonus_ballot,
    equinox,
    grimoire,
    guilds,
    multi_meritocracy,
    tesseract,
    upgrade_vault,
    weekly_battles,
)
from idleonwikibot.repos.version import Version

BUILDERS = [
    bonus_ballot.bonus_ballot_data,
    multi_meritocracy.multi_meritocracy_data,
    equinox.equinox_data,
    weekly_battles.weekly_battles_data,
    guilds.guilds_data,
    upgrade_vault.upgrade_vault_data,
    grimoire.grimoire_data,
    tesseract.tesseract_data,
]


@pytest.mark.parametrize("builder", BUILDERS, ids=lambda b: b.__name__)
def test_each_page_is_listed_once(builder: Callable[..., Any]) -> None:
    assert data_pages.BUILDERS.count(builder) == 1


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    payload: dict[str, Any] = json.loads(
        builder(Source.for_version(version), "1.22").text
    )
    return payload


def test_bonus_ballot_on_build_122(extracted: Callable[[str], Version]) -> None:
    bonuses = _page(bonus_ballot.bonus_ballot_data, extracted("1.22"))["bonuses"]
    # Entry 0 is a copy of entry 1 the ballot never offers.
    assert [one["index"] for one in bonuses][:2] == [1, 2]
    assert len(bonuses) == 34


def test_multi_meritocracy_on_build_122(extracted: Callable[[str], Version]) -> None:
    bonuses = _page(multi_meritocracy.multi_meritocracy_data, extracted("1.22"))[
        "bonuses"
    ]
    assert len(bonuses) == 27
    assert (bonuses[0]["index"], bonuses[0]["value"]) == (1, 700.0)


def test_equinox_on_build_122(extracted: Callable[[str], Version]) -> None:
    page = _page(equinox.equinox_data, extracted("1.22"))
    assert (len(page["upgrades"]), len(page["challenges"])) == (14, 77)
    # Column 2 is the highest level before clouds raise it: Equinox Dreams has 5.
    assert (page["upgrades"][0]["name"], page["upgrades"][0]["maxLevel"]) == (
        "Equinox Dreams",
        5,
    )


def test_weekly_battles_on_build_122(extracted: Callable[[str], Version]) -> None:
    page = _page(weekly_battles.weekly_battles_data, extracted("1.22"))
    assert len(page["tasks"]) == 25
    kinds = [one["type"] for one in page["actions"]]
    assert [kinds.count(kind) for kind in ("ATTACK", "BUFF", "MISC")] == [9, 8, 5]


def test_guilds_on_build_122(extracted: Callable[[str], Version]) -> None:
    bonuses = _page(guilds.guilds_data, extracted("1.22"))["bonuses"]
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
    upgrades = _page(upgrade_vault.upgrade_vault_data, extracted("1.22"))["upgrades"]
    assert len(upgrades) == 90
    assert (upgrades[0]["name"], upgrades[0]["maxLevel"], upgrades[0]["requires"]) == (
        "Bigger Damage",
        500,
        0,
    )


def test_class_systems_on_build_122(extracted: Callable[[str], Version]) -> None:
    version = extracted("1.22")
    grim = _page(grimoire.grimoire_data, version)["upgrades"]
    tess = _page(tesseract.tesseract_data, version)["upgrades"]
    # The Tesseract's four unwritten slots (These pages are missing...) are left out of 63.
    assert (len(grim), len(tess)) == (55, 59)
    # 999999 is the game's "no highest level".
    assert grim[0]["maxLevel"] is None and tess[0]["maxLevel"] is None
