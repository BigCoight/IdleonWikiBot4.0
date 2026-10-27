"""A refused read is never published as a removal: the send flags it, the checklist lists it, the changelog holds it."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.logic.new_account import filled_problem
from idleonwikibot.core.logic.run_rule import (
    PlayerState,
    ReadsSave,
    player_state,
    refused_problem,
    run_rule,
)
from idleonwikibot.core.wiki import update_checks, update_day
from idleonwikibot.core.wiki.changelog_page.held import held as changelog_page_held
from idleonwikibot.core.wiki.changelog_page.marking import gameplay
from idleonwikibot.core.wiki.effect_notes import fill_note
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.jelly_operation.jelly_upgrade_fill_repo import (
    JellyUpgradeFillRepo,
)
from idleonwikibot.repos.world_7.minehead.minehead_upgrade_fill_repo import (
    MineheadUpgradeFillRepo,
)
from idleonwikibot.repos.world_7.sushi_station.sushi_upgrade_fills_repo import (
    SushiUpgradeFillsRepo,
)

PLANTED = refused_problem("SushiUpgradeFillsRepo", "row 36", ValueError("`Spelunk[60]` is not bound"))


def _page(rows: list[dict[str, object]]) -> str:
    return json.dumps({"_tables": {"upgrades": {"rows": rows}}})


class TestTheSendFlagsLostData:
    def test_a_field_that_goes_from_a_value_to_none_is_flagged(self) -> None:
        live = _page([{"name": "Wholesale Pricing", "dollarCurve": {"kind": "cheaper", "per": 1}}])
        sent = _page([{"name": "Wholesale Pricing", "dollarCurve": None}])
        flags = update_checks.flags(update_checks.table_changes(live, sent), expected=True)
        assert flags == ["table:upgrades: Wholesale Pricing: dollarCurve goes from a value to none"]

    def test_a_field_dropped_is_flagged_and_a_field_gained_is_not(self) -> None:
        live = _page([{"name": "A", "dollarCurve": {"per": 1}}, {"name": "B", "x": 1}])
        sent = _page([{"name": "A", "dollarReadsSave": True}, {"name": "B", "x": 1, "dollarNote": "n"}])
        flags = update_checks.flags(update_checks.table_changes(live, sent), expected=True)
        assert flags == ["table:upgrades: A: dollarCurve goes from a value to none"]


class TestTheChecklistAndTheChangelog:
    def test_the_checklist_lists_refusals_and_new_account_reads_apart(self) -> None:
        filled = filled_problem("SushiUpgradeFillsRepo", "Spelunk[52]")
        refused, reads = update_day.refused_reads({"SushiUpgradeFillsRepo": [PLANTED, filled, "other"]})
        assert refused == [PLANTED]
        assert reads == [filled]

    def test_a_planted_refusal_holds_the_repository(self) -> None:
        name = sorted(gameplay())[0]
        planted = refused_problem(name, "row 36", ValueError("`Spelunk[60]` is not bound"))
        held = changelog_page_held([name], {}, {name: [planted]}, {name: 22}, {name: 22}, "old", "new")
        assert name in held

    def test_a_new_account_read_does_not_hold_it(self) -> None:
        name = sorted(gameplay())[0]
        filled = filled_problem(name, "Spelunk[52]")
        assert changelog_page_held([name], {}, {name: [filled]}, {name: 22}, {name: 22}, "old", "new") == {}


class TestPlayerState:
    def test_a_declared_state_term_is_the_rows_own_answer(self) -> None:
        bindings = player_state("the station's own count", "Sushi[4]")
        with pytest.raises(ReadsSave) as raised:
            run_rule('a.engine.getGameAttribute("Sushi")[4][2]', bindings={"Sushi": [[0]] * 5, **bindings})
        assert raised.value.shows == "the station's own count"

    def test_a_declared_block_is_refused_when_called(self) -> None:
        with pytest.raises(ReadsSave):
            run_rule('m._customBlock_SushiStuff("FuelCap",0,0)', bindings={"SushiStuff(...)": PlayerState("fuel")})

    def test_the_note_names_the_doubler_before_the_readout(self) -> None:
        assert fill_note("the fuel", "Sushi Station Upgrade Doublers") == (
            "The game doubles this upgrade's bonus while one of the Menagerie's "
            "Sushi Station Upgrade Doublers is on it."
        )
        assert fill_note("the station's fuel cap") == "The game shows the station's fuel cap here."
        assert fill_note(None) is None


@pytest.mark.parametrize("repo", [SushiUpgradeFillsRepo, JellyUpgradeFillRepo, MineheadUpgradeFillRepo])
@pytest.mark.parametrize("nth", [0, -1])
def test_a_doubled_upgrade_has_a_curve_and_a_doubler_the_game_names(
    cut: Callable[..., Version], repo: type[Repository[Any]], nth: int
) -> None:
    version = cut(nth)
    rows: list[Any] = repo.load(version).as_list
    doubled = [one for one in rows if one.doubled_by]
    assert all(one.curve is not None for one in doubled)
    assert all(one.doubled_by.endswith("Doublers") for one in doubled)
    assert not [one for one in version.warnings if "refused a read" in one and repo.__name__ in one]
