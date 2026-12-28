"""How a changed value reads: paired list entries, sentences, filled marks, a curve's levels, a refilled place."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.pages import FieldLine, Page, RowLine
from idleonwikibot.core.diff.changelog.pairing import paired
from idleonwikibot.core.diff.component_subjects import (
    component_said,
    custom_requirement_said,
)
from idleonwikibot.core.diff.data import ExportDiff, FieldChange, RepoDiff, RowChange
from idleonwikibot.core.diff.stored_change import Stored
from idleonwikibot.core.diff.subject import UNRESOLVED, Subject, SubjectKind
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.changelog_page.curve_levels import level_line
from idleonwikibot.core.wiki.changelog_page.fills import entry_of, filled
from idleonwikibot.core.wiki.changelog_page.marking import gameplay
from idleonwikibot.core.wiki.changelog_page.rows import HOVER_CARDS, system
from idleonwikibot.core.wiki.history.entities import kind_of, named_by
from idleonwikibot.core.wiki.history.pairs import DrawnTable, pair_of
from idleonwikibot.core.wiki.history.shapes import objects, text
from idleonwikibot.core.wiki.subject_drawings import drawing
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models.npcs.dialogue import NpcCustomRequirement


def _curve(per: float, **more: Json) -> dict[str, Json]:
    return {"kind": "add", "per": per, "base": 0, "every": 0, "x1": 0, "x2": 0, "round": "", "formula": "", **more}


def _named(one: Json) -> str:
    return str(one.get("name") or "") if isinstance(one, dict) else ""


def _component(kind: str, item: str, quantity: float) -> Subject:
    return component_said(Component.from_entry({"kind": kind, "item": item, "quantity": quantity}), UNRESOLVED)


def _drawn(line: FieldLine, before: Json, after: Json, slug: str = "SailingArtifactRepo", field: str = "worth") -> dict[str, Json]:
    page = Page(kind="data", slug=slug, title="Things", rows=[RowLine(kind="changed", title="0", key="0", fields=(line,))])
    row: dict[str, Json] = {"name": "Moai Head", "shopName": "Slot 1", field: after}
    repo = RepoDiff(slug, changed=[RowChange("0", (FieldChange(field, before, after),))], rows={"0": row})
    return system(page, repo, set(), builds=("1.00", "1.01")) or {}


def test_a_lists_entries_are_paired_by_what_they_are() -> None:
    frog: Json = {"item": "Frog Leg", "quantity": 1}
    more: Json = {"item": "Frog Leg", "quantity": 5}
    bean: Json = {"item": "Bean", "quantity": 1}
    assert paired([frog, bean], [bean, more], _named) == [(1, frog, more)]
    assert paired([frog], [bean], _named) == [(0, frog, None), (0, None, bean)]
    assert paired([1, 2, 3], [1, 5, 3], _named) == [(1, 2, 5)]
    assert paired([frog, bean], [bean, frog], _named) == []


def test_a_reward_reads_as_its_amount_of_what_it_is() -> None:
    assert _component("Coin", "COIN", 30).said == "30x Coins"
    assert _component("Experience", "Experience1", 15).said == "15x Mining Experience"
    liquid = _component("Liquid", "4", 2)
    assert (liquid.said, liquid.kind, liquid.argument) == ("2x Liquid 4", SubjectKind.Liquid, "4")
    assert drawing(SubjectKind.Liquid, liquid.argument) == "{{Liquid|4}}"


def test_a_quests_condition_is_one_sentence() -> None:
    need = NpcCustomRequirement.from_entry({"description": "Kill Frogs", "target": "25", "comparison": "GreaterEqual", "start": "0"})
    assert custom_requirement_said(need, UNRESOLVED).said == "Kill Frogs ≥ 25, counted from 0"


def test_each_mark_reads_its_own_curve_and_a_mark_before_a_number_is_a_plus() -> None:
    talent: Json = {"name": "Fireball", "detail": {"bonusCurve": _curve(2), "secondCurve": _curve(3)}}
    tree: Json = {"talents": [talent]}
    assert filled("{ damage, } speed", entry_of(tree, "Fireball")) == "{2 per level} damage, {3 per level} speed"
    assert filled("{10% Drop Rate", {}) == "+10% Drop Rate"
    assert filled("{% and ^", {"markCurves": {"{": _curve(1), "^": _curve(4)}}) == "{1 per level}% and {4 per level}"


def test_a_changed_curve_is_read_at_the_levels_the_two_differ() -> None:
    old: Json = {"bonusCurve": _curve(2), "maxLevel": 500}
    new: Json = {"bonusCurve": _curve(3), "maxLevel": 500}
    assert level_line(old, new) == {
        "label": "At level 100 · 500", "before": "{{Numdisplay|200}} · {{Numdisplay|1000}}",
        "after": "{{Numdisplay|300}} · {{Numdisplay|1500}}"}
    assert level_line(old, old) is None


def test_a_place_another_thing_fills_is_one_that_came_and_one_that_left() -> None:
    drawn = _drawn(FieldLine("Item", "Bean", "Frog Leg"), "Bean", "Frog Leg", "GemShopItemRepo", "item")
    assert "changed" not in drawn
    assert [one["fields"] for one in objects(drawn["new"])] == [[{"label": "Item", "after": "Frog Leg"}]]
    assert [one["fields"] for one in objects(drawn["removed"])] == [[{"label": "Item", "before": "Bean"}]]


def test_a_field_drawn_alike_on_both_sides_did_not_change() -> None:
    assert _drawn(FieldLine("Worth", "Frog", "Frog"), "a", "b") == {}


def test_an_item_its_build_could_not_name_takes_a_later_builds_name() -> None:
    repo = RepoDiff("BeanstalkFoodRepo", added=["FoodG14"], rows={"FoodG14": {"item": "FoodG14"}}, order=["FoodG14"])
    stored = Stored("a", "b", "", "", ExportDiff("a", "b", [repo]), {"BeanstalkFoodRepo": 1}, {"BeanstalkFoodRepo": 1})
    names = [text(objects(pair_of(stored, None, later).tables[0].entry["new"])[0], "name") for later in ({"FoodG14": "Golden Cake"}, {})]
    assert names == ["{{ItemDisplay|Golden Cake}}", "FoodG14"]


def _slab(before: list[str], after: list[str], renamed: tuple[RowChange, ...] = ()) -> RepoDiff:
    """The Slab's comparison, from its items in order on either build."""
    rows: dict[str, dict[str, Json]] = {
        one: {"order": at, "internalName": one, "displayName": f"{one} hat"} for held in (before, after) for at, one in enumerate(held)
    }
    moved = tuple(
        RowChange(one, (FieldChange("order", before.index(one), at),)) for at, one in enumerate(after)
        if one in before and before.index(one) != at
    )
    return RepoDiff(
        "SlabItemOrderRepo", added=[one for one in after if one not in before],
        removed=[one for one in before if one not in after], changed=[*moved, *renamed], rows=rows, order=list(rows),
    )


def _slab_tables(repo: RepoDiff) -> list[DrawnTable]:
    held = {repo.name: len(repo.rows)}
    return pair_of(Stored("a", "b", "", "", ExportDiff("a", "b", [repo]), held, held)).tables


def test_the_slab_says_which_items_came_and_left_and_never_where_they_moved() -> None:
    came, = _slab_tables(_slab(["Red", "Blue"], ["Green", "Red", "Blue"]))
    assert (came.area, came.system, came.entry["name"], came.entry["table"]) == ("World 5", "The Slab", "The Slab", "The Slab")
    assert ([text(one, "key") for one in objects(came.entry["new"])], "changed" in came.entry, "removed" in came.entry) == (["Green"], False, False)
    assert objects(came.entry["new"])[0]["fields"] == []
    left, = _slab_tables(_slab(["Red", "Blue"], ["Blue"]))
    assert ([text(one, "key") for one in objects(left.entry["removed"])], "changed" in left.entry, "new" in left.entry) == (["Red"], False, False)


def test_a_table_a_build_brings_links_its_items_by_name_past_the_limit() -> None:
    def names(count: int, held: int) -> set[str]:
        """How the rows of a list of ``count`` items read, the older build holding ``held`` rows of it."""
        repo = _slab([], [f"Hat{at}" for at in range(count)])
        stored = Stored("a", "b", "", "", ExportDiff("a", "b", [repo]), {repo.name: held}, {repo.name: count})
        return {text(one, "name").replace(text(one, "key"), "")
                for table in pair_of(stored).tables for one in objects(table.entry["new"])}

    assert names(HOVER_CARDS, 0) == {"{{ItemDisplay| hat}}"}
    assert names(HOVER_CARDS + 1, 0) == {"[[ hat]]"}
    assert names(HOVER_CARDS + 1, 5) == {"{{ItemDisplay| hat}}"}


def test_a_linked_item_names_its_article() -> None:
    assert named_by("[[Red hat]]") == named_by("{{ItemDisplay|Red hat}}") == "Red hat"


def test_a_reordered_slab_draws_nothing() -> None:
    assert _slab_tables(_slab(["Red", "Blue", "Green"], ["Green", "Red", "Blue"])) == []


def test_an_item_the_game_renamed_is_not_a_change_of_the_slab() -> None:
    renamed = RowChange("Red", (FieldChange("displayName", "Red cap", "Red hat"),))
    assert _slab_tables(_slab(["Red"], ["Red"], (renamed,))) == []


def test_the_slab_is_on_its_own_article_and_no_items() -> None:
    assert "SlabItemOrderRepo" in gameplay()
    assert kind_of("SlabItemOrderRepo") is None and kind_of("ItemRepo") == "item"
