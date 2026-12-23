"""``Module:Cards/data.json``: how often a card drops, and what each tier of a card set needs and gives.

- **Card drop** (`CardDropRulesRepo`): one row, the card drop multiplier and the chances and AFK
  hours it sets, as a calculator (`CardDropCalculator`) ``Module:Cards`` draws.
- **Set tiers** (`CardSetTierRepo`): each tier of a card set (``set=``), the card levels it needs added up
  over the set, the bonus it gives, and the skills a Skill EXP multiplier leaves out.
- **Capped** (`HiddenCaps`): each card whose bonus the game stops counting short of its seventh tier, and the note on it.
"""

from __future__ import annotations

from typing import Self

from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.skill_exp_notes import missed_skills_note
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.core.wiki.upgrade_caps import hidden_cap_note
from idleonwikibot.models.cards.card_sets.card_set_tier import CardSetTier
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_drop_rules_repo import CardDropRulesRepo
from idleonwikibot.repos.cards.card_sets.card_set_tier_repo import CardSetTierRepo
from idleonwikibot.subjects.cards.card_drop import CardDropCalculator
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import HiddenCaps, RowCaps


class SetTierShown(Shown[CardSetTier]):
    """A tier with the stars every card shows at its level (a card's first level shows none), and its set's note."""

    stars: int
    skills_note: str | None = None

    @classmethod
    def of(cls, one: CardSetTier, source: Source, **given: object) -> Self:
        return super().of(one, source, stars=one.tier - 1, skills_note=missed_skills_note(one.skills), **given)


class CardCapShown(Shown[RowCaps]):
    """A card whose bonus stops short, with the note `CardTable` and the card's own box write under its effect."""

    cap_note: str | None = None

    @classmethod
    def of(cls, one: RowCaps, source: Source, **given: object) -> Self:
        return super().of(one, source, cap_note=hidden_cap_note(one.caps), **given)


class Cards(Subject):
    """``Module:Cards/data.json``, data only: ``Module:Cards`` lays it out."""

    place = Place("Cards")
    table_notes = False

    set_tiers = Table(CardSetTierRepo, key="tier", row=SetTierShown, filters=("set",),
                      hidden=("skills",), files={"star_file": "Star{stars}.png"})
    capped = Table(HiddenCaps, key="name", row=CardCapShown, where="of_card", hidden=("caps", "repository", "of_card"))
    cardDrop = Values(CardDropRulesRepo, row=CardDropCalculator)  # noqa: N815 - the module's name for the table
