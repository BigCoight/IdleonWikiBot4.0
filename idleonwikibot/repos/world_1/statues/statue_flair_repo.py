"""Statue Flairs: the marbles each tier of a normal statue's flair costs."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_6.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.facts.world_6.royal_statues.royal_statues import ROYAL_STATUES
from idleonwikibot.models.world_1.statues.statue_flair import StatueFlair, StatueFlairTier
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.statues.statue_repo import StatueRepo
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.repos.world_6.royal_armory.royal_outpost_repo import RoyalOutpostRepo

#: Where each statue's flair tier is kept, as the rules read it.
TIERS = "RoyalG"

#: How the rules ask for an Armory upgrade's bonus.
ARMORY_BONUS = "ArmoryUpgBonus"


#: The Menagerie unlock that adds a tier is owned: the tiers there are at the most the game gives.
OWNED: dict[str, Any] = {"MenagerieStuff(...)": lambda *_: 1}


class StatueFlairRepo(Repository[StatueFlair]):
    """One row per statue of `StatueRepo` with a flair marble, keyed by the statue's number.

    Every number is a rule run with the tier bound: ``SF_costo`` the price of
    the next tier, ``StatueEXPmulti`` (through ``SF_bonus``) the multiplier at a
    tier, ``SF_maxLV`` the tiers there are (one more with a Menagerie unlock,
    counted as owned). The marble is ``RGshard`` and the
    statue's :attr:`StatueData.flair_marble`, as the flair's purchase spends it.
    The unlocking upgrade is the one whose bonus ``SF_unlocked`` reads. A marble
    is obtainable where the drop's own expression of the map gives it on some
    outpost map of a reached world.

    A build whose statues carry no marble column holds no flairs.
    """
    place = Place("Statues")

    statues: StatueRepo
    armory: ArmoryUpgradeRepo
    outposts: RoyalOutpostRepo

    def build(self) -> None:
        rules = self.rules(ROYAL_GUARDIAN_RULES)
        screen = self.fact(ROYAL_STATUES)
        if rules is None or screen is None:
            return
        try:
            unlock = self._unlocked_by(rules["SF_unlocked"].run)
            most = int(rules["SF_maxLV"].run(0, 0, bindings=OWNED))
        except RuleRefused as error:
            self.refused("its rule", error)
            return
        bonus = rules["SF_bonus"]
        try:
            dropped = {
                whole(run_rule(str(screen.marble_drop), bindings={"CurrentMap": one.map_id}))
                for one in self.outposts.as_list
                if one.world_reached
            }
        except RuleRefused as error:
            self.refused("the marble drop", error)
            return
        for key, statue in self.statues.items():
            if statue.flair_marble is None:
                continue
            index = int(key)

            def bound(tier: int, index: int = index) -> dict[str, Any]:
                return {
                    TIERS: {22: {index: tier}},
                    f"{TIERS}(...)": lambda name, which, _: bonus.run(which, 0, bindings={TIERS: {22: {index: tier}}}),
                }

            try:
                tiers = [
                    StatueFlairTier(
                        tier=tier + 1,
                        cost=rules["SF_costo"].run(index, 0, bindings=bound(tier)),
                        exp_multi=rules["StatueEXPmulti"].run(index, 0, bindings=bound(tier + 1)),
                    )
                    for tier in range(most)
                ]
            except (RuleRefused, ValueError) as error:
                self.refused(f"statue {index}", error)
                continue
            self.add(key, StatueFlair(
                statue=index,
                marble=f"{screen.flair_prefix}{statue.flair_marble}",
                unlocked_by=unlock,
                obtainable=statue.flair_marble in dropped,
                tiers=tiers,
            ))

    def _unlocked_by(self, run: Callable[..., float]) -> str:
        """The Armory upgrade whose bonus the unlock rule reads, by name.

        Raises:
            RuleRefused: If the rule reads anything but one Armory bonus.
        """
        read: list[int] = []

        def bonus(name: str, which: float, _: float) -> float:
            if name != ARMORY_BONUS:
                raise RuleRefused(f"SF_unlocked reads RoyalG({name!r})")
            read.append(int(which))
            return 1.0

        run(0, 0, bindings={f"{TIERS}(...)": bonus})
        upgrades = list(self.armory.as_list)
        if len(read) != 1 or not 0 <= read[0] < len(upgrades):
            raise RuleRefused(f"SF_unlocked reads Armory upgrades {read}, not one there is")
        return str(upgrades[read[0]].name)
