"""What gives a player each Research lens, checked against the game's own counting rules."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.evaluated import Answer
from idleonwikibot.core.wiki.lens_words import lenses_given
from idleonwikibot.core.wiki.max_levels import Counted, counted_level
from idleonwikibot.facts.world_7.research.research_lens_rules import RESEARCH_LENS_RULES
from idleonwikibot.facts.world_7.research.research_lens_sources import (
    RESEARCH_LENS_SOURCES,
)
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.research.research_lens_count import (
    LensGiver,
    LensSource,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.research.research_lens_source_repo import (
    ResearchLensSourceRepo,
)

GLASS, MONOCLE, KALEIDOSCOPE = 0, 1, 2


def _held(version: Version) -> ResearchLensSourceRepo:
    held = ResearchLensSourceRepo.load(version)
    if held.fact(RESEARCH_LENS_SOURCES) is None:
        pytest.skip("the build's facts predate research_lens_sources: run `extract --facts-only`")
    return held


def test_each_lens_total_is_its_rule_with_every_source_at_its_most(newest: Callable[[], Version]) -> None:
    held = _held(newest())
    rules = held.rules(RESEARCH_LENS_RULES)
    assert rules is not None
    lenses = {one.index: one for one in held.as_list}
    assert set(lenses) == {GLASS, MONOCLE, KALEIDOSCOPE}
    every = [one for lens in lenses.values() for one in lens.sources if one.reached]
    level = max(one.level or 0 for one in every)

    def given(lens: int) -> dict[LensGiver, float]:
        total: dict[LensGiver, float] = {}
        for one in lenses[lens].sources:
            total[one.giver] = total.get(one.giver, 0) + (one.most if one.reached else 0)
        return total

    def count(rule: str, lens: int, others: float = 0) -> float:
        # Each block answers its sources' sum on its first call, then none: the rule adds what they give.
        left = given(lens)

        def answers(giver: LensGiver) -> Answer:
            def answer(*_given: object) -> float:
                return left.pop(giver, 0)
            return answer

        def research(*asked: object) -> float:
            if asked[0] == "Grid_Bonus":
                return left.pop(LensGiver.GRID, 0)
            return others if asked[0] == "KaleidoscopeOwned" else 0

        return rules[rule].run(0, 0, bindings={
            "ResearchStuff(...)": research, "Summoning(...)": answers(LensGiver.EVENT_SHOP), "Minehead(...)": answers(LensGiver.OPPONENT),
            "Companions(...)": answers(LensGiver.COMPANION), "SushiStuff(...)": answers(LensGiver.SUSHI),
            "Lv0": [level] * 25})

    monocles, kaleidoscopes = count("OpticalMonocleOwned", MONOCLE), count("KaleidoscopeOwned", KALEIDOSCOPE)
    assert lenses[MONOCLE].total == monocles
    assert lenses[KALEIDOSCOPE].total == kaleidoscopes
    # The rule counts every lens: the glasses are what the other two leave.
    every_lens = count("MagnifiersOwned", GLASS, monocles + kaleidoscopes)
    assert lenses[GLASS].total == every_lens - monocles - kaleidoscopes


def test_a_level_source_is_a_level_a_posty_note_gives_a_lens_at(newest: Callable[[], Version]) -> None:
    held = _held(newest())
    notes = {one.research_level: str(one.description) for one in held.notes.as_list}
    levels = [one.level for lens in held.as_list for one in lens.sources if one.giver is LensGiver.LEVEL]
    assert levels
    assert all("Magnif" in notes[level] for level in levels)


def test_a_source_no_player_can_have_yet_is_named_and_adds_nothing() -> None:
    shelved = LensSource(giver=LensGiver.COMPANION, key="pet", name="Pet", each=2, times=1, reached=False)
    held = counted_level({"pet": {"name": "Pet"}, "shop": {"name": "Shop"}}, 1, {
        "pet": Counted(shelved.each, 1, reached=shelved.reached), "shop": Counted(1, 1)}, 2)
    assert (held["adds"], held["most"]) == (1, 2)
    assert held["sources"] == [{"name": "Pet", "fixed": 2, "most": 2, "reached": False},
                               {"name": "Shop", "fixed": 1, "most": 1}]


def test_every_square_giving_a_lens_says_how_many(newest: Callable[[], Version]) -> None:
    squares = [one for lens in _held(newest()).as_list for one in lens.sources if one.giver is LensGiver.GRID]
    assert squares
    assert all(one.words is not None and lenses_given(spaced(one.words)).count("{") == 1 for one in squares)


def test_a_squares_words_count_its_lenses_and_leave_out_its_other_bonus() -> None:
    assert lenses_given("Gives +| Lenses to use! Also, +{% Lens effect!") == "Gives +{ Lenses to use!"
