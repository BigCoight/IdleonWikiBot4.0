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

import functools
from typing import Any

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.misc.skill_icons import SKILL_ICONS
from idleonwikibot.repos.misc.sneaking_mastery_repo import SneakingMasteryRepo
from idleonwikibot.repos.published import published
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


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The three mastery lists."""
    grid = skills(source)
    building = construct(source)
    ranks = sneak(source)
    return {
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


class SkillMastery(Subject):
    """``Module:SkillMastery/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:SkillMastery`` draws them itself."""

    # A skill's icon is the wiki file holding the game's ClassIcons sprite for it.
    skills = Table("_skills_rows", key="name", notes=False, files={"icon": "{skill_icon}"})
    construct = Table("_construct_rows", key="level", notes=False)
    sneak = Table("_sneak_rows", key="rank", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _skills_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["skills"])

    def skill_icon(self, one: dict[str, Any]) -> str:
        """The wiki file of the skill's icon: ``ClassIcons<offset + experience type>``, the
        experience type one past the row's skill (combat is 0, Mining 1)."""
        icons = self.source.repo(published(SKILL_ICONS)).row()
        if icons is None:
            return ""
        return asset_file(f"assets/data/ClassIcons{icons.offset + int(one['skill']) + 1}.png") or ""

    def _construct_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["construct"])

    def _sneak_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["sneak"])
