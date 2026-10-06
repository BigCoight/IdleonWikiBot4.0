"""The Rift's mastery lists as ``Module:SkillMastery/data.json`` publishes them."""

from __future__ import annotations

import json
from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import skill_mastery
from idleonwikibot.repos.misc.sneaking_mastery_repo import SneakingMasteryRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world4.rift_construct_mastery_facts import (
    RiftConstructMasteryFacts,
)
from idleonwikibot.repos.world4.rift_skill_mastery_facts import RiftSkillMasteryFacts


class _Repo:
    def __init__(self, rows: list[tuple[str, Any]]) -> None:
        self.rows = rows

    def items(self) -> list[tuple[str, Any]]:
        return self.rows


class _Source:
    """A source holding only the three mastery repositories, as given."""

    def __init__(self, by_class: dict[type, list[tuple[str, Any]]]) -> None:
        self.by_class = by_class

    def repo(self, repo_class: type) -> _Repo:
        return _Repo(self.by_class[repo_class])


def _line(skill: int, word: str | None, line: int, level: int, bonus: str) -> SimpleNamespace:
    return SimpleNamespace(
        skill=skill, skill_word=word, line=line, level_required=level, bonus=bonus
    )


def _page(source: Any) -> dict[str, Any]:
    page = skill_mastery.skill_mastery_data(source, "1.22")
    payload: dict[str, Any] = json.loads(page.text)
    return payload


def test_a_skill_is_named_by_its_word_and_the_unworded_one_is_spelunking() -> None:
    assert skill_mastery.skill_name("CHOPPING") == "Chopping"
    assert skill_mastery.skill_name(None) == "Spelunking"


def test_lines_are_grouped_by_skill_in_grid_and_line_order() -> None:
    source = _Source({
        RiftSkillMasteryFacts: [
            ("18:1", _line(18, None, 1, 200, "+30% SPELUNKING EFFICIENCY")),
            ("0:1", _line(0, "MINING", 1, 200, "+10% MINING EFFICIENCY")),
            ("0:0", _line(0, "MINING", 0, 150, "+25% MINING EXP GAIN")),
        ],
        RiftConstructMasteryFacts: [
            ("1", SimpleNamespace(line=1, level_required=500, bonus="B")),
            ("0", SimpleNamespace(line=0, level_required=250, bonus="A")),
        ],
        SneakingMasteryRepo: [("1", SimpleNamespace(rank=1, bonus="Left { RIGHT"))],
    })
    payload = _page(source)
    assert [s["name"] for s in payload["skills"]] == ["Mining", "Spelunking"]
    assert [one["level"] for one in payload["skills"][0]["lines"]] == [150, 200]
    assert payload["skills"][1]["word"] is None
    assert [one["bonus"] for one in payload["construct"]] == ["A", "B"]
    assert payload["sneak"] == [{"rank": 1, "text": "Left { RIGHT"}]


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(skill_mastery.skill_mastery_data) == 1


def test_build_122_holds_every_skill_the_rift_draws(
    extracted: Callable[[str], Version],
) -> None:
    payload = _page(Source.for_version(extracted("1.22")))
    names = [s["name"] for s in payload["skills"]]
    assert len(names) == 19
    assert names[0] == "Mining"
    assert names[-1] == "Spelunking"
    assert all(len(s["lines"]) == 7 for s in payload["skills"])
    smithing = next(s for s in payload["skills"] if s["name"] == "Smithing")
    # The live Smithing page said +10%; the game and The Rift's page say +25%.
    assert smithing["lines"][1] == {"line": 1, "level": 200, "bonus": "+25% FORGE ORE CAPACITY"}
    assert len(payload["construct"]) == 7
    assert [r["rank"] for r in payload["sneak"]] == list(range(1, 9))
