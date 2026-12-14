"""``Module:Cards/data.json``: how often a card drops.

- **Card drop** (`CardDropRulesRepo`): one row, the card drop multiplier and the chances and AFK
  hours it sets, as a calculator (`CardDropCalculator`) ``Module:Cards`` draws.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_drop_rules_repo import CardDropRulesRepo
from idleonwikibot.subjects.cards.card_drop import CardDropCalculator


class Cards(Subject):
    """``Module:Cards/data.json``'s card drop calculator, data only: ``Module:Cards`` lays it out."""

    place = Place("Cards")
    table_notes = False

    cardDrop = Values(CardDropRulesRepo, row=CardDropCalculator)  # noqa: N815 - the module's name for the table
