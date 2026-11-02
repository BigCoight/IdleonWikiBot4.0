"""What each Research lens's ``{`` is, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.world_7.research.research_lens_rules import RESEARCH_LENS_RULES
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.world_7.research.research_lens_fill import ResearchLensFill
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.research.research_magnifier_repo import (
    ResearchMagnifierRepo,
)

#: The lens whose text the screen fills: the Kaleidoscope, type 2.
KALEIDOSCOPE = bot_parameter(2, why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: What the rule adds to its base from other systems, read from a save and
#: held at none: the Research grid's bonuses, the Jade Emporium, the Jelly
#: Operation's bonuses.
HELD_AT_NONE = ("ResearchStuff(...)", "Ninja(...)", "JellyOperation(...)")


class ResearchLensFillRepo(Repository[ResearchLensFill]):
    """One row per lens the screen fills ``{`` for, keyed by the lens's type.

    The screen writes ``round(100 * ResearchStuff("Kalei_MultiBase"))`` in the
    Kaleidoscope's text; the rule is run with every other system's share at
    none, which leaves its base. None is added where the rule reads anything
    else.
    """

    sections = ("Research",)
    place = Place("Research", plumbing=True)

    lenses: ResearchMagnifierRepo

    def build(self) -> None:
        rules = self.rules(RESEARCH_LENS_RULES)
        if rules is None or "Kalei_MultiBase" not in rules or self.lenses.get(str(KALEIDOSCOPE)) is None:
            return
        bindings: dict[str, Any] = dict.fromkeys(HELD_AT_NONE, lambda *_: 0)
        try:
            value = rules["Kalei_MultiBase"].run(0, 0, bindings=bindings)
        except (RuleRefused, ArithmeticError) as error:
            self.refused(f"{RESEARCH_LENS_RULES.name}", error)
            return
        self.add(str(KALEIDOSCOPE), ResearchLensFill(index=KALEIDOSCOPE, value=round(Percent.of_fraction(float(value)))))
