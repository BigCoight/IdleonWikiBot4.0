"""Cooking Mastery's flavours and its yellow points' meal multiplier."""

from __future__ import annotations

from idleonwikibot.facts.world_4.cooking.cooking_mastery.cooking_mastery import (
    COOKING_MASTERY_FLAVOURS,
    COOKING_MASTERY_RULES,
    COOKING_MASTERY_TEXTS,
    CookingMasteryFlavoursRecord,
    CookingMasteryRulesRecord,
)
from idleonwikibot.models.world_4.cooking.cooking_mastery.cooking_mastery import (
    CookingMasteryFlavour,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

#: The ``RandoListo2`` entry holding the flavours' names.
FLAVOUR_NAMES = "flavour_names"


class CookingMasteryRepo(Repository[CookingMasteryFlavour]):
    """Every Cooking Mastery flavour, keyed by its place in the game's order.

    From the ``cooking_mastery_*`` code facts: the names are ``RandoListo2``'s
    flavour names, a level's amount the entry the flavours' rule reads, the
    rank each unlocks at ``RankREQcook``, and the text the flavours' hovers.

    ``meal_rules`` holds the yellow points' meal multiplier and the rank list,
    ``scaling`` what each flavour's amount is multiplied by. A build extracted
    before the facts existed holds nothing here, and says so.
    """

    sections = ("RandoListo2",)
    place = Place("Cooking", "Cooking Mastery")

    lists: RandoListo2Repo

    meal_rules: CookingMasteryRulesRecord | None
    scaling: CookingMasteryFlavoursRecord | None

    def build(self) -> None:
        self.meal_rules = self.fact(COOKING_MASTERY_RULES)
        self.scaling = self.fact(COOKING_MASTERY_FLAVOURS)
        texts = self.fact(COOKING_MASTERY_TEXTS)
        if self.meal_rules is None or self.scaling is None or texts is None:
            self.version.problem("RandoListo2's Cooking Mastery flavours: this build holds no cooking_mastery facts")
            return
        names = self.lists.elements(FLAVOUR_NAMES)
        amounts = next((one.elements for one in self.lists.as_list if one.index == self.scaling.per_level_row), [])
        if not (len(names) == len(amounts) == len(texts.texts)) or len(self.meal_rules.ranks) < len(names):
            self.version.problem(
                f"Cooking Mastery: {len(names)} flavour names, {len(amounts)} amounts, {len(texts.texts)} texts "
                f"and {len(self.meal_rules.ranks)} ranks do not line up"
            )
            return
        for index, name in enumerate(names):
            self.add(str(index), CookingMasteryFlavour(
                index=index, name=name.replace("_", " "), per_level=float(amounts[index]),
                rank=self.meal_rules.ranks[index], text=texts.texts[index].replace("_", " "),
            ))

    def meal_multiplier(self, points: float) -> float | None:
        """A meal's multiplier for ``points`` yellow points; None without the rule."""
        if self.meal_rules is None:
            return None
        return 1 + self.meal_rules.pct * points / (points + self.meal_rules.soften) / self.meal_rules.pct
