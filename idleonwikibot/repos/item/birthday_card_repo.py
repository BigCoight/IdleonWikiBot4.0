"""What reading a Birthday Card drops."""

from __future__ import annotations

from idleonwikibot.models.item.anvil_recipe_source import RecipeSourceKind
from idleonwikibot.models.item.birthday_card_drop import BirthdayCardDrop
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.item.anvil_recipe_source_repo import (
    RECIPE_ITEM,
    AnvilRecipeSourceRepo,
)

#: The record the facts pass writes the card under.
FACT = "birthday_card"


class BirthdayCardRepo(Repository[BirthdayCardDrop]):
    """``_customblocks.birthday_card``, one row per drop, keyed by its place in the code.

    **A recipe drop is resolved through the recipe's own sources**: the roll
    keeps the drop's item (``SmithingRecipes1``, anvil tab 1) but not the
    recipe's place, which the anvil's unlock reader reads from the same call.
    The recipe is the one on that tab whose sources name the card. A drop with a
    state test or no chance is refused: it has no unconditional chance to state.
    """

    sections = (FACTS,)
    category = "Item"

    sources: AnvilRecipeSourceRepo
    recipes: AnvilRecipeRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        card = str(found["item"])
        for index, leaf in enumerate(found["outcomes"]):
            item, chance = leaf.get("item"), leaf.get("chance")
            if not isinstance(item, str) or chance is None or leaf.get("states"):
                self.version.problem(f"{FACT} {index}: no item, no chance or behind a state test")
                continue
            recipe = self._recipe(card, item) if item.startswith(RECIPE_ITEM) else None
            if item.startswith(RECIPE_ITEM) and recipe is None:
                self.version.problem(f"{FACT} {index}: no {item} recipe names {card} as its source")
                continue
            try:
                row = BirthdayCardDrop(
                    index=index,
                    item=item,
                    quantity=None if recipe else leaf.get("quantity"),
                    recipe=recipe,
                    chance=chance,
                )
            except ValueError as error:
                self.version.problem(f"{FACT} {index}: {error}")
                continue
            self.add(str(index), row)

    def _recipe(self, card: str, item: str) -> str | None:
        """The item crafted by the one recipe on ``item``'s tab that ``card`` unlocks."""
        tab = int(item.removeprefix(RECIPE_ITEM) or 1) - 1
        unlocked = [
            one
            for one in self.sources.as_list
            if one.tab == tab
            and any(source.kind == RecipeSourceKind.Item and source.reference == card for source in one.sources)
        ]
        if len(unlocked) != 1:
            return None
        crafted = [
            one.internal_name
            for one in self.recipes.as_list
            if one.tab == tab + 1 and one.craft_number == unlocked[0].recipe + 1
        ]
        return crafted[0] if len(crafted) == 1 else None
