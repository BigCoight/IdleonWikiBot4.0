"""The Miniature Soul Apparatus's bonuses, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.models.world5.msa_bonus import MsaBonus
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, least_whole

FACT = "msa_bonuses"

#: The total waves, as the rules read them: the Rift actor's ``_GenINFO[114]``.
WAVES = 'PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481")._GenINFO[114]'

#: Waves far enough in that every bonus is counting.
FAR = 10_000


class MsaBonusRepo(Repository[MsaBonus]):
    """``_customblocks.msa_bonuses``, one row per bonus, keyed by its number.

    Each bonus's rule is run on the total waves: ``per_ten_waves`` is what ten
    more waves add far in, ``waves_before`` the waves before its first step.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for bonus in found["bonuses"]:
            rule = bonus["expression"]

            def at(waves: int, rule: str = rule) -> float:
                return float(run_rule(rule, bindings={WAVES: waves}))

            try:
                first = least_whole(lambda waves: at(waves) > 0, 0, FAR)
                row = MsaBonus(
                    index=bonus["index"],
                    gate=bonus["gate"],
                    gate_index=bonus["gate_index"],
                    per_ten_waves=round(at(FAR + 10) - at(FAR), 9),
                    waves_before=(first or 0) - 10,
                )
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{FACT} {bonus['index']}: {error}")
                continue
            self.add(str(row.index), row)
