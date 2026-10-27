"""How the item subject names a source on the wiki: shop titles, bubbles, gaps."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.subjects.items.item_source import _presented


def _shown(kind: SourceKind, name: str, reference: str = "", item_name: str = "") -> dict[str, Any]:
    source: Any = SimpleNamespace(item_name=lambda _item: item_name)
    one = SimpleNamespace(kind=kind, name=name, reference=reference)
    said: dict[str, Any] = {"name": name, "page": ""}
    _presented(source, "Item", one, said)
    return said


def test_an_offer_titled_with_its_items_name_shows_no_title() -> None:
    # Many Limited Specials repeat the item's name in capitals; the module draws
    # the shop's link alone for them, so the cell does not say the item twice.
    assert _shown(SourceKind.LimitedSpecial, "BLUBBERY ICECREAM", item_name="Blubbery Icecream")["name"] == ""
    assert _shown(SourceKind.LimitedSpecial, "ELITE CLASS SWAP", item_name="Elite Class Swap Token")["name"] == ""


def test_an_offer_title_that_says_more_is_kept_as_a_title() -> None:
    assert _shown(SourceKind.LimitedSpecial, "RANDOM CAPE", item_name="Angel Wings")["name"] == "Random Cape"
    assert _shown(SourceKind.GemShop, "JUST ONE, PLEASE", item_name="1 HR Time Candy")["name"] == "Just One, Please"


def test_a_bubble_links_its_cauldron_page_at_its_heading() -> None:
    said = _shown(SourceKind.Bubble, "LEVEL UP GIFT", reference="Kazam Cauldron")
    assert (said["name"], said["page"]) == (
        "Level Up Gift",
        "Alchemy/Kazam Cauldron#Level_Up_Gift",
    )


def test_a_drop_the_game_leaves_unnamed_takes_the_wikis_name_where_listed() -> None:
    said = _shown(SourceKind.Drop, "", reference="GiantMobzz69")
    assert (said["name"], said["page"]) == ("Giant Monsters", "Giant Monsters")
    assert _shown(SourceKind.Drop, "", reference="GrasslandsBoss")["name"] == "Amarok (boss drop table)"
    assert _shown(SourceKind.Drop, "", reference="BirchTree2")["name"] == ""


def test_an_offer_titled_only_with_the_shops_name_shows_no_title() -> None:
    assert _shown(SourceKind.GemShop, "Gem Shop", item_name="Inventory Bag V")["name"] == ""


def test_a_vendor_links_its_towns_section_of_the_vendors_page() -> None:
    said = _shown(SourceKind.Vendor, "YumYum Grotto", reference="50")
    assert (said["name"], said["page"]) == ("YumYum Grotto", "Vendors#YumYum_Grotto")
