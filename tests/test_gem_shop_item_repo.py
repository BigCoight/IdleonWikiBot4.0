"""Tests for how the gem shop's purchases are keyed."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo


def purchase(name: str, cost: str, x1: str) -> list[str]:
    return ["GemQ20", name, "Instantly_gives_you_+1_operation", cost, x1, "5", "0", "0"]


def shop(tmp_path: Path, limited_specials: list[list[str]]) -> Version:
    # Group 1 is the Usables tab and its sixth list Limited Specials, as
    # `gem_shop.toml` names them.
    grid = [[[]] * 6, [[]] * 5 + [limited_specials], [[]] * 6]
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    directory.joinpath("MTXinfo.json").write_text(json.dumps(grid), encoding="utf-8")
    return Version("1.00", tmp_path)


def test_two_purchases_sharing_a_name_are_both_keyed(tmp_path: Path) -> None:
    # The shop sells `INSTA OPERATION` twice, at 1 gem and at 200. Keyed by
    # name, the second is dropped from the keyed view and every page built on it.
    version = shop(
        tmp_path,
        [purchase("INSTA_OPERATION", "1", "87"), purchase("INSTA_OPERATION", "200", "88")],
    )
    gems = GemShopItemRepo.load(version)
    assert gems.require("Usables/Limited Specials/1").cost == 1
    assert gems.require("Usables/Limited Specials/2").cost == 200
    assert not version.warnings


def test_the_shops_padding_stays_out_of_the_keyed_view(tmp_path: Path) -> None:
    # The key is a place and every place is one, so padding is recognised by
    # the purchase's name. It stays in the ordered view: the grid is positional.
    version = shop(tmp_path, [purchase("NAME_OF_ITEM", "250", "3")])
    gems = GemShopItemRepo.load(version)
    assert gems.by_key == {}
    assert len(gems.as_list) == 1
