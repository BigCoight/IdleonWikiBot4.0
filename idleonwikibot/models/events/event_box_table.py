"""An event box's loot table: its leaves folded into what a reader is told."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.events.event_box_outcome import SpawnedStat


class BoxAmount(Model):
    """How many are given: one number, or a range drawn whole."""

    quantity: Numeric | None = None
    low: Numeric | None = None
    high: Numeric | None = None


class BoxCounts(Model):
    """A band of boxes opened: ``start`` to ``to``, or after ``after`` (the
    milestone box past a skip) to ``to``; ``to`` None for no end."""

    start: Count | None = None
    after: Count | None = None
    to: Count | None = None


class BoxCountBand(Model):
    """What a row gives in some bands of boxes opened."""

    counts: list[BoxCounts]
    amount: BoxAmount


class BoxRow(Model):
    """One draw range: the item, or every member of the family it picks one of."""

    items: list[str]
    chance: Numeric | None = None
    amount: BoxAmount
    #: The amount by count, where it differs or the row holds at some counts only.
    by_count: list[BoxCountBand] = []


class BoxMilestone(Model):
    """An outcome given in place of the roll at a count of boxes opened."""

    items: list[str]
    amount: BoxAmount
    start: Count
    to: Count | None = None
    #: Whether it can happen once: it moves the counter past its own band.
    once: bool = False


class BoxOpening(Model):
    """Where the box cannot be opened: a scene, or a map by its number."""

    scene: str | None = None
    map: Count | None = None


class BoxChanceAt(Model):
    """A replacing prize's chance on the box opened at ``count``."""

    count: Count
    chance: Numeric


class BoxRareRule(Model):
    """A prize that replaces the roll by a chance moving with the count
    (`BoxRarePrize`), with its chance at real counts."""

    item: str
    every: Count
    below: Count
    one_in: Count
    hits: Count
    base: Numeric
    step: Numeric
    floor: Numeric
    adds: Count
    #: The first count it is certain on, where it becomes certain.
    certain_from: Count | None = None
    at: list[BoxChanceAt] = []
    #: Its chance per box once won, the count then being past ``below``.
    after_won: Numeric


class BoxOnce(Model):
    """A bonus given once per account in place of the roll."""

    items: list[str]
    amount: BoxAmount


class BoxOverride(Model):
    """A roll after the main one: 1 in ``one_in`` boxes become ``item``."""

    item: str
    one_in: Count


class BoxSpawn(Model):
    """A monster the box spawns, and its chance."""

    monster: str
    chance: Numeric


class BoxSpawnCount(Model):
    """How many monsters spawn, and its chance; each is rolled afresh."""

    count: Count
    chance: Numeric


class EventBoxTable(Model):
    """One box's loot as one build's code opens it.

    ``refused`` says why the leaves cannot be folded without guessing; a
    refused box holds nothing else.
    """

    box: str
    refused: str | None = None
    milestones: list[BoxMilestone] = []
    rows: list[BoxRow] = []
    opening: list[BoxOpening] = []
    rare: BoxRareRule | None = None
    once: list[BoxOnce] = []
    #: Whether the once-per-account bonus is given only while the event runs.
    once_while_event: bool = False
    override: BoxOverride | None = None
    spawns: list[BoxSpawn] = []
    #: The spawned monster's HP and EXP, by ``hp`` and ``exp``.
    spawned: dict[str, SpawnedStat] = {}
    spawn_counts: list[BoxSpawnCount] = []

    class Meta:
        match_on = "box"

    def render(self) -> str:
        if self.refused is not None:
            return f"{self.box}: refused ({self.refused})"
        return f"{self.box}: {len(self.rows)} rows"
