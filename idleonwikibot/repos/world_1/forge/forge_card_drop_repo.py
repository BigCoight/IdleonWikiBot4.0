"""What taking bars out of the forge rolls for a card, read out of the game's code."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, cast

from idleonwikibot.facts.world_1.forge.forge_card_drop import (
    FORGE_CARD_DROP,
    Card,
    ForgeCardDropRecord,
    Roll,
)
from idleonwikibot.models.world_1.forge.forge_card_drop import ForgeCardDrop, ForgeCardTab
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The one row.
ONLY = "forge"


class ForgeCardDropRepo(Repository[ForgeCardDrop]):
    """One row, ``forge``, from the ``forge_card_drop`` code fact.

    The fact holds the roll and the card as chains over the slot, the way the
    game writes them; this lays them out a tab at a time, which is how the
    screen shows the slots. **A tab whose slots roll differently, or drop
    different cards, is a problem rather than a row**: the chains' steps fall
    on tab boundaries in every build read, and a tab row would hide one that
    does not. The upgrade's highest level is `RANDOlist[max_levels_list]` at
    the upgrade's position, the list the forge screen stops each upgrade at.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("RANDOlist",)
    place = Place("Forge", plumbing=True)

    lists: RandoListRepo

    def build(self) -> None:
        found = self.fact(FORGE_CARD_DROP)
        if found is None:
            return
        tabs = self._tabs(found)
        if tabs is None:
            return
        caps = self.lists.at(found.max_levels_list).elements
        upgrade = found.bonus_upgrade
        if upgrade >= len(caps):
            self.version.problem(f"{FORGE_CARD_DROP.name}: RANDOlist {found.max_levels_list} has no upgrade {upgrade}")
            return
        self.add(
            ONLY,
            ForgeCardDrop(
                tabs=tabs,
                more_than_bars=found.more_than_bars,
                exponent=found.exponent,
                bonus_rounded_up=found.bonus_rounded_up,
                bonus_per_level=found.bonus_per_level,
                bonus_divisor=found.bonus_divisor,
                bonus_upgrade=upgrade,
                # The list's text; the model reads it as a whole number.
                bonus_max_level=cast(int, caps[upgrade]),
            ),
        )

    def _tabs(self, found: ForgeCardDropRecord) -> list[ForgeCardTab] | None:
        """The tabs the roll's chain covers, or None after recording why not."""
        width = found.slots_per_tab
        slots = max(step.below_slot for step in found.rolls if step.below_slot is not None)
        if slots % width:
            self.version.problem(f"{FORGE_CARD_DROP.name}: {slots} slots do not fill tabs of {width}")
            return None
        tabs = []
        for tab in range(slots // width):
            first, last = tab * width, tab * width + width - 1
            rolls = {_at(found.rolls, slot, "roll") for slot in range(first, last + 1)}
            cards = {_at(found.cards, slot, "card") for slot in range(first, last + 1)}
            if len(rolls) != 1 or len(cards) != 1:
                self.version.problem(f"{FORGE_CARD_DROP.name}: tab {tab + 1} rolls {sorted(rolls)} for {sorted(cards)}")
                return None
            tabs.append(
                ForgeCardTab(tab=tab + 1, first_slot=first + 1, last_slot=last + 1, card=cards.pop(), roll=rolls.pop())
            )
        return tabs


def _at(chain: Sequence[Roll | Card], slot: int, field: str) -> Any:
    """The value a ``below_slot`` chain gives ``slot``, from 0."""
    for step in chain:
        if step.below_slot is None or slot < step.below_slot:
            return getattr(step, field)
    return None
