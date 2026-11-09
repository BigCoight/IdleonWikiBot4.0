"""The Luminous Menagerie's unlocks."""

from __future__ import annotations

import re

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.enemies.omega_ball_drop import OMEGA_BALL_DROP
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.items.obol_item import ObolItem
from idleonwikibot.models.world_7.luminous_menagerie.menagerie import MenagerieUnlock
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rules import (
    INPUTS,
    UNLOCKS,
    expression,
    open_at,
    run,
)

#: The entries of `Research` holding the unlocks' texts and their hover texts.
TEXTS, HOVERS = section_indexes(
    "Research", "MenagerieUnlockTexts", "MenagerieUnlockHovers"
)
#: The screen's ``?`` button, drawn after a text that has a hover text.
HOVER_MARK = "膛"
#: What the hover list holds for an unlock with none.
NO_HOVER = "_"
#: The mark the screen fills with a chance's N ("1 in $"), and the save count the chance falls with.
ODDS_MARK = "$"
OMEGA_COUNT = "OptionsListAccount[626]"
#: The save slot holding the Scurge level, as the rules name it.
SCURGE_LEVEL = "Menagerie[0][8]"


class MenagerieUnlockRepo(Repository[MenagerieUnlock]):
    """`Research[56]` and `[62]`, keyed by the unlock's place in the game's order.

    The cost and the rank each opens at are the game's rules
    (``MenagerieStuff("Cost", 1, i)`` and ``("UpgUnlocked", 1)``). The cost is
    as the screen writes it below a billion: rounded. The one text with a
    chance (``$``, the Omega Arcade Balls) gets the chance's N with none of the
    balls owned, before Drop Rarity divides it.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Luminous Menagerie")
    source = "derived"

    item_rows: SpecificItemRepo

    def build(self) -> None:
        section = values_by_position(self.research_lists)
        rules = self.fact(MENAGERIE_RULES)
        if len(section) <= TEXTS or rules is None:
            return
        hovers = section[HOVERS] if len(section) > HOVERS else []
        drop = self.fact(OMEGA_BALL_DROP)
        if drop is not None and f"OptionsListAccount[{drop.found}]" != OMEGA_COUNT:
            self.version.problem(
                f"Omega Arcade Balls are counted in OptionsListAccount[{drop.found}], not {OMEGA_COUNT}"
            )
        for position, text in enumerate(section[TEXTS]):
            hover = hovers[position] if position < len(hovers) else NO_HOVER
            try:
                rank = open_at(rules, UNLOCKS, position)
                if rank is None:
                    raise ValueError("no rank opens it")
                if (
                    ODDS_MARK in str(text)
                    and drop is not None
                    and position != drop.unlock
                ):
                    raise ValueError(
                        f"its chance is the Omega Arcade Ball drop of unlock {drop.unlock}"
                    )
                one = MenagerieUnlock(
                    position=position,
                    text=str(text).replace(HOVER_MARK, "").rstrip("_"),
                    hover=None if hover == NO_HOVER else hover,
                    cost=round(run(rules, "Cost", UNLOCKS, position)),
                    rank=rank,
                    odds=1
                    / run(rules, "OmegaArcBallChance", UNLOCKS, bindings={OMEGA_COUNT: 0})
                    if ODDS_MARK in str(text)
                    else None,
                )
            except (ValueError, RuleRefused) as error:
                self.refused(f"Menagerie unlock {position}", error)
                continue
            self.add(str(position), one)

    def scurge_exp_formula(self) -> str | None:
        """The Scurge EXP the next Scurge level takes, as a formula of the Scurge level ``L``:
        the game's rule. None where the build has none."""
        rules = self.fact(MENAGERIE_RULES)
        if rules is None or "ScurgeEXP_Req" not in rules.rules:
            return None
        try:
            return level_formula(
                expression(rules, "ScurgeEXP_Req"),
                {SCURGE_LEVEL: "L"},
                INPUTS,
                (UNLOCKS, 0),
            )
        except (RuleRefused, KeyError) as error:
            self.refused("Menagerie Scurge EXP formula", error)
            return None

    def scurge_unlock(self) -> MenagerieUnlock | None:
        """The unlock that opens the Scurgeworks: the one ``ScurgeUnlocked`` tests ownership of."""
        rules = self.fact(MENAGERIE_RULES)
        if rules is None or "ScurgeUnlocked" not in rules.rules:
            return None
        found = re.search(r'"UnlockOwned",\s*(\d+)', expression(rules, "ScurgeUnlocked"))
        return self.by_key.get(found.group(1)) if found else None

    def multiplied_obol_stats(self) -> list[str]:
        """The stats an obol carries that the Obol MISC multiplier reaches, in the order the wiki lists them.

        The game multiplies every stat its total reads except the four primary stats
        (``TotalStats``'s last branch); an obol holds Weapon Power, Defence and its skill's power.
        """
        obols: list[ObolItem] = []
        for one in self.item_rows.as_list:
            match one:
                case ObolItem():
                    obols.append(one)
                case _:
                    continue
        skills = sorted({str(one.skill) for one in obols if one.skill and float(one.skill_power) > 0})
        stats = {
            "Weapon Power": any(float(one.weapon_power) > 0 for one in obols),
            "Defence": any(float(one.defence) > 0 for one in obols),
            **{f"{skill} Power": True for skill in skills},
        }
        return [name for name, held in stats.items() if held]

    def unmultiplied_obol_bonuses(self) -> list[str]:
        """The bonus slots obols carry, by name, which the Obol MISC multiplier does not reach.

        ``TotalStats`` adds an obol's bonus slots to the extra bonuses (its
        ``calcEtcBonuses`` branch) as they stand; the multiplier reaches only the sum it
        returns for one stat.
        """
        names: set[str] = set()
        for one in self.item_rows.as_list:
            match one:
                case ObolItem():
                    names.update(one.bonus_names)
                case _:
                    continue
        return sorted(names)

    def omega_chance_formula(self) -> str | None:
        """The chance a mob drops an Omega Arcade Ball, before Drop Rarity, as a formula of the
        balls found ``L``, in the calculator's language: the game's rule. None where the build has none."""
        rules = self.fact(MENAGERIE_RULES)
        if rules is None:
            return None
        try:
            return level_formula(
                expression(rules, "OmegaArcBallChance"),
                {OMEGA_COUNT: "L"},
                INPUTS,
                (UNLOCKS, 0),
            )
        except (RuleRefused, KeyError) as error:
            self.refused("Menagerie Omega Arcade Ball chance formula", error)
            return None
