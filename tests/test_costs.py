"""A row's declared cost: written from its fields, by its build's rule, drawn whole on both sides of a change."""

from __future__ import annotations

import re
from collections.abc import Iterator
from itertools import pairwise

import pytest

from idleonwikibot.core.diff.changelog.pages import FieldLine, Page, RowLine
from idleonwikibot.core.diff.data import FieldChange, RepoDiff, RowChange
from idleonwikibot.core.diff.presentation.model_style import styles
from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import costs
from idleonwikibot.core.wiki.changelog_page.marking import gameplay
from idleonwikibot.core.wiki.changelog_page.renames import renames_once
from idleonwikibot.core.wiki.changelog_page.rows import system
from idleonwikibot.core.wiki.history.shapes import objects
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.subclasses import descendants
from idleonwikibot.models.items.stamp_item import StampData
from idleonwikibot.models.overrides.tables.cost_rules import CostRulesFile
from idleonwikibot.models.world_3.construction.salt_lick.salt_lick import SaltLick
from idleonwikibot.models.world_6.sneaking.sneaking_upgrade import SneakingUpgrade
from idleonwikibot.models.world_7.sushi import MineheadUpgrade
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgradeRow,
)

LICK = SaltLick.meta_options.costs[0]


def test_a_cost_naming_a_field_the_row_does_not_hold_is_refused() -> None:
    with pytest.raises(TypeError, match="bass"):
        class Mistyped(Model):  # pyright: ignore[reportUnusedClass]
            base: int

            class Meta:
                costs = (Cost(formula="{bass} * L"),)


def test_a_cost_is_its_formula_and_the_sum_of_every_level() -> None:
    found = costs.priced(LICK, {"base_cost": 100, "cost_inc": 2, "max_level": 3}, LICK.formula)
    assert found is not None
    assert (found.formula, found.total) == ("floor(100 * pow(2, L))", 700)


def test_a_cost_is_drawn_whole_with_its_total() -> None:
    values: dict[str, Json] = {"item": "Critter1", "base_cost": 100, "cost_inc": 2, "max_level": 3}
    newest = override_file(CostRulesFile).cost[0].since
    assert costs.drawn(SaltLick, LICK, values, newest, "Froge") == (
        "Froge × <code>100 × 2^Level</code><br>'''Total to max:''' {{Numdisplay|700}}")


def test_each_build_is_priced_by_its_own_rule() -> None:
    cost = SneakingUpgrade.meta_options.costs[0]
    values: dict[str, Json] = {"position": 20, "cost_base": 5, "cost_exponent": 2}
    assert "<code>5 × 2^Level</code>" in costs.drawn(SneakingUpgrade, cost, values, "0.2.02", "Jade")
    assert "{{Numdisplay|50000000000}} × 2^Level" in costs.drawn(SneakingUpgrade, cost, values, "1.00", "Jade")


def test_a_build_whose_rule_is_not_known_says_the_parts_and_no_total() -> None:
    values: dict[str, Json] = {"item": "Critter1", "base_cost": 100, "cost_inc": 2, "max_level": 3}
    assert costs.drawn(SaltLick, LICK, values, "0.1.13", "Froge") == "Froge: base cost 100, cost inc 2"


def test_a_long_number_raised_to_a_power_is_in_brackets() -> None:
    assert costs.said("5 * pow(1000000000000000, L)") == "5 × ({{Numdisplay|1000000000000000}})^Level"


def test_a_price_paid_once_is_its_amount_and_what_is_paid() -> None:
    (cost,) = JadeEmporiumUpgradeRow.meta_options.costs
    assert costs.drawn(JadeEmporiumUpgradeRow, cost, {"price": 500}, "1.23", "Jade Coin") == "Jade Coin × {{Numdisplay|500}}"


def test_a_rename_is_said_on_the_thing_renamed_alone() -> None:
    def row(name: str, label: str) -> dict[str, Json]:
        return {"name": name, "fields": [{"label": label, "before": "Old", "after": "New"}]}

    assert renames_once([row("New", "Name"), row("Other", "Needs")]) == [row("New", "Renamed")]
    assert renames_once([row("Other", "Needs")]) == [row("Other", "Needs")]


def test_a_power_of_a_power_reads_in_brackets() -> None:
    material = StampData.meta_options.costs[1]
    found = costs.priced(material, {"material_cost_base": 4, "material_cost_growth": 5, "upgrade_interval": 5}, material.formula)
    assert found is not None
    assert costs.said(found.formula) == "4 × 5^((round(Level ÷ 5) − 1)^0.8)"


def test_a_changed_cost_is_one_line_and_its_columns_none() -> None:
    row: dict[str, Json] = {"item": "Refinery1", "desc": "+4 Obol slots. More.", "baseCost": 10, "maxLevel": 8, "costInc": 2.3, "displayName": "Redox Salts"}
    changes = (("baseCost", 100, 10), ("costInc", 1.92, 2.3), ("item", "Critter1", "Refinery1"))
    lines = (FieldLine("Item", "Critter1", "Refinery1"), FieldLine("Base cost", "100", "10"), FieldLine("Cost inc", "1.92", "2.3"))
    repo = RepoDiff("SaltLickRepo", changed=[RowChange("1", tuple(FieldChange(*one) for one in changes))], rows={"1": row})
    page = Page("data", "SaltLickRepo", "Salt Lick", rows=[RowLine("changed", "Redox Salts", "1", lines)])
    drawn = system(page, repo, set(), builds=("1.16", "1.17"))
    assert drawn is not None
    (one,) = objects(drawn["changed"])
    assert one["name"] == "+4 Obol slots"
    (field,) = objects(one["fields"])
    assert field["label"] == "Cost per level"
    assert "100 × 1.92^Level" in str(field["before"]) and "10 × 2.3^Level" in str(field["after"])


def test_a_new_last_level_alone_is_no_change_of_the_cost() -> None:
    row: dict[str, Json] = {"item": "Refinery1", "desc": "+4 Obol slots. More.", "baseCost": 10, "maxLevel": 9, "costInc": 2.3}
    repo = RepoDiff("SaltLickRepo", changed=[RowChange("1", (FieldChange("maxLevel", 8, 9),))], rows={"1": row})
    page = Page("data", "SaltLickRepo", "Salt Lick", rows=[RowLine("changed", "Redox Salts", "1", (FieldLine("Max level", "8", "9"),))])
    drawn = system(page, repo, set(), builds=("1.16", "1.17"))
    assert drawn is not None
    assert [field["label"] for field in objects(objects(drawn["changed"])[0]["fields"])] == ["Max level"]


def _declared() -> dict[tuple[str, str], type[Model]]:
    assert list(all_repositories())  # every model is loaded by its repository
    return {(costs.declarer(one, cost).__name__, cost.label): one for one in descendants(Model)
            for cost in one.meta_options.costs if cost.held is None}


def test_every_declared_cost_says_the_builds_it_holds_on() -> None:
    held = override_file(CostRulesFile)
    assert {(one.model, one.label) for one in held.cost} == set(_declared())
    for key in _declared():
        spans = sorted((costs.build_place(one.since), costs.build_place(one.until)) for one in held.earlier if (one.model, one.label) == key)
        today = next(costs.build_place(one.since) for one in held.cost if (one.model, one.label) == key)
        assert all(since <= until for since, until in spans)
        assert all(before[1] < after[0] for before, after in pairwise([*spans, (today, today)]))


def test_a_cost_by_the_rows_place_takes_it_from_the_table() -> None:
    (cost,) = MineheadUpgrade.meta_options.costs
    values: dict[str, Json] = {"cost_exponent": 2, "max_level": 3}
    newest = next(one.since for one in override_file(CostRulesFile).cost if one.model == "MineheadUpgrade")
    assert "<code>7 × 2^Level</code>" in costs.drawn(MineheadUpgrade, cost, {**values, "place": 2}, newest, "")
    assert costs.drawn(MineheadUpgrade, cost, {**values, "place": None}, newest, "") == "cost exponent 2"


def test_a_price_that_turns_at_a_level_says_both() -> None:
    assert costs.said("jsround(ifless(L, 3, 2, 5 * pow(2, L)))") == "2 below level 3, then 5 × 2^Level"


def test_an_upgrade_of_one_level_is_its_price_alone() -> None:
    values: dict[str, Json] = {"item": "Critter1", "base_cost": 100, "cost_inc": 2, "max_level": 1}
    newest = override_file(CostRulesFile).cost[0].since
    assert costs.drawn(SaltLick, LICK, values, newest, "Froge") == "Froge × {{Numdisplay|100}}"


#: A field that is a part of a price: a base, or what a price grows by.
PRICED = re.compile(r"cost_(?:growth|increment|inc|scal|exponent|formula|base)|base_cost|gp_(?:base|increase)")

#: The models whose price a history draws by its parts, and why.
IN_PARTS = {
    "AlchemyBubble": "only the Liquid Shop's rows hold it, beside the amounts of what they are paid in",
    "CompassUpgradeRow": "the price follows the upgrade's place in its path, which the row does not hold",
    "GamingImport": "two halves of one number, drawn as that number",
    "GamingSuperbitRow": "two halves of one number, drawn as that number",
    "OrionFeather": "the rows of Orion's and Poppy's own tables, which draw the price",
}


def _held_models(style: RowStyle) -> Iterator[type[Model]]:
    if style.model is not None:
        yield style.model
    for below in style.nested.values():
        yield from _held_models(below)


def test_a_model_with_the_parts_of_a_price_says_how_they_form_it() -> None:
    models = {one for name in gameplay() if name in styles() for one in _held_models(styles()[name])}
    undeclared = {one.__name__ for one in models
                  if not one.meta_options.costs and any(PRICED.search(name) for name in one.model_fields if name not in one.declared("hide"))}
    assert undeclared == set(IN_PARTS), "declare the price (Meta.costs), or say here why it is drawn by its parts"
