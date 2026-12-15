"""A max level a subject counts itself, drawn as ``Module:Max Level`` draws a rule's."""

from __future__ import annotations

from idleonwikibot.core.wiki.max_levels import Counted, counted_level

NAMED = {
    "flat": {"name": "Flat", "system": "Bribes", "page": "Bribes", "picture": ""},
    "levels": {"name": "Levels", "system": "Salt Lick", "page": "Salt Lick", "text": "+{ Max"},
    "bought": {"name": "Bought", "system": "Gem Shop", "page": "Gem Shop"},
    "tiers": {"name": "Tiers", "system": "Artifacts", "page": "Sailing"},
    "open": {"name": "Open", "system": "Atom Collider", "page": "Atom Collider"},
}


def test_each_kind_of_count_is_drawn_with_its_most() -> None:
    held = counted_level(NAMED, 100, {
        "flat": Counted(4, 1), "levels": Counted(2, 10), "bought": Counted(5, 4, "purchase"),
        "tiers": Counted(25, 7, "tier")}, 400)
    flat, levels, bought, tiers = held["sources"]
    assert flat == {"name": "Flat", "system": "Bribes", "page": "Bribes", "fixed": 4, "most": 4}
    assert levels == {"name": "Levels", "system": "Salt Lick", "page": "Salt Lick", "text": "+{ Max",
                      "perLevel": 2, "mostLevels": 10, "most": 20}
    assert (bought["per"], bought["most"]) == ("purchase", 20)
    assert (tiers["perLevel"], tiers["per"], tiers["most"], "fixed" in tiers) == (25, "tier", 175, False)
    assert (held["base"], held["adds"], held["most"]) == (100, 4 + 20 + 20 + 175, 400)


def test_a_source_with_no_top_leaves_the_level_open() -> None:
    held = counted_level(NAMED, 101, {"flat": Counted(4, 1), "open": Counted(1, None)}, 105)
    assert (held["adds"], held["most"]) == (None, None)
    assert held["sources"][1] == {
        "name": "Open", "system": "Atom Collider", "page": "Atom Collider", "perLevel": 1, "most": None}
