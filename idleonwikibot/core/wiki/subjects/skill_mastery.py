"""``Module:SkillMastery/data.json``: the Rift's three mastery lists.

- **Skill Mastery**: seven lines per skill, each granted at a total level of
  that skill across the account (`RiftSkillMasteryFacts`).
- **Construct Mastery**: seven lines granted at a total of construction building
  levels (`RiftConstructMasteryFacts`).
- **Sneak Mastery**: one line per rank of the Ninja Castle's mastery difficulty
  (`SneakingMasteryRepo`).

Every line is the game's own text, capitals and marks included. How it is
cased and split into columns is the module's business (``Module:SkillMastery``).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.sneaking_mastery_repo import SneakingMasteryRepo
from idleonwikibot.repos.world4.rift_construct_mastery_facts import (
    RiftConstructMasteryFacts,
)
from idleonwikibot.repos.world4.rift_skill_mastery_facts import RiftSkillMasteryFacts

#: The name of the one skill the Rift's word list holds only padding for. The
#: Rift's screen draws its lines from a list of its own
#: (``18==this._GenINFO[92]``), and every one of them names Spelunking.
UNWORDED = "Spelunking"


def skill_name(word: str | None) -> str:
    """The skill as a page names it: the game's word in title case.

    The module matches a page's ``skill=`` against this, ignoring case.
    """
    return word.title() if word else UNWORDED


def skills(source: Source) -> list[dict[str, Any]]:
    """Every skill on the Rift's grid, in grid order, with its seven lines."""
    by_skill: dict[int, dict[str, Any]] = {}
    for _key, line in source.repo(RiftSkillMasteryFacts).items():
        word = str(line.skill_word) if line.skill_word else None
        skill = by_skill.setdefault(
            int(line.skill),
            {"skill": int(line.skill), "name": skill_name(word), "word": word, "lines": []},
        )
        skill["lines"].append(
            {"line": int(line.line), "level": int(line.level_required), "bonus": str(line.bonus)}
        )
    for skill in by_skill.values():
        skill["lines"].sort(key=lambda one: one["line"])
    return [by_skill[at] for at in sorted(by_skill)]


def construct(source: Source) -> list[dict[str, Any]]:
    """Construct Mastery's lines, in the order the Rift lists them."""
    return [
        {"line": int(one.line), "level": int(one.level_required), "bonus": str(one.bonus)}
        for _key, one in sorted(
            source.repo(RiftConstructMasteryFacts).items(), key=lambda item: item[1].line
        )
    ]


def sneak(source: Source) -> list[dict[str, Any]]:
    """Sneak Mastery's lines by rank, every line the game's list holds."""
    return [
        {"rank": int(one.rank), "text": str(one.bonus)}
        for _key, one in sorted(
            source.repo(SneakingMasteryRepo).items(), key=lambda item: item[1].rank
        )
    ]


def skill_mastery_data(source: Source, version: str) -> DataPage:
    """The three mastery lists."""
    grid = skills(source)
    building = construct(source)
    ranks = sneak(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "skills": len(grid),
            "constructLines": len(building),
            "sneakRanks": len(ranks),
        },
        "skills": grid,
        "construct": building,
        "sneak": ranks,
    }
    return DataPage(
        title="Module:SkillMastery/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="SkillMastery-data.json",
    )
