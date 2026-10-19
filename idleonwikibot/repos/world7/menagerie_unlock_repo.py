"""The Luminous Menagerie's unlocks."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.world7.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.models.world7.menagerie import MenagerieUnlock
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.rule_text import level_formula
from idleonwikibot.repos.world7.menagerie_rules import (
    INPUTS,
    UNLOCKS,
    expression,
    open_at,
    run,
)

#: The entries of `Research` holding the unlocks' texts and their hover texts.
TEXTS, HOVERS = 56, 62
#: The screen's ``?`` button, drawn after a text that has a hover text.
HOVER_MARK = "膛"
#: What the hover list holds for an unlock with none.
NO_HOVER = "_"
#: The mark the screen fills with a chance's N ("1 in $"), and the save count the chance falls with.
ODDS_MARK = "$"
OMEGA_COUNT = "OptionsListAccount[626]"


class MenagerieUnlockRepo(Repository[MenagerieUnlock]):
    """`Research[56]` and `[62]`, keyed by the unlock's place in the game's order.

    The cost and the rank each opens at are the game's rules
    (``MenagerieStuff("Cost", 1, i)`` and ``("UpgUnlocked", 1)``). The cost is
    as the screen writes it below a billion: rounded. The one text with a
    chance (``$``, the Omega Arcade Balls) gets the chance's N with none of the
    balls owned, before Drop Rarity divides it.
    """

    sections = ("Research",)
    category = "Worlds/7"
    source = "derived"

    def build(self) -> None:
        section = self.section()
        rules = self.fact(MENAGERIE_RULES)
        if len(section) <= TEXTS or rules is None:
            return
        hovers = section[HOVERS] if len(section) > HOVERS else []
        for position, text in enumerate(section[TEXTS]):
            hover = hovers[position] if position < len(hovers) else NO_HOVER
            try:
                rank = open_at(rules, UNLOCKS, position)
                if rank is None:
                    raise ValueError("no rank opens it")
                one = MenagerieUnlock(
                    position=position, text=str(text).replace(HOVER_MARK, "").rstrip("_"),
                    hover=None if hover == NO_HOVER else hover,
                    cost=round(run(rules, "Cost", UNLOCKS, position)), rank=rank,
                    odds=1 / run(rules, "OmegaArcBallChance", UNLOCKS, bindings={OMEGA_COUNT: 0})
                    if ODDS_MARK in str(text) else None,
                )
            except (ValueError, RuleRefused) as error:
                self.version.problem(f"Menagerie unlock {position}: {error}")
                continue
            self.add(str(position), one)

    def omega_chance_formula(self) -> str | None:
        """The chance a mob drops an Omega Arcade Ball, before Drop Rarity, as a formula of the
        balls found ``L``, in the calculator's language: the game's rule. None where the build has none."""
        rules = self.fact(MENAGERIE_RULES)
        if rules is None:
            return None
        try:
            return level_formula(expression(rules, "OmegaArcBallChance"), {OMEGA_COUNT: "L"}, INPUTS, (UNLOCKS, 0))
        except (RuleRefused, KeyError) as error:
            self.version.problem(f"Menagerie Omega Arcade Ball chance formula: {error}")
            return None
