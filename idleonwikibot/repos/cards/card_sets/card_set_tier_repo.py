"""Each tier of each card set, by the cards the set holds."""

from __future__ import annotations

from collections import Counter

from idleonwikibot.facts.cards.card_set_tiers import CARD_SET_TIERS
from idleonwikibot.models.cards.card_sets.card_set_tier import CardSetTier
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.cards.card_sets.card_set_repo import CardSetRepo
from idleonwikibot.repos.general.skills.skill_exp_multiplier_repo import (
    SkillExpMultiplierRepo,
)


class CardSetTierRepo(Repository[CardSetTier]):
    """A set's tier is its cards' levels added up over the cards it holds, so each tier needs that many
    levels more. Every named card counts, whether a player can get it or not; a blank slot does not
    (`CardRepo` keys none). Keyed ``<set>:<tier>``."""

    #: Worked out from the sets and the cards, whose own rows carry a change to the changelog.
    place = Place("Card Sets", plumbing=True)

    sets: CardSetRepo
    cards: CardRepo
    multipliers: SkillExpMultiplierRepo

    def build(self) -> None:
        counted = self.fact(CARD_SET_TIERS)
        if counted is None:
            return
        held = Counter(str(card.category) for _key, card in self.cards.items())
        for name, one in self.sets.items():
            if not held[name]:
                self.version.problem(f"card set {name}: no card is in it")
                continue
            skills = self.multipliers.multiplier(CardSetRepo, name)
            for tier in range(1, counted.most + 1):
                self.add(f"{name}:{tier}", CardSetTier(
                    set=name, tier=tier, cards=held[name], levels_needed=held[name] * tier,
                    bonus=one.bonus, amount=float(one.scaling) * tier, skills=skills))
