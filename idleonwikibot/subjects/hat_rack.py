"""``Module:HatRack/data.json``: the hats the Hat Rack takes, and its rules.

- **Hats** (`HatRackHatRepo`): each hat the rack takes, in the game's order, and the stats and
  bonuses it gives there before the rack's multiplier.
- **Rules** (`HatRackRulesView`): one row, the multiplier's terms, the map whose portal unlocks the
  rack and what each of the four other terms of its count is; ``Module:HatRack``'s calculator reads them,
  and the multiplier in words (`HatRackMultiplierWords`), which its box shows until a count is typed.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.rule_notation import rule_in_words
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.hat_rack.hat_rack_hat_repo import HatRackHatRepo
from idleonwikibot.repos.world_3.hat_rack.hat_rack_page_views import (
    HatRackPageRules,
    HatRackRulesView,
)


class HatRackMultiplierWords(Shown[HatRackPageRules]):
    """The rack's multiplier as a reader reads it: each term by the game's name for it."""

    multiplier_words: str

    @classmethod
    def of(cls, one: HatRackPageRules, source: Source, **given: object) -> Self:
        words = {"hrCompanion": one.companion_name, "hrEvent": one.event_upgrade_name,
                 "hrOpponent": one.opponent_name, "hrSushi": one.sushi_name}
        return super().of(one, source, multiplier_words=rule_in_words(one.multiplier, source, words, "Hats deposited"))


class HatRack(Subject):
    """``Module:HatRack/data.json``'s hats table and rules, data only: ``Module:HatRack`` lays them out."""

    place = Place("Hat Rack")
    table_notes = False

    hats = Table(
        HatRackHatRepo, key="item",
        fields=("weapon_power", "strength", "agility", "wisdom", "luck", "defence",
                "bonus1_value", "bonus1_words", "bonus2_value", "bonus2_words"),
    )
    rules = Values(HatRackRulesView, row=HatRackMultiplierWords)
