"""``Module:TheRift/data.json``: the Rift's challenges and bonuses.

- **Challenges** (`RiftLevelRepo`, `MonsterRepo`): each level's monster by name,
  its health and its task, to the level whose task cannot be done; the task's
  progress mark ``{`` is the game's.
- **Bonuses** (`RiftBonusDetailRepo`): each bonus, in the game's order, the level
  it opens at and the Rift screen's description of it, none for a bonus whose
  screen shows only the player's progress.
"""

from __future__ import annotations

import re
from functools import partial
from typing import Any

from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.world_4.rift.rift_bonus import RiftBonus
from idleonwikibot.repos.world_4.rift.rift_level_repo import (
    RiftBonusDetailRepo,
    RiftLevelRepo,
)
from idleonwikibot.subjects._core.shared import monster_name


def _challenges(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)

    monster = partial(monster_name, monsters)

    return [
        {"level": one.level, "monster": monster(one.monster), "health": one.health, "task": spaced(one.task)}
        for one in source.repo(RiftLevelRepo).as_list
    ]


def _bonuses(source: Source) -> list[dict[str, Any]]:
    bonuses = source.repo(RiftBonus)
    return [
        {"bonus": one.index + 1, "name": spaced(one.name), "opensAt": one.opens_at,
         "description": spaced(one.description) if one.description is not None else None}
        for row in bonuses.as_list
        if (one := bonuses.part(row, RiftBonusDetailRepo)) is not None
    ]


def task(text: str) -> str:
    """A task as the challenge list shows it: the game's sentences without the one
    reporting the player's progress (the one holding ``{``), a count of five
    digits or more grouped (200,000), in the table's name case."""
    kept = [one.strip() for one in re.split(r"\.\s+", re.sub(r"\s*@\s*", " ", text))]
    said = ". ".join(one for one in kept if one and "{" not in one)
    if said and not said.endswith((".", "!")):
        said += "."
    return shown_name(re.sub(r"\d{5,}", lambda found: f"{int(found.group()):,}", said))


class TheRift(Subject):
    """The Rift's challenges and bonuses."""

    place = Place("Rift")

    challenges = Table("challenge_rows", key="level", files={"picture_file": "{monster} Idle.gif"})
    # A bonus's link is the wiki's (a note's link=), and so is a line under its
    # description (a note's after=).
    bonuses = Table(
        "bonus_rows",
        key="name",
        files={"icon_file": "Rift Bonus {bonus}.png"},
        optional_pictures=("icon_file",),
    )

    def challenge_rows(self) -> list[dict[str, Any]]:
        return [one | {"task_text": task(one["task"])} for one in _challenges(self.source)]

    def bonus_rows(self) -> list[dict[str, Any]]:
        return [one | {"opens_at": one["opensAt"]} for one in _bonuses(self.source)]
