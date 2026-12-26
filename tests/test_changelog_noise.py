"""What a changelog leaves out: rounding digits, game code and ranked lists."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.cells import Cells
from idleonwikibot.core.wiki.changelog_page.marking import gameplay, marking


def test_binary_rounding_digits_are_not_written() -> None:
    cell = Cells("CardPackEntryRepo").side("0.35669999999999985", FieldLine("Chance", "", ""), 1, None)
    assert cell == "0.3567"


def test_the_code_of_a_card_packs_conditions_is_hidden() -> None:
    assert all(marking().hides("CardPackEntryRepo", label) for label in ("States", "Picks", "Item computed", "Card tests", "Account tests 1"))


def test_each_entry_of_a_hidden_list_is_hidden() -> None:
    assert marking().hides("CardPackEntryRepo", "States 2")
    assert not marking().hides("ItemRepo", "States 2")


def test_a_stat_id_is_written_in_words() -> None:
    assert Cells("ItemRepo").side("PctSTR", FieldLine("Effect", "", ""), 1, None) == "Pct STR"


def test_a_monster_id_is_written_as_its_name() -> None:
    export: dict[str, Json] = {"Enemies/EnemyRepo": {"sheepB": {"displayName": "Bloque"}}}
    cell = Cells("EventBoxTableRepo", export=export).side("sheepB", FieldLine("Monster", "", ""), 1, None)
    assert cell == "Bloque"


def test_a_long_decimal_is_shortened() -> None:
    cell = Cells("EventBoxTableRepo").side("0.4749057239", FieldLine("Chance", "", ""), 1, None)
    assert cell == "0.4749"


def test_a_ranked_list_is_on_no_changelog() -> None:
    assert "PackMuleCraftRepo" not in gameplay()
    assert "PackMuleMaterialRepo" in gameplay()


def test_a_log_of_the_servers_shop_is_on_no_changelog() -> None:
    assert not {"PetMartOfferRepo", "PetMartPoolRepo", "PetMartStatRepo"} & set(gameplay())


def test_a_summing_helper_is_on_no_changelog() -> None:
    assert "WornItemRepo" not in gameplay()


def test_a_recipe_worked_down_is_on_no_row() -> None:
    assert marking().hides("AnvilRecipeRepo", "Detailed recipe")
    assert not marking().hides("AnvilRecipeRepo", "Components")


def test_astructured_value_is_said_in_words() -> None:
    from idleonwikibot.core.wiki.changelog_page.cells import structured

    assert structured('{"damage": 32, "defence0": null}') == "damage 32"
    assert structured('{"chance": null}') == "" and structured("[]") == ""
    assert structured('{"counts": [{"start": 1, "to": 9}]}') == "counts: (start 1, to 9)"
    assert structured("plain words") is None


def test_a_filler_is_nothing() -> None:
    assert all(marking().empty(one) for one in ("filler", "1 0 Filler", "Blank"))
    assert not marking().empty("Filler Paste")
