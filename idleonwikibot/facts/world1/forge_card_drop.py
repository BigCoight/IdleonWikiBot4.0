"""What taking bars out of the forge rolls for a card, which the game keeps in code.

The roll is made in the inventory's handler (``scripts.ActorEvents_38``), when
finished bars move from a forge slot into the inventory::

    1 == barsMoving && 3 < moved
        && Math.ceil(ForgeEtcDetails("CardChanceBONUS", 0)) * Math.pow(Math.max(0, moved), .6)
           > c.randomInt(1, 0 | ForgeEtcDetails("CardChance", slot))
    ... card = 4 > slot ? "CardsC16" : "CardsD16"

``slot`` is ``Math.floor((ItemDragID - 2) / 3)``, the forge slot the bars left.
The roll's size is a threshold chain in ``_customBlock_ForgeEtcDetails``
(``4>t?100:8>t?400:12>t||16>t?1e5:400``); the bonus is ``1 + ForgeStats(5) / 100``;
and ``ForgeStats(5)`` is ``2 * FurnaceLevels[5]``, the Puff Puff Go upgrade. The
forge screen (``scripts.ActorEvents_29``) shows slots ``t + 4 * MenuType2TabSelected``
on a tab, and caps each upgrade at ``RANDOlist[42][upgrade]``.

**A collection rolls once and drops one card**, and only when more than
``more_than_bars`` bars move at once. **The bonus is rounded up before it
multiplies**, so it is a whole multiplier, never the percentage the screen
prints. The chain's last value sits past the last slot and is never reached;
it is kept so a build that adds slots is read rather than guessed.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.composite import Entry, Is, OneOf, Within
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every
from idleonwikibot.facts.shapes.join import InBlock, InBranch, Join, Read
from idleonwikibot.facts.shapes.ladder import AllOf, Ladder
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.texts import Folded
from idleonwikibot.facts.shapes.values import entries, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Roll(Model):
    """One of ``ForgeCardDropRecord.rolls``."""

    below_slot: int | None
    roll: int | float


class Card(Model):
    """One of ``ForgeCardDropRecord.cards``."""

    below_slot: int | None
    card: str


class ForgeCardDropRecord(Model):
    """The ``forge_card_drop`` record."""

    slots_per_tab: int
    rolls: list[Roll]
    cards: list[Card]
    more_than_bars: int
    exponent: float
    bonus_rounded_up: bool
    bonus_divisor: float
    bonus_per_level: float
    bonus_upgrade: int
    max_levels_list: int


#: The inventory, which takes bars out of the forge and rolls; the forge screen.
INVENTORY, FORGE_SCREEN = Screen(named="scripts.ActorEvents_38"), Screen(named="scripts.ActorEvents_29")
#: The roll's size by slot: a chain of ``slot < n`` (or one of several) tests.
SIZES = Ladder(
    AllOf((("$below_slot > t", {"below_slot": Int()}), ("$_ || $below_slot > t", {"below_slot": Int()}))),
    OneOf((("roll", "$roll", {"roll": Folded()}),), key=None),
    closing=(("below_slot", None),),
)
#: The card by slot: a chain of ``slot < n`` tests on the slot the bars left.
CARDS = Ladder(
    AllOf((("$below_slot > $_", {"below_slot": Int()}),)),
    OneOf((("card", "$card", {"card": Text()}),), key=None),
    closing=(("below_slot", None),),
)

def _record(parts: dict[str, Json]) -> Record:
    """The parts as one, with the upgrade behind the stat the bonus reads.

    Raises:
        FactNotFound: If no arm of the stats answers that stat.
    """
    read = dict(parts)
    bonus, stats, caps = table(read.pop("bonus")), entries(read.pop("stats")), read.pop("max_levels_list")
    arm = next((table(one) for one in stats if table(one)["stat"] == bonus["stat"]), None)
    if arm is None:
        raise FactNotFound(f"ForgeStats({bonus['stat']}) is not a multiple of one FurnaceLevels entry")
    return {**read, "bonus_divisor": bonus["bonus_divisor"], "bonus_per_level": arm["bonus_per_level"],
            "bonus_upgrade": arm["bonus_upgrade"], "max_levels_list": caps}


FORGE_CARD_DROP = Fact(
    name="forge_card_drop",
    at=WHOLE_FILE,
    about="what taking bars out of a forge slot rolls for a card, by slot and bars moved",
    read=Join(
        {
            "tabs": Pieces((Same("ForgeIntervalProgress[$_ + $slots_per_tab * MenuType2TabSelected]"),),
                           {"slots_per_tab": Int()}, anchor=FORGE_SCREEN),
            "rolls": InBranch("ForgeEtcDetails", "CardChance", Read(SIZES), returned=True),
            # The roll, when enough bars move; the card it drops, by the slot the bars left.
            "roll": Pieces(
                ("if ($$$ && ($$$, $$$ && $moved > $more_than_bars && $bonus_rounded_up * pow(max(0, $moved), $exponent)"
                 ' > random.randomInt(1, ForgeEtcDetails("CardChance", $slot)))) { $$$cards }'
                 " else { $$$ }",),
                {"cards": Entry(Within("this._DummyText2 = $cards", {"cards": CARDS}), "cards"), "moved": Code(), "more_than_bars": Int(), "exponent": Number(),
                 "bonus_rounded_up": Is('ceil(ForgeEtcDetails("CardChanceBONUS", 0))'), "slot": Code()},
                anchor=INVENTORY, checks=("moved", "slot"),
            ),
            # The bonus: one forge stat over a divisor; each stat a multiple of one upgrade's level.
            "bonus": InBranch("ForgeEtcDetails", "CardChanceBONUS", Read(Within(
                "1 + ForgeStats($stat) / $bonus_divisor", {"stat": Int(), "bonus_divisor": Number()},
            )), returned=True),
            "stats": InBlock("ForgeStats", Read(Every(
                "$stat == $_ ? $bonus_per_level * FurnaceLevels[$bonus_upgrade] : $_",
                {"stat": Int(), "bonus_per_level": Number(), "bonus_upgrade": Int()},
            ))),
            "caps": Pieces((Same("round(FurnaceLevels[$_]) >= CustomLists.h.RANDOlist[$max_levels_list][$_]"),),
                           {"max_levels_list": Int()}, anchor=FORGE_SCREEN),
        },
        spread=("tabs", "roll", "caps"),
        record=_record,
    ),
    gives=ForgeCardDropRecord,
    place=Place("Forge"),
)
