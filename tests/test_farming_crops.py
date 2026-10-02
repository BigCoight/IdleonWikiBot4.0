"""Farming's crops and the Sticker Depot's event stickers, checked on build 1.22.

The expected crop figures are the wiki's own ``Module:CropCalcs`` formulas
written out by hand for a few crops, not computed by the code under test.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.farming import farming_data
from idleonwikibot.models.world6.farming_crop import FarmingCrop
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world6.farming_crop_repo import FarmingCropRepo
from idleonwikibot.repos.world6.farming_event_sticker_repo import FarmingEventStickerRepo


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted("1.22")


@pytest.fixture(scope="module")
def crops(v122: Version) -> dict[int, FarmingCrop]:
    return {int(one.crop_id): one for one in FarmingCropRepo.load(v122).as_list}


def test_every_crop_the_seeds_grow_is_a_row(crops: dict[int, FarmingCrop]) -> None:
    # The live page's 330 row calls: Basic 21, Earthy 25, Bulbo 15, Sushi 23,
    # Mushie 23, Glassy 123, Medal 100.
    assert sorted(crops) == list(range(330))
    assert crops[21].seed == "EARTHY" and crops[21].place == 0


def test_every_seed_starts_from_the_same_base(crops: dict[int, FarmingCrop]) -> None:
    # The game pushes SeedInfo[0][5] once per seed; reading each seed's own
    # column 5 would give Earthy 0.12, Bulbo 0.04 ...
    assert crops[0].evolve_chance == pytest.approx(0.3)
    assert crops[21].evolve_chance == pytest.approx(0.3)
    assert crops[46].evolve_chance == pytest.approx(0.3)
    assert crops[1].evolve_chance == pytest.approx(0.3 * 0.75)
    assert crops[22].evolve_chance == pytest.approx(0.3 * 0.63)


def test_a_seeds_last_crop_does_not_evolve(crops: dict[int, FarmingCrop]) -> None:
    assert crops[20].last and crops[20].evolve_chance == 0
    assert not crops[19].last


def test_growing_time_and_exp_follow_cropcalcs(crops: dict[int, FarmingCrop]) -> None:
    assert crops[0].grow_seconds == 14400
    assert crops[21].grow_seconds == 21600
    assert crops[230].grow_seconds == 25200
    assert crops[0].base_exp == 5
    assert crops[21].base_exp == 55  # 5 + 25 * 1 * 2 * 1.25**0
    assert crops[23].base_exp == pytest.approx(5 + 50 * 1.25**2)


def test_the_depot_shows_two_event_stickers(v122: Version) -> None:
    stickers = FarmingEventStickerRepo.load(v122).as_list
    assert [(one.event_shop, one.name.raw, one.sprite) for one in stickers] == [
        (37, "Rift Guy Sticker", "FarmStickerSrift"),
        (49, "Doggie Sticker", "FarmStickerSdog"),
    ]


def test_the_data_page_carries_crops_and_event_stickers(v122: Version) -> None:
    page = json.loads(farming_data(Source.for_version(v122), "1.22").text)
    assert len(page["crops"]) == 330
    assert [one["name"] for one in page["eventStickers"]] == ["Rift Guy Sticker", "Doggie Sticker"]
    assert page["stickers"][0]["image"] == "Mega Mongo Sticker.png"
    assert {one["evolve"] for one in page["seeds"]} == {0.3}
