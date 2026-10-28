"""Refinery salt ranks, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_3.construction.refinery_rules import REFINERY_RULES
from idleonwikibot.models.world_3.construction.refinery_salt_rank import RefinerySaltRank
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

CAP, COST, POWER = "PowerCAP", "CostsMulti", "PowerPerCycle"

#: The list the cap reads, and its entry.
LISTS, CAPS = "RANDOlist", 18

#: The merit's name as the cost rule matches it in ``DummyText2``: the salt
#: being priced, ``SaltySpitoon_<salt>``, against the salts the merit covers,
#: ``Tasks[2][2][6]``.
MERIT_SALT = "SaltySpitoon_0"


class RefinerySaltRankRepo(Repository[RefinerySaltRank]):
    """One row per rank the power cap list reaches, keyed by the rank.

    ``PowerCAP`` reads ``RANDOlist[18][min(rank, length - 2)]``, so the ranks
    run to ``length - 2``; every rank past it holds that cap.
    """

    sections = (LISTS,)
    place = Place("Construction")

    def build(self) -> None:
        rules = self.rules(REFINERY_RULES)
        if rules is None:
            return
        lists = self.section(LISTS)
        if len(lists) <= CAPS:
            self.version.problem(f"{LISTS} has no entry {CAPS}, which the power cap reads")
            return
        custom = {"h": {LISTS: lists}}
        plain: dict[str, Any] = {"CustomLists": custom, "DummyText2": "", "Tasks": _merits(0)}
        merit: dict[str, Any] = {**plain, "DummyText2": MERIT_SALT, "Tasks": _merits(1)}
        for rank in range(1, len(lists[CAPS]) - 1):
            try:
                row = RefinerySaltRank(
                    rank=rank,
                    cost_multiplier=rules[COST].run(rank, bindings=plain),
                    cost_multiplier_with_merit=rules[COST].run(rank, bindings=merit),
                    power_per_cycle=rules[POWER].run(rank, bindings={"Companions(35)": 0}),
                    power_cap=rules[CAP].run(rank, bindings=plain),
                )
            except RuleRefused as error:
                self.refused(f"{REFINERY_RULES.name}", error)
                return
            self.add(str(rank), row)


def _merits(salts: int) -> list[Any]:
    """``Tasks`` with ``Tasks[2][2][6]``, the salts the merit covers, at ``salts``."""
    return [[], [], [[], [], [0, 0, 0, 0, 0, 0, salts]]]
