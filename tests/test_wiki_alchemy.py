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
