"""The History's data pages, from stored comparisons: whose article a row is on, and what a row leaves out."""

from __future__ import annotations

from pathlib import Path

from pydantic import TypeAdapter

from idleonwikibot.core.diff.data import (
    ExportDiff,
    FieldChange,
    RepoDiff,
    RowChange,
)
from idleonwikibot.core.diff.stored_change import Stored
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.marking import marking
from idleonwikibot.core.wiki.history import pages
from idleonwikibot.core.wiki.history.entities import Entities
from idleonwikibot.core.wiki.history.left_out import kept_fields, kept_table
from idleonwikibot.core.wiki.history.limited import periods
from idleonwikibot.core.wiki.history.pairs import DrawnTable, Pair
from idleonwikibot.core.wiki.history.shapes import EntityPage, Entry, SystemPage
from idleonwikibot.core.wiki.history.sources import source_changes
from idleonwikibot.core.wiki.history.subject import claimed

FIXTURES = Path(__file__).parent / "fixtures" / "history"
SWORD = Entities({("ItemRepo", "Sword1"): ("item", "Wooden Sword")}, frozenset({("ItemRepo", "Sword1"), ("ItemRepo", "Gem")}))


def _pair(old: str, new: str, *tables: DrawnTable, added: dict[str, list[str]] | None = None) -> Pair:
    return Pair(old, new, tables=list(tables), added=added or {}, held=frozenset({"ItemRepo"}))


def _items(side: str, key: str, name: str) -> DrawnTable:
    row: Json = {"name": name, "key": key, "fields": [{"label": "Damage", "after": "5"}]}
    return DrawnTable("Items", "Items", {"name": "Item", "repository": "ItemRepo", side: [row]})


def test_an_entity_is_on_the_page_of_its_titles_md5() -> None:
    assert pages.bucket("item", "Copper Ore") == "0f"
    assert pages.bucket("item", "Copper Ore") != pages.bucket("enemy", "Copper Ore")


def test_a_row_is_on_its_keys_article_whatever_its_build_called_it() -> None:
    found = pages.histories([_pair("a", "b", _items("changed", "Sword1", "{{ItemDisplay|Old Stick}}"))], SWORD, {"b": "2026-01-02"})
    history = found.entities["item", "Wooden Sword"]
    assert [(one["build"], one.get("date")) for one in history["builds"]] == [("b", "2026-01-02")]
    assert ("item", "Old Stick") not in found.entities


def test_a_key_without_an_article_is_on_none_and_a_gone_key_keeps_its_name() -> None:
    tables = _items("removed", "Gone", "{{ItemDisplay|Lost Hat}}"), _items("changed", "Gem", "{{ItemDisplay|Gem}}")
    found = pages.histories([_pair("a", "b", *tables)], SWORD, {})
    assert {title for _kind, title in found.entities} == {"Wooden Sword", "Lost Hat"}


def test_the_introducing_build_is_the_pair_that_gained_the_row() -> None:
    older, newer = _pair("a", "b", added={"ItemRepo": ["Sword1"]}), _pair("b", "c")
    assert pages.histories([older, newer], SWORD, {}).entities["item", "Wooden Sword"].get("introduced") == {"build": "b"}
    held = pages.histories([newer], SWORD, {}).entities["item", "Wooden Sword"]
    assert held.get("introduced") == {"build": "b", "before": True}


def test_a_new_build_adds_its_own_entry_and_leaves_the_older_ones_as_they_were() -> None:
    older = _pair("a", "b", _items("changed", "Sword1", "Sword"))
    before = pages.histories([older], SWORD, {}).entities["item", "Wooden Sword"]["builds"]
    after = pages.histories([older, _pair("b", "c", _items("changed", "Sword1", "Sword"))], SWORD, {})
    builds = after.entities["item", "Wooden Sword"]["builds"]
    assert [one["build"] for one in builds] == ["c", "b"]
    assert builds[1:] == before


def test_claimed_rows_are_on_their_own_articles() -> None:
    assert claimed("TalentTreeRepo", "RAGE BASICS", {}) == ("class", "Warrior")
    assert claimed("TalentTreeRepo", "BLOOD BERSERKER", {}) == ("class", "Blood Berserker")
    assert claimed("TalentTreeRepo", "SPECIAL TALENT 1", {"special": True}) is None
    assert claimed("AnvilRecipeRepo", "Sword1", {"tab": 2}) == ("system", "Smithing/Anvil Tab 2")
    assert claimed("GemShopItemRepo", "Usables/Limited Specials/5", {}) == ("system", "Gem Shop/Limited Specials")
    assert claimed("GemShopItemRepo", "Usables/Cards/1", {}) is None


def test_an_offers_periods_run_from_the_build_it_came_to_the_last_that_held_it() -> None:
    slot, other = "Usables/Limited Specials/1", "Usables/Limited Specials/2"
    found = periods([
        ("a", "b", [(slot, "Hat", "Cape")]),
        ("b", "c", [(other, "", "Cape"), (slot, "Cape", "Ring")]),
        ("c", "d", [(other, "Cape", "")]),
        ("d", "e", [(slot, "Ring", "Hat")]),
    ])
    assert found == {"Hat": [["e", ""], ["a", "a"]], "Cape": [["b", "c"]], "Ring": [["c", "d"]]}


def _source(name: str, chance: float, table: str = "", origin: str = "DropTableRepo") -> Json:
    return {"kind": "Drop", "reference": name, "name": name, "origin": origin,
            "additional": {"quantity": 1, "chance": chance, "table": table, "rolls": None}}


def _stored(before: list[Json], after: list[Json]) -> Stored:
    repo = RepoDiff("ItemSourceRepo", "Items", changed=[RowChange("Hat", (FieldChange("sources", before, after),))])
    counts = {"ItemSourceRepo": 1, "DropTableRepo": 1}
    return Stored("a", "b", "", "", ExportDiff("a", "b", [repo]), counts, {**counts, "NewRepo": 3})


def test_a_shared_tables_monsters_are_one_source_never_named_as_the_game_names_it() -> None:
    before = [_source(f"Mob {at}", 0.5, "DropTable13") for at in range(70)]
    (change,) = source_changes(_stored(before, []), str)["Hat"]
    assert change == {"kind": "Drop", "name": "Mob 0, Mob 1, Mob 2 and 67 more",
                      "before": "{{Numdisplay|1}}x ({{Chancedisplay|0.5}})"}


def test_a_source_moves_only_with_its_terms_and_a_table_first_read_is_no_news() -> None:
    same = _source("Frog", 0.1)
    assert source_changes(_stored([same], [same, _source("Bug", 0.2, origin="NewRepo")]), str) == {}
    (change,) = source_changes(_stored([same], [_source("Frog", 0.2)]), str)["Hat"]
    assert (change.get("before"), change.get("after")) == (
        "{{Numdisplay|1}}x ({{Chancedisplay|0.1}})", "{{Numdisplay|1}}x ({{Chancedisplay|0.2}})")


def test_a_source_that_changed_says_only_the_terms_that_differ() -> None:
    table = [_source("Frog", 0.1, "DropTable13"), _source("Bug", 0.2, "DropTable13")]
    (change,) = source_changes(_stored(table, [*table, _source("Bee", 0.3, "DropTable13")]), str)["Hat"]
    assert (change.get("before"), change.get("after")) == ("", "{{Numdisplay|1}}x ({{Chancedisplay|0.3}})")
    assert source_changes(_stored(table, table[::-1]), str) == {}


def test_what_a_recipe_works_out_from_its_components_recipes_is_left_out() -> None:
    price: Json = {"label": "Sell price", "before": "2", "after": "3"}
    components: Json = {"label": "Components 1", "before": "2x Bean", "after": "3x Bean"}
    opened: Json = {"label": "Detailed recipe", "inside": [{"label": "Totals 1", "before": "2x Bean", "after": "3x Bean"}]}
    whole: Entry = {"label": "Recipe", "inside": [components, opened, price]}
    unmoved: Entry = {"label": "Recipe", "inside": [opened, price]}
    assert kept_fields([{"label": "Sell price", "after": "9"}, whole, unmoved]) == [
        {"label": "Sell price", "after": "9"}, {"label": "Recipe", "inside": [components]}]
    row: Json = {"name": "Hat", "key": "Hat", "fields": [opened, price]}
    assert kept_table({"name": "Recipe", "repository": "AnvilRecipeRepo", "changed": [row]}) is None


def test_a_second_wording_what_code_reads_and_printed_objects_are_left_out() -> None:
    labels = ("Scaling", "Bonus per level", "Dollar curve", "At level 100", "At level 1,000", "Reads", "Bonus reads")
    fields: list[Entry] = [{"label": label, "after": "2"} for label in labels]
    fields.append({"label": "Bonus", "after": '{"rule": "MonumentHourBonus", "arguments": [0]}'})
    assert [one["label"] for one in kept_fields(fields)] == ["Scaling", "At level 100"]
    assert [one["label"] for one in kept_fields([{"label": "Bonus per level", "after": "2"}])] == ["Bonus per level"]


def test_no_place_or_internal_table_name_stands_alone() -> None:
    drops: Entry = {"label": "Drops", "inside": [{"label": "3", "after": "DropTable4 (0.1)"}]}
    row: Json = {"name": "36", "key": "36", "fields": [drops]}
    table = kept_table({"name": "Dialogue", "repository": "X", "new": [row, {"name": "36", "key": "37", "fields": [drops]}]})
    assert table == {"name": "Dialogue", "repository": "X", "new": [
        {"name": "Dialogue 36", "key": "36", "fields": [
            {"label": "Drops", "inside": [{"label": "Drops 3", "after": "Shared drop table (0.1)"}]}]}]}


def test_what_a_dialogue_line_checks_is_said_by_its_quest() -> None:
    assert all(marking().hides("NpcRepo", label) for label in ("Level requirement", "Level type"))


def test_the_cut_pages_are_the_shape_the_module_draws() -> None:
    system = TypeAdapter(SystemPage).validate_json((FIXTURES / "system.json").read_bytes())
    entities = TypeAdapter(EntityPage).validate_json((FIXTURES / "entities.json").read_bytes())
    assert system["history"]["builds"]
    assert {key.partition(":")[0] for key in entities["entities"]} == {"item", "enemy", "npc", "class"}


def _slab(side: str) -> DrawnTable:
    row: Json = {"name": "{{ItemDisplay|Wooden Sword}}", "key": "Sword1", "fields": []}
    return DrawnTable("World 5", "The Slab", {"name": "The Slab", "repository": "SlabItemOrderRepo", side: [row]})


def _listed(*pairs: Pair) -> dict[str, list[tuple[str | None, str | None]]]:
    builds = pages.histories(list(pairs), SWORD, {}).entities["item", "Wooden Sword"]["builds"]
    found = {one["build"]: [(said.get("before"), said.get("after")) for said in one.get("listed", [])] for one in builds}
    return {build: said for build, said in found.items() if said}


def test_an_item_joining_a_list_after_its_arrival_says_so() -> None:
    came = _pair("a", "b", added={"ItemRepo": ["Sword1"]})
    founded = _pair("b", "c", _slab("new"))
    assert _listed(came, founded, _pair("c", "d", _slab("new"))) == {"d": [(None, "Added")]}
    assert _listed(founded, _pair("c", "d", _slab("new"))) == {"d": [(None, "Added")]}


def test_the_build_that_brings_a_list_adds_no_one_to_it() -> None:
    came = _pair("a", "b", added={"ItemRepo": ["Sword1"]})
    assert _listed(came, _pair("b", "c", _slab("new"))) == {}


def test_an_item_arriving_on_the_list_says_nothing_of_it() -> None:
    founded = _pair("a", "b", _slab("new"))
    assert _listed(founded, _pair("b", "c", _slab("new"), added={"ItemRepo": ["Sword1"]})) == {}


def test_an_item_leaving_a_list_always_says_so() -> None:
    came = _pair("a", "b", _slab("removed"), added={"ItemRepo": ["Sword1"]})
    assert _listed(came) == {"b": [("Removed", None)]}


def test_a_new_place_on_a_list_is_never_said_and_builds_stay_newest_first() -> None:
    changed = _items("changed", "Sword1", "Sword")
    history = pages.histories([_pair("a", "b", _slab("changed")), _pair("b", "c", changed)], SWORD, {})
    assert [one["build"] for one in history.entities["item", "Wooden Sword"]["builds"]] == ["c"]
    between = [_pair("a", "b", changed), _pair("b", "c", _slab("removed")), _pair("c", "d", changed)]
    assert [one["build"] for one in pages.histories(between, SWORD, {}).entities["item", "Wooden Sword"]["builds"]] == ["d", "c", "b"]
