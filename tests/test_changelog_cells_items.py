"""A changelog cell holding an item's key draws the item."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.wiki.changelog_page.cells import Cells


class _Items:
    """The item table of a cut: two keys, one with no digit."""

    held = {"PremiumGem": "Gem", "EquipmentNametag46": "Wreath Nametag"}

    def item_name(self, internal: str) -> str:
        return self.held.get(internal, internal)

    def card_name(self, internal: str) -> str:
        return internal

    def recipe_at(self, tab: int, position: int) -> str:
        return f"{tab} {position}"

    def talent_at(self, index: int) -> str:
        return str(index)


def _drawn(value: str) -> str:
    return Cells("GemShopItemRepo", names=_Items()).side(value, FieldLine("Item", value, value), 1, None)


def test_any_key_the_item_table_holds_is_drawn_as_its_item() -> None:
    assert _drawn("PremiumGem") == "{{ItemDisplay|Gem}}"
    assert _drawn("EquipmentNametag46") == "{{ItemDisplay|Wreath Nametag}}"


def test_a_word_the_item_table_does_not_hold_stays_as_written() -> None:
    assert _drawn("Nametag") == "Nametag"
