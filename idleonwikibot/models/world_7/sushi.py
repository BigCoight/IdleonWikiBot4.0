"""The sushi station."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class Sushi(Model):
    """One sushi: what it is called, what knowledge it needs, what it unlocks.

    Six rows of `Research` describe the sushi between them, and they are **not
    all parallel**. Names, unlock descriptions and unlock bonuses run one per
    sushi, 64 each on 1.22. The knowledge category runs 59, and its value is an
    index into an eleven-entry table of knowledge labels and base values. So a
    sushi's knowledge is reached in two hops.

    **The five sushi past the end of the category list feed category 0.** The
    game's knowledge loop runs to `MaxTier` and reads `Research[33][59..63]`
    past the end; `asNumber` turns the missing value into 0.

    None of the six is named by a logic rule; two are named in
    `overrides/names/section_indexes/` on the strength of their contents.
    """

    index: Count
    name: DisplayText
    unlock_description: DisplayText
    unlock_bonus: Numeric

    #: Which knowledge type the sushi feeds, and what that type gives. Absent
    #: where the category names a type the knowledge table has not got.
    knowledge_category: Count | None = None
    knowledge_label: DisplayText = ""
    knowledge_base: Numeric = 0

    class Meta:
        match_on = "name"
        #: The row's position in the game's own table.
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)


class StationUpgrade(BonusCurved, WordsInDescription):
    """One upgrade of the sushi station, of Minehead or of the Jelly Operation.

    **Every column here is named by a rule the game runs, and none of them by
    what the numbers look like.** The first column of a cost table is almost
    always a base cost, and reading this one that way puts a max level of 1 on
    33 of the 45 upgrades and leaves the cost multiplier unnamed. The four rules
    that settle it, quoted because they are the evidence::

        UpgradeAvailable  save.Sushi[2][e] < SushiUPG[e][1]
                          or SushiUPG[e][1] > 998
        UpgCost           pow(SushiUPG[e][2], save.Sushi[2][e])
        UpgradeQTY        SushiUPG[floor(t)][3] * save.Sushi[2][floor(t)]
        UpgCost           if SushiUPG[e][4] != 0: multiplier = SushiUPG[e][4]

    ``save.Sushi[2][e]`` is the upgrade's own level, so column 1 is what the
    level is allowed to reach -- and the `> 998` arm is the game's own way of
    saying a 9999 means no limit at all.

    **`MineheadUPG` shares these columns and its own rules say the same three
    things**, against `save.Research[8]` rather than `save.Sushi[2]`, and so
    do `JellyUPG`'s, against `save.Research[17]`. Sharing a model means sharing
    a claim about what the columns mean, so each table is evidenced rather than
    assumed to match.
    """

    name: DisplayText = at(0)
    max_level: Count = at(1)
    #: Raised to the power of the current level to price the next one.
    cost_exponent: Numeric = at(2)
    bonus_per_level: Numeric = at(3)
    #: Scales the whole cost. **A zero here means one**, not free: the game
    #: tests for it and falls back to 1.
    cost_multiplier: Numeric = at(4)
    description: DisplayText = at(5)

    #: Where the interface lists it: `Research[32]` for the sushi station,
    #: `Research[44]` for the Jelly Operation. -1 where the order gives the row
    #: no place, and 0 for a table that has no order at all.
    display_order: Count = 0

    #: What the screen fills the text's ``$`` with at each level, where it
    #: computes it from the level (its fill repository); None where it reads
    #: the player's state or writes no ``$``.
    dollar_curve: LevelCurve | None = None

    class Meta:
        width = 6
        match_on = "name"
        hide = ("display_order",)

    def render(self) -> str:
        return str(self.name)

    #: The bonus is the level times this.
    level_times: ClassVar[str] = "bonus_per_level"


class SushiStationUpgrade(StationUpgrade):
    """One upgrade to the station itself: its price follows where the screen lists it."""

    class Meta(StationUpgrade.Meta):
        costs = (Cost(
            formula="ifequal({cost_multiplier}, 0, 1, max(0.1, {cost_multiplier})) "
                    "* (5 + {display_order} + pow(max(0, {display_order} - 1), 2)) "
                    "* pow(1.5 + max(0, {display_order} - 3) / 16, max(0, {display_order} - 4)) "
                    "* pow(1.3, max(0, {display_order} - 20)) * pow({cost_exponent}, L)",
            currency="Bucks", levels="max_level",
        ),)


class JellyUpgrade(StationUpgrade):
    """One upgrade of the Jelly Operation: its price follows its place in the buying order, the first free."""

    class Meta(StationUpgrade.Meta):
        costs = (Cost(
            formula="ifequal({display_order}, 0, 0, ifequal({cost_multiplier}, 0, 1, max(0.1, {cost_multiplier})) "
                    "* (1 + {display_order} / 7) * (6 + 5 * {display_order} + pow({display_order}, 2)) "
                    "* pow(1.4 + max(0, {display_order} - 3) / 30, max(0, {display_order} - 4)) "
                    "* pow(1.3, max(0, {display_order} - 20)) * pow({cost_exponent}, L))",
            levels="max_level",
        ),)


class MineheadUpgrade(StationUpgrade):
    """One of Minehead's upgrades: its price follows its place in the table, the server's own factor at its least."""

    class Meta(StationUpgrade.Meta):
        costs = (Cost(
            formula="(5 + {place} + pow(max(0, {place} - 2), 1.3)) * pow(2, max(0, {place} - 4)) * pow({cost_exponent}, L)",
            levels="max_level", note="The server raises the price past the tenth upgrade.",
        ),)
