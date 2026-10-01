"""What the Coral Reef screen fills each coral's description marks with."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models.world7.coral_reef_fill import CoralReefFill
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "coral_fills"

#: Where the game keeps each coral's level: ``Spelunk[13][coral]``.
LEVELS = "Spelunk[13]"

#: The levels a fill is run at to tell whether it is so much per level.
TRIED = (1, 2, 3, 7)


def per_level(expression: str, coral: int) -> float | None:
    """The amount per level where the fill is the level times a constant, else None.

    Run with only the coral's own level bound: a fill that reads anything else
    is refused, and that is None too.
    """
    found = []
    for level in TRIED:
        levels = [0] * (coral + 1)
        levels[coral] = level
        try:
            value = run_rule(expression, bindings={LEVELS: levels})
        except RuleRefused:
            return None
        if isinstance(value, bool) or not isinstance(value, int | float):
            return None
        found.append(float(value) / level)
    return found[0] if found[0] and all(one == found[0] for one in found) else None


class CoralReefFillRepo(Repository[CoralReefFill]):
    """One row per mark the screen fills, keyed ``<coral>:<mark>``."""

    sections = (FACTS,)
    category = "Worlds/7"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        for coral, marks in fact["fills"].items():
            for mark, expression in marks.items():
                at = int(coral)
                self.add(f"{at}:{mark}", CoralReefFill(
                    coral=at, mark=mark, expression=expression, per_level=per_level(expression, at),
                ))
