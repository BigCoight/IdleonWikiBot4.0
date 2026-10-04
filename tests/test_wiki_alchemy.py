"""The cauldrons' bubbles as ``Module:Alchemy/data.json`` publishes them."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import alchemy
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(alchemy.alchemy_data) == 1


def test_build_122_draws_each_cauldron(extracted: Callable[[str], Version]) -> None:
    page = json.loads(alchemy.alchemy_data(Source.for_version(extracted("1.22")), "1.22").text)
    assert list(page["cauldrons"]) == list(alchemy.CAULDRONS)
    power = page["cauldrons"]["Power Cauldron"]
    assert power[0]["number"] == 1
    # A crop is named by its id (the game's FarmCrop picture), a liquid by its number.
    kinds = {one["materials"][0]["kind"] for cauldron in page["cauldrons"].values() for one in cauldron}
    assert {"Item", "Liquid", "Crop", "Spice"} <= kinds


def test_build_122_draws_the_shop_vials_sigils_and_gift(extracted: Callable[[str], Version]) -> None:
    page = json.loads(alchemy.alchemy_data(Source.for_version(extracted("1.22")), "1.22").text)
    # The fifth bubble needs 20 (the game's own), the sixth the formula's 88.06.
    assert page["charge"][:5] == [0.01, 0.15, 0.75, 5.0, 20.0]
    assert round(page["charge"][5], 2) == 88.06
    shop = {one["name"]: one for one in page["shop"]}
    assert len(page["shop"]) == 18
    assert shop["MEDIOCRE OBOLS"]["costs"] == [{"liquid": 1, "base": 10}]
    grand = {odd["id"]: odd["chance"] for odd in shop["GRAND OBOLS"]["odds"]}
    assert round(grand["ObolGold0"], 5) == 0.01925 and round(grand["ObolGoldCard"], 3) == 0.003
    assert abs(sum(odd["chance"] for odd in shop["DECENT OBOLS"]["odds"]) - 1) < 1e-9
    assert shop["DENSE WATER"]["gives"]["id"] == "PureWater2"
    vials = {one["name"]: one for one in page["vials"]}
    assert (vials["COPPER CORONA"]["score"], vials["COPPER CORONA"]["liquid"]) == (1, 1)
    levels = page["vialLevels"]
    assert (levels[1]["material"], levels[1]["liquid"], levels[-1]["level"]) == (100, 3.0, 13)
    assert page["sigils"][0]["costs"][:2] == [2, 100]
    gift = page["gift"]
    assert gift["bands"][0]["when"] == {"class_level_above": 30.0}
    assert gift["also"]["name"] == "Pre Crime Box" and gift["quest"] == "Criminal Code of Conduct"
    assert any(band["when"].get("skill") == "Fishing" for band in gift["bands"])


def test_build_122_gives_each_bubble_its_curve_and_settles_its_dollar(
    extracted: Callable[[str], Version],
) -> None:
    page = json.loads(alchemy.alchemy_data(Source.for_version(extracted("1.22")), "1.22").text)
    bubbles = {one["name"]: one for cauldron in page["cauldrons"].values() for one in cauldron}
    # Every bubble's scaling has a notation: decay, decayMulti, addDECAY and bigBase.
    assert all("curve" in one for one in bubbles.values())
    assert bubbles["DROPPIN LOADS"]["curve"] == {"kind": "decay", "x1": 40, "x2": 70}
    assert bubbles["CALL ME BOB"]["curve"] == {"kind": "add", "per": 2.5, "base": 25}
    # The TOOLS bubbles' $ is a list the game writes in code; the HP and Max Cap
    # bubbles' $ reads the player and stays a mark.
    assert bubbles["STRONK TOOLS"]["dollar"] == "Pickaxes and Fishing Rods."
    assert bubbles["BIG MEATY CLAWS"]["dollarReadsSave"] is True
    assert sum("dollarReadsSave" in one for one in bubbles.values()) == 5


def test_a_scaling_with_no_notation_has_no_curve() -> None:
    from idleonwikibot.core.wiki.subjects.shared import scaling_curve

    assert scaling_curve("addDECAY", 4, 0) == {"kind": "addDecay", "per": 4}
    # `add` with an x2 grows by a rising amount each level, which the notation
    # does not write; the mark stays for the page to say it cannot fill.
    assert scaling_curve("add", 1, 2) is None
    assert scaling_curve("intervalAdd", 1, 5) is None
