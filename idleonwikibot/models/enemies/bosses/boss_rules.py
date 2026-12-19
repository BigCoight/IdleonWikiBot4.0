"""What the game's code decides about boss fights that ``BossDetails`` does not say."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class BossHealth(Model):
    """How a fight sets the boss's health.

    ``row``: the row's health. ``row_times``: the row's health times
    ``times[difficulty]``. ``showdowns``: ``base * ratio ** wins``, ``wins`` the
    save counter ``OptionsListAccount[counter]``, read through ``Thingies(thingy)``.
    """

    kind: str
    times: list[Numeric] = []
    thingy: str | None = None
    base: Numeric | None = None
    ratio: Numeric | None = None
    counter: int | None = None

    def at(self, row_health: float, difficulty: int) -> float:
        """The health at the fight, before any showdown is won."""
        if self.kind == "row_times":
            return row_health * float(self.times[difficulty])
        if self.kind == "showdowns":
            return float(self.base or 0)
        return row_health

    def after(self, wins: int) -> float:
        """The ``showdowns`` health once ``wins`` showdowns are won."""
        return float(self.base or 0) * math.pow(float(self.ratio or 1), wins)


class BossFight(Model):
    """One boss's fight: ``BossDetails[boss]`` and its scene.

    ``damage_row`` is the ``BossDetails`` entry whose lists the scene's attacks
    index; a scene may load another boss's. ``difficulties`` is how many the
    door offers.
    """

    boss: int
    map: int | None
    health: BossHealth
    damage_row: int
    difficulties: int

    class Meta:
        hide = ("damage_row",)

    @staticmethod
    def boss_of(fight: BossFight) -> int:
        """``fight``'s boss index: the order the fights' entries stand in ``BossDetails``."""
        return fight.boss


class EmperorHit(Model):
    """A hit that takes ``PlayerHPmax / max_hp_divisor``, at most ``cap``, and
    heals the boss ``heal`` of its health."""

    max_hp_divisor: Numeric
    cap: Numeric
    #: One share, or one per difficulty (1.26 on).
    heal: list[Numeric] | Numeric


class MinionHeal(Model):
    """A ``monster`` alive ``delay`` milliseconds on ``map`` heals boss ``boss``
    ``percent[difficulty]`` per cent of its health."""

    monster: str
    map: int
    boss: int
    delay: Numeric
    percent: list[Numeric]


class MeritGate(Model):
    """Merit ``Tasks[2][world][index]``: the chance is ``level / per`` beaten by
    a random number plus ``offset``."""

    world: int
    index: int
    per: Numeric
    offset: Numeric = 0

    def reachable(self, max_level: int) -> bool:
        """Whether the merit's highest level can beat ``offset``."""
        return max_level / float(self.per) > float(self.offset)

    class Meta:
        hide = ("index",)


class CounterLimit(Model):
    """Only while save counter ``OptionsListAccount[counter]`` is below ``limit``."""

    counter: int
    limit: Numeric


class KillSplice(Model):
    """An item a kill handler adds to the drops, once per kill."""

    item: str
    quantity: Numeric
    merit: MeritGate | None = None
    below: CounterLimit | None = None


class BossKill(Model):
    """One kill handler: ``MonsterDrops[monsters[difficulty]]`` rolled ``rolls``
    times, then ``splices`` added."""

    monsters: list[str]
    rolls: int
    splices: list[KillSplice]


class WorldBossSpawn(Model):
    """``min(cap, floor((OptionsListAccount[counter] - offset) ** power))`` spawns."""

    monster: str
    counter: int
    offset: Numeric
    power: Numeric
    cap: int

    def spawns(self, days: int) -> int:
        """How many spawn after ``days`` on the counter."""
        over = days - float(self.offset)
        if over <= 0:
            return 0
        return min(self.cap, int(math.floor(over ** float(self.power))))

    def first_day(self, spawns: int) -> int:
        """The least counter value at which ``spawns`` spawn."""
        days = int(math.ceil(float(self.offset) + spawns ** (1 / float(self.power))))
        while self.spawns(days - 1) >= spawns:
            days -= 1
        while self.spawns(days) < spawns:
            days += 1
        return days


class BossRules(Model):
    """The rules ``facts.enemies.bosses.boss_rules`` reads."""

    fights: list[BossFight]
    emperor_hit: EmperorHit
    minion_heal: MinionHeal
    round_ends_on_map: int
    kills: list[BossKill]
    spawns: list[WorldBossSpawn]

    def fight(self, boss: int) -> BossFight | None:
        """Boss ``boss``'s fight."""
        return next((one for one in self.fights if one.boss == boss), None)

    def kill(self, monster: str) -> tuple[BossKill, int] | None:
        """The kill handler that rolls ``monster``, and the difficulty it rolls it at."""
        for one in self.kills:
            if monster in one.monsters:
                return one, one.monsters.index(monster)
        return None
