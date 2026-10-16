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

A row's picture is its icon on the screen, by its place from 1.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.table import AtLevel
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
PICTURES = {"mission": "Menagerie Mission {}.png", "unlock": "Menagerie Unlock {}.png", "boost": "Menagerie Boost {}.png"}
#: The Lumi a price is in.
LUMI = " Lumi"


def picture(kind: str) -> Any:
    """The rule naming a ``kind`` row's picture."""
    return lambda one: PICTURES[kind].format(one.position + 1)


def boost_fills() -> dict[str, Any]:
    """A boost's marks: ``{`` the bonus a level, ``}`` the same as a multiplier."""
    return {"{": col.per_level(field="per_level"), "}": col.per_level(field="per_level", form="multi")}


class Menagerie(Subject):
    """The Luminous Menagerie's missions, unlocks, boosts and ranks."""

    missions = Table(
        MenagerieMissionRepo, key="number", caption="Missions", form="table",
        columns=[
            col.amount("Slot", "number"),
            col.picture("Icon", file=picture("mission"), size=40, id="picture"),
            col.text("Mission", "text", fill={
                "{": col.per_level(field="requirement"),
                "$": col.per_level(field="requirement", before="10<sup>", after="</sup>"),
            }),
            col.amount("Requirement", "base", under=[col.plain(field="unit", small=True)]),
            col.amount("Increase per Claim", "step"),
        ],
    )
    unlocks = Table(
        MenagerieUnlockRepo, key="number", caption="Unlocks", title="text",
        columns=[
            col.picture("Icon", file=picture("unlock"), size=56, id="picture"),
            col.text("Unlock", "text", fill={"$": col.number(field="odds", commas=True)}),
            col.amount("Lumi Rank", "rank"),
            col.text("Details", "hover", empty=""),
            col.number("Cost", "cost", commas=True, after=LUMI),
        ],
    )
    boosts = Table(
        MenagerieBoostRepo, key="number", caption="Boosts", title="text",
        columns=[
            col.picture("Icon", file=picture("boost"), size=56, id="picture"),
            col.text("Boost", "text", fill=boost_fills()),
            col.amount("Lumi Rank", "rank"),
            col.costs("Cost", formula="cost_formula", format="full", unit=LUMI,
                      today=col.number(field="first_cost", commas=True, after=LUMI)),
        ],
    )
    ranks = Table(
        "rank_rows", key="rank", caption="Menagerie Rank", form="table", level=False,
        at_level=AtLevel("menagerieRank", "Rank", "rank_calculator", least=0),
        columns=[
            col.amount("Rank", "rank"),
            col.amount("Shells to Next Rank", "shells"),
            col.amount("Shells Spent", "total_shells"),
            col.text("Unlock Opened", "unlock_text", empty="", fill={"$": col.number(field="unlock_odds", commas=True)}),
            col.text("Boost Opened", "boost_text", empty="", fill={
                "{": col.per_level(field="boost_per_level"), "}": col.per_level(field="boost_per_level", form="multi"),
            }),
        ],
    )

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

    def rank_calculator(self) -> tuple[tuple[str, str], ...]:
        """The rank box's outputs: the game's rules as formulas of the rank."""
        repo: MenagerieRankRepo = self.source.repo(MenagerieRankRepo)
        return repo.calculator()
