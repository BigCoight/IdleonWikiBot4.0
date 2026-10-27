"""``Module:Beanstalk/data.json``: the golden foods the Beanstalk takes.

- **Foods** (`BeanstalkFoodRepo`): each food in the stalk's order and its
  golden food text, its mark ``[`` filled with the range a stack's bonus spans,
  from a stack of 10,000 to one of a million.
- **Bonuses**: what a stack of 10,000, 100,000 and 1 million adds, from the
  game's ``GoldFoodBonuses`` with no golden food multiplier; a percentage where
  the food's text writes one.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.sneaking.beanstalk_food_repo import BeanstalkFoodRepo

#: Where a golden food's text puts its amount.
AMOUNT = "["


def stack(size: float) -> str:
    """A stack's size as its heading writes it: ``10K``, ``1M``."""
    return f"{size / 1e6:g}M" if size >= 1e6 else f"{size / 1e3:g}K"


class Beanstalk(Subject):
    """The Beanstalk's foods and what each stack of one adds."""

    place = Place("Sneaking")

    foods = Table(BeanstalkFoodRepo, key="food", fields=("position", "effect", "bonus_range", "range_join"))
    bonuses = Table(
        BeanstalkFoodRepo,
        key="food",
        fields=("bonuses", "unit"),
        values={"tier_heads": lambda rows: [(lambda size: stack(size) + " Stack")(one) for one in (rows[0].stacks if rows else [])]},
    )

    def food(self, one: Any) -> str:
        return self.source.item_name(one.item)

    def position(self, one: Any) -> int:
        """The food's place in the stalk's order, from 1."""
        return [str(food.item) for food in self.source.repo(BeanstalkFoodRepo).as_list].index(str(one.item)) + 1

    def effect(self, one: Any) -> str:
        return str(one.effect).strip()

    def unit(self, one: Any) -> str:
        """``%`` where the food's text writes its bonus as a percentage."""
        return "%" if AMOUNT + "%" in one.effect else ""

    def bonus_range(self, one: Any) -> Sequence[float]:
        """A stack's bonus at its least and at its most."""
        return [one.bonuses[0], one.bonuses[-1]] if one.bonuses else []

    def range_join(self, one: Any) -> str:
        """Between the range's ends: the unit after the first, then an arrow."""
        return self.unit(one) + " → "
