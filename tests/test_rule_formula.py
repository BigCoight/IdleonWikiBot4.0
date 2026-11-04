"""A game rule's price written as a cost formula, and every page that prices from one.

The library is tested on rules kept here, in the bundle's own writing. Each
page that prices from a rule is tested on one build per distinct value of the
rule its archive holds: the page builds (each row's formula is checked against
the rule run level by level as it is written), its prices rise with level, and
its total is the formula's sum.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import pytest

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT
from idleonwikibot.core.logic.rule_choices import named_calls
from idleonwikibot.core.logic.run_rule import exact_levels
from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleRefused, reads, rule_cost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_2.arcade.arcade_page_views import ArcadeShopBonusView
from idleonwikibot.subjects.account.minigames import minigames
from idleonwikibot.subjects.account.upgrade_vault import upgrade_vault
from idleonwikibot.subjects.world_1.dungeons import dungeon_items
from idleonwikibot.subjects.world_1.orion import orion
from idleonwikibot.subjects.world_2.arcade import arcade
from idleonwikibot.subjects.world_2.poppy import poppy
from idleonwikibot.subjects.world_3.atom_collider import atom_collider
from idleonwikibot.subjects.world_3.bubba import bubba
from idleonwikibot.subjects.world_4.breeding import breeding_tables
from idleonwikibot.subjects.world_5.the_caverns import camp, workshop
from idleonwikibot.subjects.world_6.compass import windwalker
from idleonwikibot.subjects.world_6.farming import farming
from idleonwikibot.subjects.world_6.grimoire import grimoire
from idleonwikibot.subjects.world_6.royal_armory import royal_armory
from idleonwikibot.subjects.world_6.sneaking import sneaking
from idleonwikibot.subjects.world_6.tesseract import tesseract
from idleonwikibot.subjects.world_7.minehead import minehead
from idleonwikibot.subjects.world_7.spelunking import shop
from idleonwikibot.subjects.world_7.sushi_station import sushi_station


def rule(expression: str, inputs: tuple[str, ...] = ("t",), statements: tuple[str, ...] = ()) -> GameRule:
    return GameRule(name="Test.Cost", inputs=inputs, statements=statements, expression=expression)


#: An arcade-shaped rule: two levels priced on their own, a row-chosen branch,
#: a discount term, and the game's rounding.
STEPPED = rule(
    '101==a.engine.getGameAttribute("ArcadeUpg")[0|t]?2:100==a.engine.getGameAttribute("ArcadeUpg")[0|t]?5:'
    '39==t?Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX("GoldBallz")/100)'
    '*(5+3*c.asNumber(a.engine.getGameAttribute("ArcadeUpg")[0|t]))):'
    'Math.round(Math.max(.6,1-k._customBlock_StampBonusOfTypeX("GoldBallz")/100)'
    '*(5+(3*c.asNumber(a.engine.getGameAttribute("ArcadeUpg")[0|t])+'
    'Math.pow(c.asNumber(a.engine.getGameAttribute("ArcadeUpg")[0|t]),1.3))))'
)
STAMP = 'StampBonusOfTypeX("GoldBallz")'
LEVEL = "ArcadeUpg[t]"


def test_flat_steps_are_kept_out_of_the_formula() -> None:
    found = rule_cost(STEPPED, [0], LEVEL, {STAMP: 0})
    assert found.steps == {100: 5, 101: 2}
    assert found.first_step == 100
    assert found.formula == "jsround(5 + (3 * L + pow(L, 1.3)))"
    with pytest.raises(ValueError):
        found.total(0, 101)


def test_the_row_and_the_bindings_are_worked_out() -> None:
    assert rule_cost(STEPPED, [39], LEVEL, {STAMP: 0}).formula == "jsround(5 + 3 * L)"
    assert rule_cost(STEPPED, [39], LEVEL, {STAMP: 100}).formula == "jsround(0.6 * (5 + 3 * L))"


def test_the_formula_is_the_rule_at_every_level() -> None:
    for row, stamp in ((0, 0), (0, 100), (39, 0)):
        found = rule_cost(STEPPED, [row], LEVEL, {STAMP: stamp})
        for level in range(0, 102):
            game = STEPPED.run(row, bindings={LEVEL: level, STAMP: stamp})
            assert found.at(level) == game, (row, stamp, level)


def test_a_test_on_the_level_below_the_head_is_the_gadgets() -> None:
    found = rule_cost(rule('5>a.engine.getGameAttribute("Lv")[0|t]?1:a.engine.getGameAttribute("Lv")[0|t]'), [0], "Lv[t]")
    assert found.formula == "ifless(L, 5, 1, L)"
    assert [found.at(level) for level in (4, 5, 6)] == [1, 5, 6]


def test_locals_computed_from_the_level_are_written_in() -> None:
    # A scratch value on the game's DNSM map, set and read back, as several rules do.
    found = rule_cost(
        rule(
            'e=a.engine.getGameAttribute("DNSM"),e.h.Cost=2*a.engine.getGameAttribute("Lv")[0|t],'
            'c.asNumber(a.engine.getGameAttribute("DNSM").h.Cost)+1'
        ),
        [0],
        "Lv[t]",
    )
    assert found.formula == "2 * L + 1"


def test_an_unbound_term_is_refused() -> None:
    with pytest.raises(RuleRefused):
        rule_cost(STEPPED, [0], LEVEL, {})


def test_a_rule_naming_its_choice_gives_the_name() -> None:
    picked = rule('5 > t ? this.pick("low") : this.pick("high")', inputs=())
    assert named_calls(picked.expression, "pick") == {'this.pick("low")': "low", 'this.pick("high")': "high"}
    assert [picked.pick("pick", {"t": level}) for level in (4, 5)] == ["low", "high"]
    with pytest.raises(RuleRefused):
        rule("t + 1", inputs=()).pick("pick", {"t": 1})


def test_exact_levels_names_the_levels_a_rule_treats_on_its_own() -> None:
    assert exact_levels(STEPPED.expression, LEVEL) == {100, 101}


def test_a_read_refuses_its_page_when_the_rule_is_missing() -> None:
    read = CostRead(ARCADE_COST, "ArcadeCost", LEVEL)
    with pytest.raises(FactMissing):
        read.cost(None, [0])
    assert read in reads()


# -- every page that prices from a rule, on each distinct rule its archive holds ----


@dataclass(frozen=True)
class CostPage:
    """A page's rows, and what in each row is its price."""

    read: CostRead
    rows: Callable[[Source], list[dict[str, Any]]]
    formula: str
    total: str | None
    #: The row's field holding its top level, or a count of levels where it has none.
    levels: str | int


#: Levels checked on a row with no top of its own, or past the gadget's To Max limit.
UNCAPPED = 100


def _levels(row: dict[str, Any], levels: str | int) -> int:
    most = row.get(levels) if isinstance(levels, str) else levels
    return UNCAPPED if most is None or int(most) > 998 else int(most)


PAGES = (
    CostPage(arcade.ARCADE_COST_READ, lambda source: [
        {"costFormula": arcade.ArcadeBonusRow.of(one, source).cost_formula, "costToMax": one.cost_to_max,
         "maxLevel": one.max_level} for one in source.repo(ArcadeShopBonusView).as_list],
             "costFormula", "costToMax", "maxLevel"),
    CostPage(dungeon_items.COST, dungeon_items._items, "costFormula", None, "maxLevel"),
    CostPage(bubba.COST, lambda source: bubba.Bubba(source, "").upgrade_rows(), "cost_formula", None, "max_level"),
    CostPage(minehead.COST, lambda source: minehead.Minehead(source, "").upgrade_rows(), "cost_formula", None,
             "cost_max"),
    CostPage(camp.MEASUREMENT_COST_READ, camp.measurement_rows, "costFormula", None, UNCAPPED),
    CostPage(sushi_station.COST, sushi_station.sushi_upgrade_rows, "costFormula", "costToMax", "maxLevel"),
    CostPage(grimoire.COST, grimoire._upgrades, "costFormula", None, "maxLevel"),
    CostPage(tesseract.COST, tesseract._upgrades, "costFormula", None, "maxLevel"),
    CostPage(orion.COST, lambda source: orion.Orion(source, "").upgrade_rows(), "cost_formula", None, UNCAPPED),
    CostPage(poppy.POND, lambda source: poppy.Poppy(source, "").upgrade_rows(), "cost_formula", None, UNCAPPED),
    CostPage(poppy.TAR_PIT, lambda source: poppy.Poppy(source, "").upgrade_rows(), "cost_formula", None, UNCAPPED),
    CostPage(royal_armory.COST, royal_armory.royal_armory_rows, "costFormula", "costToMax", "maxLevel"),
    CostPage(shop.COST, shop.spelunking_upgrade_rows, "costFormula", None, UNCAPPED),
    CostPage(minigames.COSTS["Hoops"], lambda source: minigames.Minigames(source, "").hoops_rows(), "cost_formula",
             None, UNCAPPED),
    CostPage(atom_collider.COST, atom_collider._atoms, "costFormula", None, UNCAPPED),
    CostPage(farming.MARKET_COST, lambda source: farming._payload(source, "")["markets"], "costFormula", None,
             "maxLevel"),
    CostPage(breeding_tables.COST, breeding_tables.upgrades, "dnaCostFormula", "dna", "max"),
    CostPage(sneaking.COST, lambda source: sneaking._payload(source, "")["upgrades"], "costFormula", None, UNCAPPED),
    CostPage(workshop.FOUNTAIN_COST, lambda source: [one for water in workshop.fountain_rows(source) for one in water],
             "costFormula", None, UNCAPPED),
    CostPage(workshop.COVE_COST, workshop.cove_rows, "costFormula", None, UNCAPPED),
    CostPage(windwalker.COMPASS, lambda source: windwalker._lists(source)["compass"], "costFormula", "costToMax",
             "maxLevel"),
    CostPage(minigames.COSTS["Darts"], lambda source: minigames.Minigames(source, "").darts_rows(), "cost_formula",
             None, UNCAPPED),
    CostPage(upgrade_vault.GLIMBO_COST_READ, upgrade_vault._glimbo, "cost_formula", None, UNCAPPED),
)


def _distinct_builds(name: str) -> list[str]:
    """One extracted build per distinct value of fact ``name`` in its history."""
    path = HISTORY_ROOT / f"{name}.json"
    if not path.is_file():
        return []
    seen: dict[str, str] = {}
    for one in json.loads(path.read_text(encoding="utf-8"))["builds"]:
        if one["value"] is not None and (SECTIONS_ROOT / one["label"]).is_dir():
            seen[one["value"]] = one["label"]
    return sorted(seen.values())


@pytest.mark.parametrize("page", PAGES, ids=lambda page: page.read.name)
def test_every_cost_page_prices_from_its_rule_on_every_build(page: CostPage) -> None:
    builds = _distinct_builds(page.read.fact.name)
    if not builds:
        pytest.skip(f"no extracted build holds {page.read.fact.name}")
    checked = 0
    for label in builds:
        version = Version(label)
        try:
            rows = page.rows(Source.for_version(version))
        except (FactMissing, SectionNotFound):
            # Sections extracted before the fact or section existed: the page is held on that build too.
            continue
        if not rows and version.warnings:
            # A View that read nothing recorded why, which holds the page on that build.
            continue
        checked += 1
        assert rows, label
        for row in rows:
            formula, levels = row[page.formula], _levels(row, page.levels)
            if formula is None:
                continue
            prices = [cost_formula.at(formula, level) for level in range(levels)]
            assert all(later >= earlier for earlier, later in zip(prices, prices[1:], strict=False)), (label, row)
            if page.total and row[page.total] is not None:
                # A total may be a price rounded to the unit.
                top = row[page.levels] if isinstance(page.levels, str) else levels
                summed = cost_formula.total(formula, 0, int(top))
                assert float(row[page.total]) == pytest.approx(summed, rel=1e-9, abs=1), (label, row)
    if not checked:
        pytest.skip(f"no extracted build's sections hold {page.read.fact.name}")


def test_every_declared_read_is_tested() -> None:
    tested = {page.read.name for page in PAGES}
    assert {one.name for one in reads()} <= tested
