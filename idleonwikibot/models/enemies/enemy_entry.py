"""One fighting monster as the game fights it: its numbers, card, drops and class drops, and where the game puts it."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models._core.types import Count, ItemId, Numeric
from idleonwikibot.models.enemies.class_drop import ClassDrop


class DropEntry(Model):
    """One drop a kill rolls, with a chance above nothing: a shared table's reference (``table``, ``rolls``), coins
    (``quantity``), a card or an item (``item``, an item's ``quantity``), a talent book (its talent's name) or a
    recipe (its anvil ``tab`` and the recipe's item's name), both under ``named``. ``quest_link`` is the quest
    (or the game's condition) it waits on; ``condition`` a code-held drop's own condition, or ``per_kill`` for an
    item a boss's kill adds once. A shared drop table's drop names its table (``of_table``)."""

    kind: DropKind
    chance: Numeric
    table: str | None = None
    rolls: Numeric | None = None
    tab: Count | None = None
    item: str | None = None
    quantity: Numeric | None = None
    of_table: str | None = None
    named: str | None = Field(default=None, exclude=True)
    quest_link: str | None = Field(default=None, exclude=True)
    condition: str | None = Field(default=None, exclude=True)

    class Meta:
        match_on = "item"


class EnemyCard(Model):
    """A monster's card: its item, its name as the page writes it (`ItemId`), its effect and bonus."""

    item: str
    name: ItemId
    effect: str
    bonus: Numeric


class FightStats(Model):
    """A monster's fighting numbers: the accuracy it takes to hit it 5% and 100% of the time (`TempestDropsFacts`)
    and the defence at which its hit does nothing (`EnemyRulesFacts`); a boss's hits are not one attack, so it has
    none."""

    attack: Numeric | None
    health: Numeric
    defence: Numeric | None
    exp: Numeric | None
    accuracy: list[Numeric] | None
    defence0: Numeric | None


class CrystalStats(FightStats):
    """The crystal a monster can spawn: its id, its stats the monster's times the game's multipliers, the EXP bonus
    and its coins."""

    id: str
    exp_bonus: str
    coins: Numeric | None

    class Meta:
        show = ("id",)


class EnemyEntry(Model):
    """A monster the player fights, or another that drops anything (a skill node, a colosseum chest), as the game
    has it.

    Its stats are a boss's fight's where it is one (`BossRulesFacts`), ``scaled`` ``crystal``, ``player`` or
    ``showdowns`` where the game rewrites them when it spawns the monster. ``game_world`` and ``areas`` are where the
    game places it: its maps (``MapAFKtarget``), else its crystal's world; ``spawned_areas`` the maps whose scene
    spawns it. ``carded`` says it is in the card order, ``prev_monster`` and ``next_monster`` its neighbours there.
    """

    id: str
    skill: str
    category: str | None
    speed: Numeric
    respawn: Numeric
    attack: Numeric | None
    health: Numeric
    defence: Numeric | None
    exp: Numeric | None
    accuracy: list[Numeric] | None
    defence0: Numeric | None
    scaled: str | None
    coins: Numeric | None
    weakness: str | None
    card: EnemyCard | None
    drops: list[DropEntry]
    class_drops: list[ClassDrop]
    game_world: str | None = Field(exclude=True)
    areas: list[str] = Field(exclude=True)
    spawned_areas: list[str] = Field(exclude=True)
    spawned_world: str | None = Field(exclude=True)
    prev_monster: str | None = Field(exclude=True)
    next_monster: str | None = Field(exclude=True)
    carded: bool = Field(exclude=True)
    crystal_stats: CrystalStats | None = Field(exclude=True)

    class Meta:
        match_on = "id"
        show = ("id",)
