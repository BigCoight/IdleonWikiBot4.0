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

from typing import Any, Self

from idleonwikibot.core.wiki.cost_formula import notation
from idleonwikibot.core.wiki.curves import PerLevel, curve, power_of_ten
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.table import AtLevel
from idleonwikibot.models.world_7.luminous_menagerie.menagerie import (
    MenagerieBoost,
    MenagerieJellyPanel,
    MenagerieMission,
    MenagerieRank,
    MenagerieUnlock,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_jelly_repo import (
    MenagerieJellyPanelRepo,
    MenagerieJellyRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_mission_repo import (
    MenagerieMissionRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rank_repo import (
    MenagerieRankRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)

#: Each list's pictures, by the row's place from 1.
MISSION_PICTURE = "Menagerie Mission {slot}.png"
UNLOCK_PICTURE = "Menagerie Unlock {number}.png"
BOOST_PICTURE = "Menagerie Boost {number}.png"


#: The word a mission's unit names Gaming bits by ("Gaming Bits owned").
BITS = "Bits"
#: What the rank box's formulas count, as a reader reads it.
COUNTER = "Rank"
class MissionRow(Shown[MenagerieMission]):
    """A mission as its table draws it: its place from 1, its requirement after ``claims`` claims
    (``base + step × claims``), and where that is counted in digits (its text's ``$``) of Gaming bits,
    the amount itself, ``10^(base + step × claims)``, which the bits display writes."""

    #: The key: the mission's place, which the subject's ``number`` gives the other tables.
    slot: int
    number: int
    text: str
    requirement: PerLevel
    bits_requirement: PerLevel | None = None

    @classmethod
    def of(cls, one: MenagerieMission, source: Source, **given: object) -> Self:
        step, base = float(one.step), float(one.base)
        requirement = curve("add", per=step, base=base, counter="claim")
        if "$" not in one.text or BITS not in one.unit.split():
            return cls(slot=one.position + 1, number=one.position + 1, text=one.text, requirement=requirement)
        return cls(slot=one.position + 1, number=one.position + 1, text=one.text, requirement=requirement,
                   bits_requirement=power_of_ten(step, base, "claim"))


class Menagerie(Subject):
    """The Luminous Menagerie's missions, unlocks, boosts and ranks. ``Module:Menagerie`` lays them out."""

    place = Place("Luminous Menagerie")

    missions = Table(
        MenagerieMissionRepo, key="slot", row=MissionRow,
        files={"picture_file": MISSION_PICTURE},
    )
    unlocks = Table(
        MenagerieUnlockRepo, key="number", fields=("text", "odds", "rank", "hover", "cost"),
        files={"picture_file": UNLOCK_PICTURE}, values="unlock_values",
    )
    boosts = Table(
        MenagerieBoostRepo, key="number", caps=(MenagerieBoostRepo, "position"), fields=("text", "per_level", "rank", "cost_formula", "first_cost"),
        files={"picture_file": BOOST_PICTURE},
    )
    # The rank calculator, inside the table's box: until a rank is typed each line shows
    # its formula in words.
    ranks = Table(
        "rank_rows", key="rank", values="rank_values",
        at_level=AtLevel(
            "menagerieRank", "Rank", "rank_outputs", least=0, inside=True, word=COUNTER,
            intro="Type your Menagerie Rank. The lines below change to what they are at that rank.",
            hint="Until a rank is typed, each line shows the game's formula.",
        ),
    )
    jellies = Table(
        MenagerieJellyRepo, key="colour",
        fields=("words", "unlock", "rank", "box_label", "box_outputs",
                "reread_divisor", "reread_spread", "reread_most", "reread_power", "reread_tries"),
        files={"picture_file": "Menagerie {colour} Jellyfish.png"},
    )
    jelly_panels = Table(
        MenagerieJellyPanelRepo, key="name", filters=("jelly",),
        fields=("jelly", "text", "bonus", "max_level", "cost_formula", "first_cost", "cost_format", "cost_after"),
    )

    def number(self, one: MenagerieMission | MenagerieUnlock | MenagerieBoost) -> int:
        """The row's place in the game's order, from 1: its slot, and its key."""
        return int(one.position) + 1

    def bonus(self, one: MenagerieJellyPanel) -> PerLevel | None:
        """A jellyfish panel's bonus a level, from where it starts: its text's ``{`` and ``}``."""
        if one.per_level is None:
            return None
        return curve("add", per=float(one.per_level), base=float(one.base or 0))

    def cost_format(self, one: MenagerieJellyPanel) -> str | None:
        """How a panel's cost is written: in coins, or as the game writes a number."""
        if one.cost_formula is None:
            return None
        return "coins" if one.cost_unit == "coins" else "game"

    def cost_after(self, one: MenagerieJellyPanel) -> str | None:
        """What a panel's cost is written after, where it is not in coins: " Obol Fragments"."""
        return None if one.cost_unit in (None, "coins") else one.cost_unit

    def unlock_values(self) -> dict[str, Any]:
        """The Omega Arcade Ball unlock's calculator: the chance a mob drops a ball as a formula of
        the balls found ``L`` (the game's rule, before Drop Rarity), and the same written for a reader."""
        unlocks = self.source.repo(MenagerieUnlockRepo)
        formula = unlocks.omega_chance_formula()
        omega = {} if formula is None else {"omega_chance": formula, "omega_chance_note": formula.replace("L", "balls found")}
        return {**omega, "obol_stats": unlocks.multiplied_obol_stats(),
                "obol_bonuses_unmultiplied": unlocks.unmultiplied_obol_bonuses()}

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

    def rank_outputs(self) -> tuple[tuple[str, str], ...]:
        """The rank box's lines: each the game's rule as a formula of the rank."""
        repo: MenagerieRankRepo = self.source.repo(MenagerieRankRepo)
        return repo.calculator()

    def rank_values(self) -> dict[str, str]:
        """The rank box's outputs, by the names the module reads: each the game's rule as a
        formula of the rank (``<name>``), and the same written for a reader (``<name>_note``),
        which the box shows until a rank is typed."""
        repo: MenagerieRankRepo = self.source.repo(MenagerieRankRepo)
        outputs = repo.calculator()
        named = {formula: f"the {label}" for label, formula in outputs}
        out: dict[str, str] = {}
        for label, formula in outputs:
            name = label.lower().replace(" ", "_")
            out[name] = formula
            out[f"{name}_note"] = notation(formula, named, COUNTER)
        return out
