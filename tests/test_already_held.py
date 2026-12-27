"""A table with no rows on the older build is new only where that build's code did not hold it."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import JsonLike
from idleonwikibot.core.wiki.changelog_page.already_held import held_by, held_rows

ROWS: list[JsonLike] = [{"name": "Old Thing", "desc": f"Boosts_your_damage_by_a_lot_number_{n}"} for n in range(3)]


def test_descriptions_written_in_the_older_build_mean_it_held_the_table() -> None:
    bundle = b" ".join(str(row["desc"]).encode() for row in ROWS if isinstance(row, dict))
    assert held_by(ROWS, [], bundle)


def test_descriptions_the_older_build_lacks_are_new_whatever_sections_it_names() -> None:
    assert not held_by(ROWS, ["ShopList"], b"function ShopList() Old Thing")


def test_without_descriptions_every_declared_section_decides() -> None:
    rows: list[JsonLike] = [{"name": "Old Thing", "cost": 5}]
    assert held_by(rows, ["ShopList", "CostList"], b"ShopList:CostList:")
    assert not held_by(rows, ["ShopList", "CostList"], b"ShopList: CostListing")
    assert not held_by(rows, [], b"Old Thing")


def test_the_places_a_row_names_are_no_evidence() -> None:
    rows: list[JsonLike] = [{"map": f"Where The Branches End {n}", "world": "Over The Far Blunder Hills"} for n in range(4)]
    assert not held_by(rows, [], b"Where The Branches End 0 1 2 3 Over The Far Blunder Hills")


def test_a_row_the_older_build_lacks_is_new_among_rows_it_held() -> None:
    old: list[JsonLike] = [
        {"name": "Health Booster", "detail": {"description": "Increases your max health by {"}},
        {"name": "Mana Booster", "detail": {"description": "Increases your max mana by {"}},
        {"name": "Spare Change", "cost": 5},
    ]
    new: list[JsonLike] = [
        {"name": "Void Radius", "detail": {"description": "Your kills each count as more monsters"}},
        {"name": "Species Epoch", "detail": {"description": "Increases your max health by {"}},
    ]
    bundle = b"Health_Booster Mana_Booster Spare_Change Increases_your_max_health_by_{ Increases_your_max_mana_by_{"
    assert held_rows([*old, *new], [], bundle) == [True, True, True, False, False]


def test_a_name_no_build_writes_counts_against_no_row() -> None:
    rows: list[JsonLike] = [{"name": f"Composed Tier {n}", "desc": "Boosts your damage by a lot"} for n in range(3)]
    assert held_rows(rows, [], b"Boosts_your_damage_by_a_lot") == [True, True, True]
