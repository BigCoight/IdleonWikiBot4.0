"""``Module:TheRift/data.json``: the Rift's challenges and bonuses.

- **Challenges** (`RiftLevelRepo`, `MonsterRepo`): each level's monster by name,
  its health and its task, to the level whose task cannot be done; the task's
  progress mark ``{`` is the game's.
- **Bonuses** (`RiftBonusDetailRepo`): each bonus, in the game's order, the level
  it opens at and the Rift screen's description of it, none for a bonus whose
  screen shows only the player's progress.

The keys the unconverted ``Module:TheRift`` reads (challenges, bonuses) are
published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world4.rift_level_repo import RiftBonusDetailRepo, RiftLevelRepo


def _said(text: object) -> str:
    return str(text).replace("_", " ")


def _challenges(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)

    def monster(key: str) -> str:
        one = monsters.get(key)
        return _said(one.name) if one is not None else key

    return [
        {"level": one.level, "monster": monster(one.monster), "health": one.health, "task": _said(one.task)}
        for one in source.repo(RiftLevelRepo).as_list
    ]


def _bonuses(source: Source) -> list[dict[str, Any]]:
    return [
        {"bonus": one.index + 1, "name": _said(one.name), "opensAt": one.opens_at,
         "description": _said(one.description) if one.description is not None else None}
        for one in source.repo(RiftBonusDetailRepo).as_list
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

    challenges = Table(
        "challenge_rows", key="level", caption="Rift Challenges", class_name="mw-collapsible wikitable mw-collapsed",
        columns=[
            col.number("Level", "level", format="%d"),
            col.picture("colspan=2 | Enemy", file="{monster} Idle.gif", id="picture", size=40, link=False),
            col.link(None, "monster", id="name"),
            col.amount("Base HP", "health"),
            col.plain("Task", "task_text", id="task"),
        ],
    )
    # A bonus's link is the wiki's (a note's link=), and so is a line under its
    # description (a note's after=).
    bonuses = Table(
        "bonus_rows", key="name", caption="List of Bonuses", class_name="mw-collapsible wikitable",
        columns=[
            col.number("Unlock Level", "opens_at", id="level", format="%d"),
            # The wiki's icons are its own crops, one of them not drawn yet.
            col.picture("Icon", file="Rift Bonus {bonus}.png", id="icon", link=False, if_exists=True),
            col.link("Bonus", "name", id="bonus", to=Noted("link")),
            col.text("Description", "description", empty="", under=[col.plain(noted=Noted("after"))]),
        ],
    )

    def challenge_rows(self) -> list[dict[str, Any]]:
        return [one | {"task_text": task(one["task"])} for one in _challenges(self.source)]

    def bonus_rows(self) -> list[dict[str, Any]]:
        return [one | {"opens_at": one["opensAt"]} for one in _bonuses(self.source)]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:TheRift`` reads until its tables are drawn from ``_tables``."""
        return {"challenges": _challenges(self.source), "bonuses": _bonuses(self.source)}
