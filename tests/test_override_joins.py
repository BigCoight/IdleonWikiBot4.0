"""Declared rows keyed by a pattern, grouped by a field, and joined to an override table with its claim."""

from __future__ import annotations

from typing import Protocol

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count
from idleonwikibot.models.overrides.names.arcade_buckets import ArcadeBucketsFile
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.grouped import Grouped, GroupedRepo
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.override_joins import JoinOverride
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.repository_rows import row_key
from idleonwikibot.repos._core.version import Version


class MakesBuild(Protocol):
    """``tmp_build``: a throwaway build of the sections named."""

    def __call__(self, **sections: Json) -> Version: ...


class Prize(Model):
    tier: Count
    id: str = column(0)

    class Meta:
        width = 1


class NamedBucket(Model):
    tier: Count
    prizes: list[Prize]
    name: str | None = None


class PrizeRepo(Repository[Prize]):
    tiers = GroupedSection(Prize, "ArcadeRewardPossibilities", group="tier")
    place = Place("Arcade")
    row_key = "{tier}:{id}"


class Buckets(GroupedRepo[NamedBucket]):
    place = Place("Arcade")
    grouped = Grouped(PrizeRepo, by="tier", into="prizes")
    overrides = (JoinOverride(ArcadeBucketsFile, "bucket", by="tier", fields=("name",)),)


def test_a_row_key_pattern_reads_the_rows_fields_and_its_position() -> None:
    prize = Prize(tier=3, id="a19")
    assert (row_key("{tier}:{id}", 0, prize), row_key("Prize {position}", 7, prize), row_key("id", 0, prize)) == (
        "3:a19", "Prize 7", "a19")


def test_grouped_rows_hold_their_field_and_the_override_names_each_group(tmp_build: MakesBuild) -> None:
    version = tmp_build(ArcadeRewardPossibilities=[[["a0"], ["a7"]], [["a1"]]])
    loader = Loader(version)
    assert [key for key, _ in loader.get(PrizeRepo).items()] == ["0:a0", "0:a7", "1:a1"]
    buckets = loader.get(Buckets).as_list
    assert [(one.tier, [prize.id for prize in one.prizes]) for one in buckets] == [(0, ["a0", "a7"]), (1, ["a1"])]
    assert all(one.name for one in buckets)
    # The names file names seven buckets; this build holds two: the claim reports each it lacks.
    problems = [one for held in version.problems_by_repository().values() for one in held]
    assert any("names no row of this build" in one for one in problems), problems


def test_a_percent_becomes_a_fraction_only_through_its_conversion() -> None:
    from idleonwikibot.models._core.units import Percent

    assert (Percent.to_fraction(25), Percent.of_fraction(0.25)) == (0.25, 25)
    assert Percent(25).fraction == 0.25


def test_a_percent_field_reads_the_games_text_and_publishes_the_number() -> None:
    from idleonwikibot.models._core.units import Percent, PercentFigure

    class Panel(Model):
        chance: PercentFigure

    given: dict[str, str] = {"chance": "25"}
    panel = Panel.model_validate(given)
    assert isinstance(panel.chance, Percent) and panel.chance.fraction == 0.25
    assert panel.model_dump_json() == '{"chance":25.0}'


def test_a_field_held_for_derived_values_is_not_published() -> None:
    from pydantic import Field

    from idleonwikibot.core.wiki.row import published_model

    class Total(Model):
        reward: str
        parts: list[float] = Field(exclude=True)

        def derived(self) -> dict[str, object]:
            return {"total": sum(self.parts)}

    assert published_model(Total(reward="a1", parts=[1.0, 2.0]), str) == {"reward": "a1", "total": 3.0}


def test_the_guards_count_a_unit_scaled_a_row_copied_and_a_fact_picked_apart() -> None:
    from idleonwikibot.core.tools.checks.shortcuts import hand_rebuilds

    source = (
        "class R:\n"
        "    def build(self):\n"
        "        fact = self.fact(F)\n"
        "        draws = fact.buckets\n"
        "        one = draws.get('0')\n"
        "        made = Row(tier=one.tier, reward=one.reward, amount=one.amount, chance=one.chance / 100)\n"
    )
    assert hand_rebuilds(source) == {"unit scaling": 1, "copied fields": 1, "fact lookup": 1}
