"""The cauldrons' bubbles as ``Module:Alchemy/data.json`` publishes them."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_2.alchemy import alchemy


def test_the_page_is_listed_once() -> None:
    assert data_pages.declared().count(alchemy.Alchemy) == 1


def test_draws_each_cauldron(cut: Callable[..., Version]) -> None:
    page = alchemy._payload(Source.for_version(build := cut()), build.version)
    assert list(page["cauldrons"]) == ["Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron"]
    power = page["cauldrons"]["Power Cauldron"]
    assert power[0]["number"] == 1
    # A crop is named by its id (the game's FarmCrop picture), a liquid by its number.
    kinds = {one["materials"][0]["kind"] for cauldron in page["cauldrons"].values() for one in cauldron}
    assert {"Item", "Liquid", "Crop", "Spice"} <= kinds


def test_draws_the_shop_vials_sigils_and_gift(cut: Callable[..., Version]) -> None:
    page = alchemy._payload(Source.for_version(build := cut()), build.version)
    # The fifth bubble needs 20 (the game's own), the sixth the formula's 88.06.
    charge: list[float] = page["charge"]
    assert charge[:5] == [0.01, 0.15, 0.75, 5.0, 20.0]
    assert round(charge[5], 2) == 88.06
    # A slot the game keeps under a filler name counts: the fullest cauldron has 35.
    assert len(charge) == 35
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


def test_gives_each_bubble_its_curve_and_settles_its_dollar(
    cut: Callable[..., Version],
) -> None:
    page = alchemy._payload(Source.for_version(build := cut()), build.version)
    bubbles = {one["name"]: one for cauldron in page["cauldrons"].values() for one in cauldron}
    # Every bubble's scaling has a notation: decay, decayMulti, addDECAY and bigBase.
    assert all("curve" in one for one in bubbles.values())
    assert bubbles["DROPPIN LOADS"]["curve"].published() == {"kind": "decay", "x1": 40, "x2": 70}
    assert bubbles["CALL ME BOB"]["curve"].published() == {"kind": "add", "per": 2.5, "base": 25}
    # The TOOLS bubbles' $ is a list the game writes in code; the HP and Max Cap
    # bubbles' $ reads the player and stays a mark.
    assert bubbles["STRONK TOOLS"]["dollar"] == "Pickaxes and Fishing Rods."
    assert bubbles["BIG MEATY CLAWS"]["dollarReadsSave"] is True
    assert sum("dollarReadsSave" in one for one in bubbles.values()) == 5


def test_every_scaling_of_the_level_has_one_curve() -> None:
    from idleonwikibot.core.wiki.curves import fitted_curve
    from idleonwikibot.models._core.common.level_curve import LevelCurve

    def drawn(func: str, x1: float, x2: float) -> dict[str, str | int | float] | None:
        found = fitted_curve(LevelCurve.of_scaling(func, x1, x2))
        return None if found is None else found.published()

    assert drawn("addDECAY", 4, 0) == {"kind": "addDecay", "per": 4}
    assert drawn("add", 1, 2) == {"kind": "addRising", "x1": 1, "x2": 2}
    assert drawn("intervalAdd", 1, 5) == {"kind": "intervalAdd", "x1": 1, "x2": 5}
    assert drawn("txt", 1, 5) is None


def test_the_cauldrons_are_named_from_the_screen_and_the_file() -> None:
    from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
        cauldron_names,
    )

    said: list[str] = []
    drawn = {"1": "QUICC_CAULDRON", "0": "POWER_CAULDRON", "2": "HIGH-IQ_CAULDRON", "3": "NEW_CAULDRON"}
    assert cauldron_names(drawn, said.append) == [
        "Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "New Cauldron", "Vials", "Liquid Shop"]
    assert said == []
    assert cauldron_names({"0": "POWER_CAULDRON"}, said.append)[:1] == ["Power Cauldron"]
    assert said == ["cauldrons.toml spells 'HIGH-IQ_CAULDRON', which the cauldron screen no longer draws"]
