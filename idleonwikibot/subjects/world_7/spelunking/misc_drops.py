"""A Spelunking misc drop's chance per broken rock, in words, from the rule `SpelunkingMiscDropRepo` names."""

from __future__ import annotations

from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_7.spelunking.spelunking_misc_drops import SHOP_BONUS
from idleonwikibot.models.world_7.spelunking.misc_drop import SpelunkingMiscDrop

#: The counter a rule's words name: the misc drop's rule reads no level.
COUNTER = "Level"


class SpelunkingDropChance(Shown[SpelunkingMiscDrop]):
    """The drop's chance per broken rock: the misc drop's rule, the shop upgrade's bonus named by the
    upgrade, times the drop's share."""

    chance_words: str

    @classmethod
    def of(cls, one: SpelunkingMiscDrop, source: Source, **given: object) -> SpelunkingDropChance:
        words = rule_in_words(one.chance, source, {SHOP_BONUS: one.upgrade}, COUNTER, times=one.share)
        return super().of(one, source, chance_words=words, **given)
