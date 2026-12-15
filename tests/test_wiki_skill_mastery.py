"""The Rift's mastery lists as ``Module:SkillMastery/data.json`` publishes them."""

from __future__ import annotations

from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_4.rift.rift_construct_mastery_facts import (
    RiftConstructMasteryFacts,
)
from idleonwikibot.repos.world_4.rift.skill_mastery.rift_skill_mastery_facts import (
    RiftSkillMasteryFacts,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_mastery_repo import SneakingMasteryRepo
from idleonwikibot.subjects.world_4.rift.skill_mastery import skill_mastery


class _Repo:
    def __init__(self, rows: list[tuple[str, Any]]) -> None:
        self.rows = rows

    def items(self) -> list[tuple[str, Any]]:
        return self.rows


class _Source:
    """A source holding only the skill list and the three mastery repositories, as given."""

    def __init__(self, by_class: dict[type, list[tuple[str, Any]]]) -> None:
        self.by_class = by_class

    def repo(self, repo_class: type) -> _Repo:
        return _Repo(self.by_class[repo_class])


def _line(
    skill: int, word: str | None, name: str, line: int, level: int, bonus: str
) -> SimpleNamespace:
    return SimpleNamespace(
        skill=skill,
        skill_word=word,
        skill_name=name,
        line=line,
        level_required=level,
        bonus=bonus,
    )


def _page(source: Any) -> dict[str, Any]:
    return skill_mastery._payload(source, "1.22")


def test_a_skill_is_named_by_the_game_s_skill_name() -> None:
    assert skill_mastery.skill_name("RESEARCH") == "Research"


def test_lines_are_grouped_by_skill_in_grid_and_line_order() -> None:
    source = _Source(
        {
            RiftSkillMasteryFacts: [
                ("1:1", _line(1, None, "SMITHING", 1, 200, "+25% FORGE ORE CAPACITY")),
                ("0:1", _line(0, "MINING", "MINING", 1, 200, "+10% MINING EFFICIENCY")),
                ("0:0", _line(0, "MINING", "MINING", 0, 150, "+25% MINING EXP GAIN")),
            ],
            RiftConstructMasteryFacts: [
                ("1", SimpleNamespace(line=1, level_required=500, bonus="B")),
                ("0", SimpleNamespace(line=0, level_required=250, bonus="A")),
            ],
            SneakingMasteryRepo: [("1", SimpleNamespace(rank=1, bonus="Left { RIGHT"))],
        }
    )
    payload = _page(source)
    assert [s["name"] for s in payload["skills"]] == ["Mining", "Smithing"]
    assert [one["level"] for one in payload["skills"][0]["lines"]] == [150, 200]
    assert payload["skills"][1]["word"] is None
    assert [one["bonus"] for one in payload["construct"]] == ["A", "B"]
    assert payload["sneak"] == [{"rank": 1, "text": "Left { RIGHT"}]


def test_the_page_is_listed_once() -> None:
    assert data_pages.declared().count(skill_mastery.SkillMastery) == 1


def test_holds_every_skill_the_rift_draws(
    cut: Callable[..., Version],
) -> None:
    payload = _page(Source.for_version(cut()))
    names = [s["name"] for s in payload["skills"]]
    assert names[0] == "Mining"
    assert len(set(names)) == len(names)
    assert all(len(s["lines"]) == 7 for s in payload["skills"])
    smithing = next(s for s in payload["skills"] if s["name"] == "Smithing")
    # The live Smithing page said +10%; the game and The Rift's page say +25%.
    assert smithing["lines"][1] == {
        "line": 1,
        "level": 200,
        "bonus": "+25% FORGE ORE CAPACITY",
    }
    assert len(payload["construct"]) == 7
    assert [r["rank"] for r in payload["sneak"]] == list(range(1, 9))
