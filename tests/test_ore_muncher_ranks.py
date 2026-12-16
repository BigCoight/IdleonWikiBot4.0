"""The Ore Munchers' names and the EXP each rank takes, on their cut."""

from __future__ import annotations

from idleonwikibot.core.wiki.rule_pricing import written_formula
from idleonwikibot.core.wiki.sampled import Sampled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherExpCalculatorRepo,
    OreMuncherExpRepo,
    OreMuncherRepo,
)


def test_each_muncher_is_named_as_its_picture_and_its_ore_rock_spell_it(cut_build: Version) -> None:
    names = [one.name for one in Loader.for_version(cut_build).get(OreMuncherRepo).as_list]
    assert names[:3] == ["Sparkie", "Lunarite", "Vampirium"]
    assert None not in names


def test_each_rank_takes_the_rules_exp(cut_build: Version) -> None:
    source = Source.for_version(cut_build)
    (series,) = Sampled((OreMuncherExpRepo,), range(0, 11)).series(source)
    exp = {step.at: step.values[0] for step in series.steps}
    # ExpReq: rank^2 + 5 * 1.12^rank + 3 * rank.
    assert (exp[0], round(exp[1], 6), round(exp[10], 6)) == (5, 9.6, round(100 + 5 * 1.12**10 + 30, 6))


def test_the_calculator_writes_the_rule_in_the_rank(cut_build: Version) -> None:
    (one,) = Loader.for_version(cut_build).get(OreMuncherExpCalculatorRepo).as_list
    assert written_formula(one.exp, Source.for_version(cut_build)) == "pow(rank, 2) + (5 * pow(1.12, rank) + 3 * rank)"


def test_a_term_declared_over_the_inputs_is_that_term_at_every_input() -> None:
    code = "save.Research[19][Math.round(2*t)] + save.Research[19][Math.round(2*t)]"
    terms = {"save.Research[19][Math.round(2*t)]": "rank"}
    assert level_formula(code, terms, ("t",), (0,)) == level_formula(code, terms, ("t",), (3,)) == "rank + rank"
