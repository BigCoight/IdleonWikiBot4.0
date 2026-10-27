"""A dungeon copy that shares an ordinary item's name takes `(Dungeon)`; anything else is left to the wiki."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki import name_rules
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.items.item_detail import ItemDetail
from idleonwikibot.repos._core.overrides import wiki_names
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo


def _item(key: str, name: str, kind: str = "Fish", category: str = "None") -> ItemDetail:
    return ItemDetail.model_validate({"internal_name": key, "display_name": name, "type": kind,
                                      "craft_category": category, "item_id": 0, "sell_price": 0,
                                      "type_gen": "aWeapon", "kind": "x", "level_req_to_craft": 0})


def test_one_copy_beside_one_ordinary_item_takes_the_suffix() -> None:
    held = [_item("Fish1", "Goldfish"), _item("Fish1D", "Goldfish", kind="Dungeon Evaporate"),
            _item("FoodHealth1", "Nomwich", kind="Health Food"),
            _item("FoodHealth1d", "Nomwich", kind="Dungeon Food", category="DUNGEON")]
    assert name_rules.dungeon_copies(held) == {"item:Fish1D": "Goldfish (Dungeon)",
                                               "item:FoodHealth1d": "Nomwich (Dungeon)"}


def test_names_two_copies_share_are_left_to_the_wiki() -> None:
    held = [_item("TestObj1", "Wooden Spear", kind="Spear"), _item("DungWeaponSword1", "Wooden Spear", kind="Spear"),
            _item("DungWeaponBow1", "Wooden Spear", kind="Spear"),
            _item("DungWeaponPunchE1", "Eclectic Ordeal I"), _item("DungWeaponPunchF1", "Eclectic Ordeal I")]
    assert name_rules.dungeon_copies(held) == {}


def test_every_built_copy_is_titled_and_the_wiki_stands_over_a_rule(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    titles = source.titles()
    for key, title in name_rules.dungeon_copies(source.repo(ItemDetailRepo).as_list).items():
        assert title.endswith(" (Dungeon)")
        assert titles[key] in (title, wiki_names().get(key))


def test_a_hat_sharing_a_monster_s_name_takes_its_type() -> None:
    held = [_item("EquipmentHats43", "Snowman", kind="Premium Helmet"),
            _item("EquipmentHats1", "Plain Hat", kind="Premium Helmet"), _item("Bug9", "Scarab", kind="Bug")]
    assert name_rules.typed_items(held, ["Snowman", "Scarab"]) == {"item:EquipmentHats43": "Snowman (Premium Helmet)"}
