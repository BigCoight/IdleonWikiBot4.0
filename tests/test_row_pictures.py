"""A row's picture on the wiki, from the rules already kept and the files the wiki holds."""

from __future__ import annotations

from idleonwikibot.core.wiki.row_pictures import Pictures, RowPicture

FILES = Pictures(frozenset({"Royal Armory Upgrade 1.png", "Power Statue.png", "A Pair of Gems.png", "Twin.png", "twin.PNG"}))


def test_a_name_matches_its_file_exactly_or_loosely() -> None:
    assert FILES.held("Power Statue.png") == "Power Statue.png"
    assert FILES.held("A PAIR OF GEMS.png") == "A Pair of Gems.png"


def test_a_loose_name_two_files_share_matches_neither() -> None:
    assert FILES.held("TWIN.png") == ""


def test_a_systems_picture_rule_is_filled_from_the_row() -> None:
    assert FILES.of("ArmoryUpgradeRepo", {"name": "Kingsman Knights"}, 0, "Kingsman Knights") == RowPicture(
        file="Royal Armory Upgrade 1.png"
    )


def test_an_item_system_draws_the_item() -> None:
    assert FILES.of("CardRepo", {}, 3, "Magni Pufferfin Card") == RowPicture(item="Magni Pufferfin Card")


def test_otherwise_the_rows_own_name_is_its_file() -> None:
    assert FILES.of("StatueFlairRepo", {}, 0, "Power Statue") == RowPicture(file="Power Statue.png")


def test_a_file_the_wiki_lacks_is_never_named() -> None:
    assert not FILES.of("StatueFlairRepo", {}, 0, "Mystery Statue")
