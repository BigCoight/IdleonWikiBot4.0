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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.forge_card import ForgeCardDrop
from idleonwikibot.models._core.base import Model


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


FORGE_CARD_DROP = Fact(
    name="forge_card_drop",
    at=WHOLE_FILE,
    about="what taking bars out of a forge slot rolls for a card, by slot and bars moved",
    read=ForgeCardDrop(),
    gives=ForgeCardDropRecord,
)
