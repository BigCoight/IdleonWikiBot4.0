"""The passive bonuses a dungeon run can roll."""

from __future__ import annotations

from enum import StrEnum
from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.columns import held
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.term_row import TermKey, TermRead
from idleonwikibot.models._core.types import DisplayText


class DungeonPassive(BonusCurved):
    """One passive: what it does, and how it grows.

    The effect's text uses `@` where a line breaks, which is the game's own
    marker and not part of the name.
    """

    effect: DisplayText = at(0)
    #: How the bonus grows with its level: the game's own function and the two
    #: arguments it takes. Gathered rather than spread across three fields,
    #: because what a coefficient means depends on the function beside it --
    #: `x2` is a rate under `add` and an interval under `intervalAdd`.
    scaling: Scaling | None = held(x1=1, x2=2, func=3)
    #: The amount's unit: `%` for a percentage, the game's blank `_` for a flat
    #: amount.
    unit: DisplayText = at(4)
    #: The key the game totals the bonus under: `DungeonCalc("BonusCalcs")`
    #: writes `DungeonStatsA[stat_key]`, and `DungeonStat` reads it back
    #: (`maxHp`, `critChance`, `EXP`).
    stat_key: DisplayText = at(5)
    #: The passive's place in its source's list, the index the game reads it by
    #: (``FlurboShop(k)`` is the Flurbo shop's passive ``k``); set by the repository.
    position: int = 0

    class Meta:
        width = 6
        match_on = "effect"
        hide = ("position", "stat_key")

    def render(self) -> str:
        return str(self.effect)

    #: The passive's scaling.
    scaled_by: ClassVar[str] = "scaling"


class DungeonPassiveReading(StrEnum):
    """Which passives a stat formula's term reads: the Flurbo shop's, or the dungeon's own, by the source the
    game files a set under."""

    FLURBO = "Flurbo"
    DUNGEON = "Dungeon"


class DungeonPassiveSet(Model):
    """The passives one source offers.

    Two sources, two sections: `DungPassiveStats` is the dungeon's own and
    `DungPassiveStats2` is the Flurbo shop's. They are the same shape, so the
    source is the key rather than a field on every row.
    """

    source: str
    passives: list[DungeonPassive] = []
    #: The most level the source's passives can be bought to (the
    #: ``dungeon_passive_caps`` code fact); None on a build read before it.
    max_level: int | None = None

    class Meta:
        match_on = "source"
        hide = ("source",)

    def render(self) -> str:
        return f"{self.source}: {len(self.passives)} passives"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The passive the slot reads, its words from its effect and unit."""
        one = self.passives[slot or 0]
        return BonusFace(name=str(one.effect), text=f"+{{{one.unit} {one.effect}", curve=counted(one.bonus_curve))

    def term_read(self, reading: str) -> TermRead | None:
        """The set's passives, each with its place in the set, by position (the Flurbo shop's) or by the stat
        key the dungeon's stats total them under; the other source's sets do not count."""
        named = DungeonPassiveReading(reading)
        if self.source != named.value:
            return None
        keys: list[tuple[TermKey, int | None]] = [
            (one.position if named is DungeonPassiveReading.FLURBO else str(one.stat_key), at)
            for at, one in enumerate(self.passives)]
        return TermRead(keys=keys, words=[str(one.effect) for one in self.passives])
