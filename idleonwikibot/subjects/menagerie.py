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

import ast
from typing import Any

from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world7.menagerie import (
    MenagerieBoost,
    MenagerieJellyPanel,
    MenagerieMission,
    MenagerieRank,
    MenagerieUnlock,
)
from idleonwikibot.repos.world7.menagerie_boost_repo import MenagerieBoostRepo
from idleonwikibot.repos.world7.menagerie_jelly_repo import (
    MenagerieJellyPanelRepo,
    MenagerieJellyRepo,
)
from idleonwikibot.repos.world7.menagerie_mission_repo import MenagerieMissionRepo
from idleonwikibot.repos.world7.menagerie_rank_repo import MenagerieRankRepo
from idleonwikibot.repos.world7.menagerie_unlock_repo import MenagerieUnlockRepo

#: Each list's pictures, by the row's place from 1.
MISSION_PICTURE = "Menagerie Mission {number}.png"
UNLOCK_PICTURE = "Menagerie Unlock {number}.png"
BOOST_PICTURE = "Menagerie Boost {number}.png"


#: What the rank box's formulas count, as a reader reads it.
COUNTER = "Rank"
#: The calculator's operators, as the wiki's formulas write them (the game's own
#: code: ``floor``, ``min``, ``*``, ``/``), and how tightly each binds.
OPERATORS: dict[type[ast.operator], tuple[str, int]] = {
    ast.Add: ("+", 1), ast.Sub: ("-", 1), ast.Mult: ("*", 2), ast.Div: ("/", 2),
}


def notation(formula: str, named: dict[str, str] | None = None) -> str:
    """A formula in the calculator's language written as the wiki writes formulas: ``floor(Rank / 3)``.

    The counter ``L`` is ``Rank``; ``jsround`` of these whole-number sums is left out;
    a division by 1 is the number itself; ``sumlevels(0, L, f)`` is the sum of
    ``f`` over every rank below, ``f`` named by ``named`` where it is another output.
    """
    known = {ast.unparse(ast.parse(key, mode="eval").body): name for key, name in (named or {}).items()}
    return _written(ast.parse(formula, mode="eval").body, 0, known)


def _written(node: ast.expr, binding: int, named: dict[str, str] | None = None) -> str:
    named = named or {}
    if isinstance(node, ast.Name):
        return COUNTER if node.id == "L" else node.id
    if isinstance(node, ast.Constant):
        return f"{node.value:g}" if isinstance(node.value, float) else str(node.value)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        name, args = node.func.id, node.args
        if name == "floor":
            inner = _written(args[0], 0, named)
            return inner if inner == COUNTER else f"floor({inner})"
        if name == "jsround":
            return _written(args[0], binding, named)
        if name == "sumlevels":
            summed = named.get(ast.unparse(args[2]), _written(args[2], 0, named))
            return f"{summed}, summed over Ranks {_written(args[0], 0, named)} to {COUNTER} - 1"
        return f"{name}({', '.join(_written(one, 0, named) for one in args)})"
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        if isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant) and node.right.value == 1:
            return _written(node.left, binding, named)
        sign, strength = OPERATORS[type(node.op)]
        # A sum or product reads the same however it is grouped; a difference or quotient does not.
        grouped = isinstance(node.op, ast.Add | ast.Mult) and type(node.right) is ast.BinOp and type(node.right.op) is type(node.op)
        text = f"{_written(node.left, strength, named)} {sign} {_written(node.right, strength if grouped else strength + 1, named)}"
        return f"({text})" if strength < binding else text
    raise ValueError(f"the rank box cannot write {ast.unparse(node)}")


class Menagerie(Subject):
    """The Luminous Menagerie's missions, unlocks, boosts and ranks. ``Module:Menagerie`` lays them out."""

    missions = Table(
        MenagerieMissionRepo, key="number", fields=("text", "requirement"),
        files={"picture_file": MISSION_PICTURE},
    )
    unlocks = Table(
        MenagerieUnlockRepo, key="number", fields=("text", "odds", "rank", "hover", "cost"),
        files={"picture_file": UNLOCK_PICTURE}, values="unlock_values",
    )
    boosts = Table(
        MenagerieBoostRepo, key="number", fields=("text", "per_level", "rank", "cost_formula", "first_cost"),
        files={"picture_file": BOOST_PICTURE},
    )
    ranks = Table("rank_rows", key="rank", values="rank_values")
    jellies = Table(
        MenagerieJellyRepo, key="colour",
        fields=("words", "unlock", "rank", "box_label", "box_outputs",
                "reread_divisor", "reread_spread", "reread_most", "reread_power", "reread_tries"),
        files={"picture_file": "Menagerie {colour} Jellyfish.png"},
    )
    jelly_panels = Table(
        MenagerieJellyPanelRepo, key="name", filters=("jelly",),
        fields=("jelly", "text", "bonus", "cost_formula", "first_cost", "cost_format", "cost_after"),
    )

    def number(self, one: MenagerieMission | MenagerieUnlock | MenagerieBoost) -> int:
        """The row's place in the game's order, from 1: its slot, and its key."""
        return int(one.position) + 1

    def requirement(self, one: MenagerieMission) -> dict[str, Any]:
        """The requirement after ``claims`` claims: ``base + step × claims``."""
        return curve("add", per=float(one.step), base=float(one.base), counter="claim")

    def bonus(self, one: MenagerieJellyPanel) -> dict[str, Any] | None:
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
        formula = self.source.repo(MenagerieUnlockRepo).omega_chance_formula()
        if formula is None:
            return {}
        return {"omega_chance": formula, "omega_chance_note": formula.replace("L", "balls found")}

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
            out[f"{name}_note"] = notation(formula, named)
        return out
