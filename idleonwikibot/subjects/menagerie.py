"""``Module:Menagerie/data.json``: the Luminous Menagerie's missions, unlocks, boosts and ranks.

The screen has three columns, Missions, Unlocks and Boosts, and a table each
here, in the game's order:

- **missions** (``MenagerieMissionRepo``): each claim gives a Shell and raises
  the requirement by its step, so the text's ``{`` is ``base + step`` a claim,
  with a claims box. A digits mission (``$``) asks for a number of that many
  digits.
- **unlocks** (``MenagerieUnlockRepo``): one-time purchases, each with the
  rank it opens at, its Lumi cost and the text its ``?`` button shows.
- **boosts** (``MenagerieBoostRepo``): bonuses with levels and no most level;
  ``{`` is the bonus a level, ``}`` the bonus as a multiplier, and the cost
  lines run the game's cost rule at the typed level.
- **ranks** (``MenagerieRankRepo``): the Shells each rank takes, those spent
  reaching it, and what opens there, with a box computing the same at any rank.

A row's picture is its icon on the screen, by its place from 1. How the tables
look is ``Module:Menagerie``'s, the wiki's own since its first version.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world7.menagerie import (
    MenagerieBoost,
    MenagerieMission,
    MenagerieRank,
    MenagerieUnlock,
)
from idleonwikibot.repos.world7.menagerie_boost_repo import MenagerieBoostRepo
from idleonwikibot.repos.world7.menagerie_mission_repo import MenagerieMissionRepo
from idleonwikibot.repos.world7.menagerie_rank_repo import MenagerieRankRepo
from idleonwikibot.repos.world7.menagerie_unlock_repo import MenagerieUnlockRepo

#: Each list's pictures, by the row's place from 1.
MISSION_PICTURE = "Menagerie Mission {number}.png"
UNLOCK_PICTURE = "Menagerie Unlock {number}.png"
BOOST_PICTURE = "Menagerie Boost {number}.png"


class Menagerie(Subject):
    """The Luminous Menagerie's missions, unlocks, boosts and ranks. ``Module:Menagerie`` lays them out."""

    missions = Table(
        MenagerieMissionRepo, key="number", fields=("text", "requirement", "base", "step", "unit"),
        files={"picture_file": MISSION_PICTURE},
    )
    unlocks = Table(
        MenagerieUnlockRepo, key="number", fields=("text", "odds", "rank", "hover", "cost"),
        files={"picture_file": UNLOCK_PICTURE},
    )
    boosts = Table(
        MenagerieBoostRepo, key="number", fields=("text", "per_level", "rank", "cost_formula", "first_cost"),
        files={"picture_file": BOOST_PICTURE},
    )
    ranks = Table("rank_rows", key="rank", values="rank_values")

    def number(self, one: MenagerieMission | MenagerieUnlock | MenagerieBoost) -> int:
        """The row's place in the game's order, from 1: its slot, and its key."""
        return int(one.position) + 1

    def requirement(self, one: MenagerieMission) -> dict[str, Any]:
        """The requirement after ``claims`` claims: ``base + step × claims``."""
        return curve("add", per=float(one.step), base=float(one.base), counter="claim")

    def rank_rows(self) -> list[dict[str, Any]]:
        """Each rank, with the unlock and the boost that open at it."""
        unlocks = {int(one.rank): one for one in self.source.repo(MenagerieUnlockRepo).as_list}
        boosts = {int(one.rank): one for one in self.source.repo(MenagerieBoostRepo).as_list}
        rows = []
        for one in self.source.repo(MenagerieRankRepo).as_list:
            rank: MenagerieRank = one
            unlock, boost = unlocks.get(int(rank.rank)), boosts.get(int(rank.rank))
            rows.append({
                "rank": rank.rank, "shells": rank.shells, "total_shells": rank.total_shells,
                "unlock_text": None if unlock is None else unlock.text,
                "unlock_odds": None if unlock is None else unlock.odds,
                "boost_text": None if boost is None else boost.text,
                "boost_per_level": None if boost is None else boost.per_level,
            })
        return rows

    def rank_values(self) -> dict[str, str]:
        """The rank box's outputs, by the names the module reads: the game's rules as formulas of the rank."""
        repo: MenagerieRankRepo = self.source.repo(MenagerieRankRepo)
        return {label.lower().replace(" ", "_"): formula for label, formula in repo.calculator()}
