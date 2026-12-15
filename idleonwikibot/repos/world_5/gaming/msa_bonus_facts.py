"""The Miniature Soul Apparatus's bonuses, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_5.gaming.msa_bonuses import MSA_BONUSES
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.world_5.gaming.msa_bonus import MsaBonus, marked
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_repo import (
    GamingSuperbitRepo,
)

#: The total waves, as the rules read them: the Rift actor's ``_GenINFO[114]``.
WAVES = 'PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481")._GenINFO[114]'

#: Waves far enough in that every bonus is counting.
FAR = bot_parameter(10_000, why="a bound, step or probe of the bot's own search, not a value of the game")

class MsaBonusFacts(Repository[MsaBonus]):
    """``_customblocks.msa_bonuses``, one row per bonus, keyed by its number.

    Each bonus's rule is run on the total waves: ``per_ten_waves`` is what ten
    more waves add far in, ``waves_before`` the waves before its first step.
    ``text`` is the gating Superbit's words with the amount marked, and
    ``bonus_curve`` the rule as a formula of the total waves.
    """
    place = Place("Gaming")

    superbits: GamingSuperbitRepo

    def build(self) -> None:
        found = self.fact(MSA_BONUSES)
        if found is None:
            return
        gates = self.superbits.as_list
        for bonus in found.bonuses:
            rule = bonus.expression
            gate = gates[bonus.gate_index] if bonus.gate == "superbit" and bonus.gate_index < len(gates) else None
            text, stated = marked(str(gate.description)) if gate is not None else ("", None)

            def at(waves: int, rule: str = rule) -> float:
                return real(run_rule(rule, bindings={WAVES: waves}))

            try:
                first = least_whole(lambda waves: at(waves) > 0, 0, FAR)
                per_ten = round(at(FAR + 10) - at(FAR), 9)
                formula = level_formula(rule, {WAVES: "L"})
                row = MsaBonus(
                    index=bonus.index,
                    gate=bonus.gate,
                    gate_index=bonus.gate_index,
                    per_ten_waves=per_ten,
                    waves_before=(first or 0) - 10,
                    text=text,
                    stated=None if stated == per_ten else stated,
                    bonus_curve=LevelCurve(kind="formula", formula=formula),
                )
            except (RuleRefused, ValueError) as error:
                self.refused(f"{MSA_BONUSES.name} {bonus.index}", error)
                continue
            self.add(str(row.index), row)
