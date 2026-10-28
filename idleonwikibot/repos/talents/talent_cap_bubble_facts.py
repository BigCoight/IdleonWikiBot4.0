"""The talent whose highest level is a bubble's level plus a meal's bonus, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.talents.talent_cap_bubble import TALENT_CAP_BUBBLE
from idleonwikibot.models.talents.talent_cap_bubble import TalentCapBubble
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_4.cooking.meals.cooking_meal_repo import CookingMealRepo


class TalentCapBubbleFacts(Repository[TalentCapBubble]):
    """The ``talent_cap_bubble`` code fact, keyed by the talent's id, its bubble and meal named.

    The bubble is the one at the fact's place in its cauldron (`AlchemyBubbleRepo`, cauldrons in the
    game's order); the meal is the one whose bonus key the fact names (`CookingMealRepo`). A build
    extracted before the fact existed holds nothing here.
    """

    place = Place("Talents")
    facts_optional = True

    bubbles: AlchemyBubbleRepo
    meals: CookingMealRepo

    def build(self) -> None:
        fact = self.fact(TALENT_CAP_BUBBLE)
        if fact is None:
            return
        cauldrons = list(dict.fromkeys(one.cauldron for one in self.bubbles.as_list))
        bubble = next((one for one in self.bubbles.as_list if fact.cauldron < len(cauldrons)
                       and one.cauldron == cauldrons[fact.cauldron] and one.index == fact.bubble), None)
        meal = next((one for one in self.meals.as_list if str(one.bonus_key) == fact.meal), None)
        if bubble is None or meal is None:
            self.version.problem(f"TalentCapBubbleFacts: no bubble {fact.cauldron}:{fact.bubble} or no meal "
                                 f"keyed {fact.meal!r}")
            return
        self.add(str(fact.talent), TalentCapBubble(talent=fact.talent, least=fact.least,
                                                   bubble=str(bubble.name).replace("_", " "),
                                                   meal=str(meal.name).replace("_", " ")))
