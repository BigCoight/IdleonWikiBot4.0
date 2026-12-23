"""``Module:TheRift/data.json``: the Rift's challenges and bonuses.

- **Challenges** (`RiftLevelRepo`, `MonsterRepo`): each level's monster by name,
  its health and its task, to the level whose task cannot be done; the task's
  progress mark ``{`` is the game's.
- **Bonuses** (`RiftBonusDetailRepo`): each bonus, in the game's order, the level
  it opens at and the Rift screen's description of it, none for a bonus whose
  screen shows only the player's progress.
- **Celestial Skulls** (`CelestialSkullTaskRepo`): each skull's monster, the Deathnote kills and
  Crystal Skulls its tasks ask, and one in how many a Crystal Skull drops before Drop Rarity.
- **Skull bonuses** (`CelestialSkullBonusRepo`): what the skulls give, the skull each bonus starts at and
  what each skull from there on adds.
- **Skull calculator** (`CelestialSkullCalculatorRepo`): what the next skull's tasks ask and what the skulls
  claimed give, each the game's rule written in the skulls claimed so far.
"""

from __future__ import annotations

import re
from typing import Any, Self

from idleonwikibot.core.wiki.calculator import (
    CalculatorInput,
    CalculatorOutput,
    RuleOutput,
    one_in_at,
)
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.skull_words import (
    each_skull_adds,
    named_apart,
    skull_bonus_name,
    skull_bonus_outputs,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.facts.world_4.rift.celestial_skull_rules import CLAIMED
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_4.rift.celestial_skull import (
    CelestialSkullBonus,
    CelestialSkullFormulas,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.world_4.rift.celestial_skull_bonus_repo import (
    CelestialSkullBonusRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_repos import (
    CelestialSkullCalculatorRepo,
    CelestialSkullTaskRepo,
    CelestialSkullTaskRepoRow,
)
from idleonwikibot.repos.world_4.rift.rift_bonus import RiftBonus
from idleonwikibot.repos.world_4.rift.rift_level_repo import (
    RiftBonusDetailRepo,
    RiftLevelRepo,
)


def _challenges(source: Source) -> list[dict[str, Any]]:
    monsters = source.repo(MonsterRepo)

    monster = monsters.name_of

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


class SkullRow(Shown[CelestialSkullTaskRepoRow]):
    """A skull with its Crystal Skull's drop chance: the game draws it as one in ``drop_odds``."""

    drop_chance: float | None = None

    @classmethod
    def of(cls, one: CelestialSkullTaskRepoRow, source: Source, **given: object) -> Self:
        return super().of(one, source, drop_chance=one.drop_chance, **given)


class SkullBonusRow(Shown[CelestialSkullBonus]):
    """A skull bonus by its name, and what each skull from its first on adds."""

    name: str
    adds: str
    #: Said of the bonus the game names apart from the multipliers it lists as the skulls' bonuses.
    apart: str | None = None

    @classmethod
    def of(cls, one: CelestialSkullBonus, source: Source, **given: object) -> Self:
        return super().of(one, source, name=skull_bonus_name(one), adds=each_skull_adds(one), apart=named_apart(one),
                          **given)


class SkullCalculator(Shown[CelestialSkullFormulas]):
    """The skull calculator as ``T.calculator`` draws it: a box for the skulls claimed, and what the
    next skull's tasks ask and the claimed ones give, each the bot's formula of the game's rule."""

    inputs: list[CalculatorInput]
    outputs: list[RuleOutput | CalculatorOutput]

    @classmethod
    def of(cls, one: CelestialSkullFormulas, source: Source, **given: object) -> Self:
        outputs: list[RuleOutput | CalculatorOutput] = [
            RuleOutput(id=name, label=label, formula=price)
            for name, label, price in (
                ("skullKills", "Deathnote kills", one.kills),
                ("skullFinds", "Crystal Skulls to find", one.crystal_skulls),
                ("skullOdds", "Crystal Skull drop, 1 in (before Drop Rarity)", one.drop_odds),
            )
        ]
        inputs = [CalculatorInput(name=CLAIMED, label="Celestial Skulls claimed")]
        # The kill's roll multiplies the chance by the stat the fact names: a box for it, from 1.
        if one.rolled_by is not None:
            inputs.append(CalculatorInput(name="dropRarity", label="Drop Rarity", least=1))
            outputs.append(CalculatorOutput(id="skullOddsAt", label="Crystal Skull drop, 1 in (at that Drop Rarity)",
                                            formula=one_in_at("skullOdds", "dropRarity"), words=""))
        outputs += skull_bonus_outputs(one.bonuses)
        return super().of(one, source, inputs=inputs, outputs=outputs, **given)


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

    skulls = Table(
        CelestialSkullTaskRepo, key="number", row=SkullRow, order="number",
        files={"picture_file": "{name} Idle.gif"}, optional_pictures=("picture_file",),
    )
    skull_bonuses = Table(CelestialSkullBonusRepo, key="name", row=SkullBonusRow,
                          hidden=("bonus", "per_skull", "percent", "formula"))
    skull_calculator = Values(CelestialSkullCalculatorRepo, row=SkullCalculator)

    def challenge_rows(self) -> list[dict[str, Any]]:
        return [one | {"task_text": task(one["task"])} for one in _challenges(self.source)]

    def bonus_rows(self) -> list[dict[str, Any]]:
        return [one | {"opens_at": one["opensAt"]} for one in _bonuses(self.source)]
