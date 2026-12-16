"""The Fountain's bars that a Fountain upgrade adds, with what each needs and fills by on a fresh account."""

from __future__ import annotations

from idleonwikibot.core.bonuses.terms import code_terms
from idleonwikibot.core.extract.rule_expressions import function_body
from idleonwikibot.facts.world_5.the_caverns.fountain.fountain_rules import FOUNTAIN_RULES
from idleonwikibot.models._core.rule_price import RULE_NAMED
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_bar import FountainBar
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)

#: The call a bar's branch of `FountainBar_DoWeHave` reads for the upgrade that adds it.
UPGRADE_TOTAL = ("Holes2", "Fountain_BonTOT")
#: The rule a bar's fill rate is, as the bonus index keys it.
SPEED = "Holes2.FountainBar_Speed"


class FountainBarRepo(Repository[FountainBar]):
    """Each bar `FountainBar_DoWeHave(t)` holds through an upgrade, keyed by ``t``.

    A bar's branch reads its upgrade's total (``Holes2("Fountain_BonTOT", water, index)``); the
    fountain's own bar reads the caverns owned and has none. Bars run from ``t`` 0 until a ``t``'s
    branch reads what the one before it read: the rule's last arm, which answers every ``t`` past it.
    A bar's sources are the speed's grants (`StatBonusRepo`) whose term its own branch reads
    (`Formulas.terms` with the bar bound): a bonus the game adds to that branch is a source.
    """

    place = Place("The Caverns", "Fountain")
    upgrades: FountainUpgradeRepo
    stats: StatBonusRepo

    def build(self) -> None:
        rule = self.rule(FOUNTAIN_RULES, "FountainBar_DoWeHave")
        if rule is None:
            return
        speed = self.stats.by_key.get(SPEED)
        grants = [] if speed is None else speed.grants
        bar, before = 0, None
        while (terms := code_terms(function_body(rule.statements, rule.expression), (("t", float(bar)),))) != before:
            adds = [term.args[1:] for term in terms if (term.name, *term.args[:1]) == UPGRADE_TOTAL]
            upgrade = ":".join(f"{one}" for one in adds[0]) if adds else None
            if upgrade is not None and upgrade in self.upgrades.by_key:
                read = {f"{term}" for term in self.stats.formulas.terms(SPEED, (("t", float(bar)),))}
                self.add(f"{bar}", FountainBar(bar=bar, upgrade=upgrade, sources=[one for one in grants if one.term in read]))
            bar, before = bar + 1, terms


class FountainBarNeedsRepo(ValuedRepo):
    """`FountainBar_REQ(bar)`: what a bar needs to fill."""

    place = Place("The Caverns", "Fountain")
    declared = Rule(FOUNTAIN_RULES, "FountainBar_REQ", over=FountainBarRepo, terms=(("t", "bar"),), mode=Mode.VALUED)


class FountainBarSpeedRepo(ValuedRepo):
    """`FountainBar_Speed(bar)`: what a bar fills by each second, on a fresh account."""

    place = Place("The Caverns", "Fountain")
    declared = Rule(FOUNTAIN_RULES, "FountainBar_Speed", over=FountainBarRepo, terms=(("t", "bar"),), mode=Mode.VALUED)


class FountainBarFillsRow(FountainBar):
    """A Fountain bar with what it needs to fill (`FountainBar_REQ`) and its fill per second on a fresh account
    (`FountainBar_Speed`): the screen adds the speed to the bar each second, a fifth each 200 ms."""

    needs: float | None = None
    per_second: float | None = None


class FountainBarFills(Combined[FountainBarFillsRow]):
    """Each upgrade-added Fountain bar with what it needs and fills by."""

    primary = FountainBarRepo
    place = Place("The Caverns", "Fountain", plumbing=True)
    joins = (Join(FountainBarNeedsRepo, drop=RULE_NAMED, rename={"value": "needs"}),
             Join(FountainBarSpeedRepo, drop=RULE_NAMED, rename={"value": "per_second"}))
