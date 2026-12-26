"""Every place the game's code holds bonuses back, with the game rows it counts there."""

from __future__ import annotations

from idleonwikibot.core.bonuses.caps import CappedExpression, Read
from idleonwikibot.core.bonuses.resolve import Resolver
from idleonwikibot.core.logic.canonical import canonical, text
from idleonwikibot.core.logic.run_rule import RuleRefused, parsed_expression
from idleonwikibot.models.plumbing.bonus_index.bonus_cap import (
    BonusCap,
    CapHolds,
    CappedBonus,
)
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant
from idleonwikibot.models.plumbing.rules.bonus_caps import CappedCode
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.rules.bonus_caps_facts import BonusCapsFacts


class BonusCapRepo(Repository[BonusCap]):
    """Each capped expression of the ``bonus_caps`` fact that holds back a game row's bonus, by its code.

    The rows an expression reads are found as a stat's are (:mod:`core.bonuses.resolve`), and how much
    of each counts by running it (:mod:`core.bonuses.caps`). An expression that reads no row, or that
    its bound only keeps off a floor, is no cap and has no row here. One that cannot be run is a problem.
    """

    place = Place("Bonus Index")
    source = "derived"

    stats: StatBonusRepo
    capped: BonusCapsFacts

    def build(self) -> None:
        found, resolver = self.capped.row(), self.stats.reads_rows
        if found is None or resolver is None:
            return
        for one in found.caps:
            try:
                cap = self._cap(one, resolver)
            except RuleRefused as error:
                self.refused(f"{one.bound}({one.cap}, {one.rule.expression[:80]})", error)
                continue
            if cap is not None and cap.render() not in self.by_key:
                self.add(cap.render(), cap)

    def _cap(self, one: CappedCode, resolver: Resolver) -> BonusCap | None:
        """The cap with its bonuses; None where it reads no row or holds none back."""
        raised = None if one.raised is None else CappedExpression(
            one.raised.expression, tuple(one.raised.inputs), one.bound, 0)
        at = one.cap if raised is None else raised.value({})
        if at is None:
            return None
        code = CappedExpression(one.rule.expression, tuple(one.rule.inputs), one.bound, at)
        rows = {read: _rows(read, resolver) for read in code.reads}
        named = [read for read in code.reads if rows[read]]
        if not named:
            return None
        counted = {read: code.counted(read) for read in named}
        alone = len(code.reads) == 1
        multiplies = [read for read in named if counted[read] is None and not alone]
        counted |= {read: code.counted(read, others=1) for read in multiplies}
        if all(most is None for most in counted.values()):
            return None
        return BonusCap(
            bound=one.bound, cap=at, code=text(canonical(parsed_expression(one.rule.expression)[1])),
            holds=CapHolds.One if alone else CapHolds.Sum if _summed(code) else CapHolds.Product,
            bonuses=[CappedBonus(grant=grant, counted=counted[read]) for read in named for grant in rows[read]],
            raised_by=[] if raised is None else [CappedBonus(grant=grant, counted=raised.reaches_most(read))
                                                 for read in raised.reads for grant in _rows(read, resolver)],
            raised_to=None if raised is None else raised.most,
            others=[str(read.term) for read in code.reads if not rows[read]],
        )


def _rows(read: Read, resolver: Resolver) -> list[StatBonusGrant]:
    """The game rows ``read`` reads, as a stat's grants name them."""
    if resolver.is_working(read.term):
        return []
    return [resolver.grant(read.term, row, percent=False) for row in resolver.rows(read.term)[1]]


def _summed(code: CappedExpression) -> bool:
    """Whether every value the expression reads is added to the others."""
    first, *rest = code.reads
    return all(code.adds(first, other) for other in rest)
