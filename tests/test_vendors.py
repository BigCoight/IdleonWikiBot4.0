"""The shops' price rule and the Vendors data page.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.items.vendors.vendor_buy_price import VENDOR_BUY_PRICE
from idleonwikibot.models.overrides.wiki.vendor_pictures import (
    VendorPicturesFile,
    VendorPicturesShop,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.vendors.vendor_slot_repo import VendorSlotRepo
from idleonwikibot.subjects.items.vendors.vendors import VendorPictured, Vendors

SELL = 'c.asNumber(a.engine.getGameAttribute("ItemDefinitionsGET").h[t].h.sellPrice)'


def test_the_price_rule_is_read() -> None:
    source = (f'function f(e,t){{if("BuyPrice"==e)return 4*{SELL}*(1-q._customBlock_GetBribeBonus("2")/100);'
              'return 0}').encode()
    assert VENDOR_BUY_PRICE.read(parse(source).root_node, source) == {"multiplier": 4.0, "bribe": "2"}


def test_another_rule_is_refused() -> None:
    source = f'function f(e,t){{if("BuyPrice"==e)return 4*{SELL};return 0}}'.encode()
    with pytest.raises(FactNotFound):
        VENDOR_BUY_PRICE.read(parse(source).root_node, source)


def test_shops(cut: Callable[..., Version]) -> None:
    rows = json.loads(Vendors(Source.for_version(build := cut()), build.version).page().text)["_tables"]["shop"]["rows"]
    counts: dict[str, int] = {}
    for row in rows:
        counts[row["shop"]] = counts.get(row["shop"], 0) + 1
    # The nine shops in the game's order, as many items as the wiki's hand rows had.
    assert list(counts.values()) == [26, 14, 21, 13, 23, 17, 9, 13, 13]
    assert list(counts)[2] == "YumYum Grotto"
    first = rows[0]
    assert (first["item"], first["price"], first["stock"], first["number"]) == ("Nomwich", 8, 750, 1)
    # Each shop's vendor is pictured by the wiki's file for it, ``vendor_pictures.toml``'s.
    source = Source.for_version(build)
    pictured = {str(one.shop): VendorPictured.of(one, source).vendor_file for one in source.repo(VendorSlotRepo).as_list}
    assert (pictured["Blunder Hills"], pictured["Magma Rivertown"]) == ("Blunder Hills Vend.gif", "Magma Rivertown Vendor.gif")


def test_a_shop_the_wiki_has_not_pictured_is_refused() -> None:
    held = VendorPicturesFile(shop=[VendorPicturesShop(shop="Blunder Hills", file="Blunder Hills Vend.gif")])
    assert held.file_of("Blunder Hills") == "Blunder Hills Vend.gif"
    with pytest.raises(LookupError, match="Spirit Village"):
        held.file_of("Spirit Village")
