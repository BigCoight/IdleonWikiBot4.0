"""A boss fight as its door offers it, a world boss's spawns, and the Emperor's showdowns."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.types import Count, DisplayText, ItemId, Numeric
from idleonwikibot.models.enemies.bosses.boss_rules import BossHealth
from idleonwikibot.models.enemies.enemy_entry import EnemyCard, EnemyEntry


class BossAttack(Model):
    """One of a boss's hits by position: its damage, and the defence at which it does nothing."""

    damage: Numeric
    defence0: Numeric | None


class BossCard(Model):
    """A boss monster's card: what it gives, and its chance in the list the kill rolls."""

    chance: Numeric | None
    card: EnemyCard = Field(exclude=True)

    def derived(self) -> dict[str, object]:
        """The card's item, name, bonus's words and amount."""
        return {"item": self.card.item, "name": self.card.name, "effect": self.card.effect, "bonus": self.card.bonus}


class BossDifficulty(Model):
    """One monster a boss's door offers: its health, defence and EXP as the fight has them (the health times the
    row's where the fight multiplies it), the accuracy to hit it, its keys, its hits from its own list, its card.
    None where the fight takes no value (the Emperor's defence, EXP and keys)."""

    id: str
    health_times: Numeric | None
    keys: Numeric | None
    attacks: list[BossAttack]
    card: BossCard | None
    #: The monster's row, which holds the fight's health, defence, EXP and accuracy (`EnemyEntryRepo`).
    entry: EnemyEntry = Field(exclude=True)

    class Meta:
        hide = ("id",)
        show = ("keys",)

    def derived(self) -> dict[str, object]:
        """The fight's health, defence, accuracy and EXP, from the monster's row."""
        one = self.entry
        return {"health": one.health, "defence": one.defence, "accuracy": one.accuracy, "exp": one.exp}


class BossHit(Model):
    """How a boss whose hits are not its own list hits: ``round`` ends the round; ``minions`` are a monster's
    (its id, damage, the defence it does nothing at, the seconds between them, the share each heals); ``share``
    takes a share of the player's health, up to a cap, and heals a share."""

    kind: str
    id: str | None = None
    damage: Numeric | None = None
    defence0: Numeric | None = None
    seconds: Numeric | None = None
    heal: list[Numeric] | Numeric | None = None
    share: Numeric | None = None
    cap: Numeric | None = None

    class Meta:
        hide = ("id",)


class KeyItem(Model):
    """The key a boss's door takes."""

    item: str
    name: ItemId


class BossEntry(Model):
    """A boss fight: its boss, its map's area and world, its key, how many times a kill rolls the drop list, how it
    hits where not from its own list, and its difficulties."""

    boss: str
    area: str | None
    world: str | None
    key_item: KeyItem | None
    rolls: Count | None
    hit: BossHit | None
    difficulties: list[BossDifficulty]

    class Meta:
        show = ("key_item",)


class SpawnStep(Model):
    """The first day a world boss reaches a number of spawns."""

    spawns: Count
    days: Count


class WorldBossEntry(Model):
    """A world boss: its monster, its cap of spawns, and the day each number is reached."""

    id: str
    cap: Count
    schedule: list[SpawnStep]

    class Meta:
        hide = ("id",)


class ShowdownReward(Model):
    """A showdown's reward: the game's text and its value."""

    text: str
    value: Numeric


class ShowdownBonus(Model):
    """A reward once: its text, its curve by times awarded, and how many showdowns of a cycle award it."""

    text: DisplayText
    per_cycle: Count
    curve: CountedCurve | None = None


class Showdowns(Model):
    """The Emperor's showdowns: the health of the first and its ratio, the rewards of one cycle by position (None
    at a position none is awarded), each reward once, and the health rule."""

    base: Numeric
    ratio: Numeric
    cycle: Count
    rewards: list[ShowdownReward | None]
    bonuses: list[ShowdownBonus]
    #: The fight's health rule, which gives any showdown's health (`BossHealth.after`).
    health: BossHealth = Field(exclude=True)
