"""The Luminous Menagerie's ranks."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.models.world_7.luminous_menagerie.menagerie import MenagerieRank
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rules import (
    BOOSTS,
    MISSIONS,
    RANKS_SEARCHED,
    UNLOCKS,
    rank_formula,
    run,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)


class MenagerieRankRepo(Repository[MenagerieRank]):
    """Every rank from 0 to the first at which every unlock and boost is open
    and the Shells a rank stop changing, keyed by the rank.

    The Shells are ``MenagerieStuff("ShellEXPreq")``; the unlocks and boosts
    open are ``("UpgUnlocked", 1)`` and ``(.., 2)``, which count on past the
    last row, so they are capped at the rows there are. Past the last rank
    listed each rank takes its Shells.
    """

    place = Place("Luminous Menagerie")
    source = "derived"

    unlocks: MenagerieUnlockRepo
    boosts: MenagerieBoostRepo

    def build(self) -> None:
        rules = self.fact(MENAGERIE_RULES)
        most_unlocks, most_boosts = len(self.unlocks.by_key), len(self.boosts.by_key)
        if rules is None or not most_unlocks or not most_boosts:
            return

        def shells(rank: int) -> int:
            return int(run(rules, "ShellEXPreq", MISSIONS, rank=rank))

        def opened(kind: int, rank: int, most: int) -> int:
            return min(most, int(run(rules, "UpgUnlocked", kind, rank=rank)))

        try:
            last = (shells(RANKS_SEARCHED), most_unlocks, most_boosts)
            total = 0
            for rank in range(RANKS_SEARCHED):
                one = MenagerieRank(rank=rank, shells=shells(rank), total_shells=total,
                                    unlocks=opened(UNLOCKS, rank, most_unlocks),
                                    boosts=opened(BOOSTS, rank, most_boosts))
                self.add(str(rank), one)
                total += one.shells
                if (one.shells, one.unlocks, one.boosts) == last:
                    return
        except RuleRefused as error:
            self.refused("Menagerie ranks", error)

    def calculator(self) -> tuple[tuple[str, str], ...]:
        """A rank's numbers as formulas of the rank ``L``, from the game's rules: the
        Shells the next rank takes, the Shells spent reaching it, and the unlocks
        and boosts open, capped at the rows there are. None where the build has no rules."""
        rules = self.fact(MENAGERIE_RULES)
        if rules is None or not self.by_key:
            return ()
        shells = rank_formula(rules, "ShellEXPreq", MISSIONS)
        return (
            ("Shells for the next rank", shells),
            ("Shells spent reaching it", f"sumlevels(0, L, {shells})"),
            ("Unlocks open", f"min({len(self.unlocks.by_key)}, {rank_formula(rules, 'UpgUnlocked', UNLOCKS)})"),
            ("Boosts open", f"min({len(self.boosts.by_key)}, {rank_formula(rules, 'UpgUnlocked', BOOSTS)})"),
        )
