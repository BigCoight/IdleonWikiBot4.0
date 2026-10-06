"""``Module:Minigames/data.json``: the Hoops and Darts minigames' upgrades, and how Darts runs.

`MinigameUpgradeRepo` holds each minigame's upgrades in the game's order, as
its upgrade screen lists them: the game's text, marks and all. The screen fills
``{`` with the upgrade's level, and Darts' ``}`` with ``1 + level ÷ 100``.

Each upgrade's cost is a formula on ``L`` in the calculator gadget's language
(``costFormula``): the game's ``HoopsUpgCost`` and ``DartsUpgCost``, a whole
number of points that grows by one every so many levels. The names the wiki
gives the upgrades (DMG, COIN, ...) are not the game's and live on
``Data:Minigames Notes``.

Throwy Darts' play, from its code: ``wind``, the speeds and directions a wind
can have once a game has so many scoring hits (`DartsWindRepo`), at the counts
:data:`WIND_ROWS` names; ``rings``, each ring's points and the hits after which
it stops scoring (`DartsRingRepo`); ``streaks``, what bullseyes in a row pay
(`DartsStreakRepo`). The rings' colours are the wiki's words, on the notes page.

The wind table is introduced by how often the wind changes; the rings table is
followed by what bullseyes in a row pay. The keys the unconverted
``Module:Minigames`` reads (hoops, darts, dartsPlay) are published beside the
declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.darts_ring_repo import DartsRingRepo
from idleonwikibot.repos.misc.darts_streak_repo import DartsStreakRepo
from idleonwikibot.repos.misc.darts_wind_repo import DartsWindRepo
from idleonwikibot.repos.misc.minigame_upgrade_repo import MinigameUpgradeRepo

#: Each upgrade's price as ``HoopsUpgCost`` and ``DartsUpgCost`` write it: a
#: start and how many levels add one point, by minigame and upgrade; an upgrade
#: not named takes the minigame's ``None`` entry.
PRICES: dict[str, dict[int | None, tuple[float, float]]] = {
    "Hoops": {2: (3, 8), None: (1, 20)},
    "Darts": {1: (3, 0.25), 3: (5, 0.05), None: (2, 12)},
}


def cost_formula(minigame: str, index: int) -> str:
    """The cost of upgrade ``index``'s next level at level ``L``: ``floor(start + L ÷ per)``."""
    prices = PRICES[minigame]
    start, per = prices.get(index, prices[None])
    return check(f"floor({number(start)} + L / {number(per)})")


def _upgrades(source: Source, minigame: str) -> list[dict[str, Any]]:
    return [
        {"index": int(one.index), "text": str(one.text).replace("_", " "),
         "costFormula": cost_formula(minigame, int(one.index))}
        for _key, one in source.repo(MinigameUpgradeRepo).items()
        if one.minigame == minigame
    ]


#: The scoring hits the wind table shows: each change to 60, then wider steps
#: as the wind nears its limit.
WIND_ROWS = (*range(6, 61, 6), 90, 120, 180, 240, 300)


def _darts(source: Source) -> dict[str, Any]:
    wind = source.repo(DartsWindRepo).by_key
    rows = [wind[str(hits)] for hits in WIND_ROWS if str(hits) in wind]
    return {
        "wind": [
            {"hits": one.hits, "low": one.speed_low, "high": one.speed_high,
             "fromDegrees": one.direction_low, "toDegrees": one.direction_high}
            for one in rows
        ],
        "windEvery": rows[0].every if rows else None,
        "newWindChance": rows[0].new_wind_chance if rows else None,
        "rings": [
            {"ring": one.ring + 1, "points": one.points, "missesAfterHits": one.misses_after_hits}
            for one in source.repo(DartsRingRepo).as_list
        ],
        "streaks": [
            {"every": one.every, "lives": one.lives, "points": one.points,
             "items": [source.item_name(item) for item in one.items]}
            for one in source.repo(DartsStreakRepo).as_list
        ],
    }


def ordinal(n: int) -> str:
    """An ordinal: 1st, 2nd, 3rd, 9th, 26th."""
    suffix = "th" if 11 <= n % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def _figure(value: float) -> str:
    """A number as the prose writes it: whole where it is whole."""
    return f"{value:.10g}"


def _listed(items: list[str]) -> str:
    """``a``, ``a and b``, ``a, b and c``."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _upgrade_table(minigame: str) -> Table:
    # The screen fills { with the upgrade's level and } with 1 + level / 100,
    # both computed by the row's level box, with the next level's cost.
    return Table(
        "hoops_rows" if minigame == "Hoops" else "darts_rows", key="number",
        columns=[
            col.plain("Bonus", "number", id="name", before="Upgrade "),
            col.text("Effect", "text", id="effect", fill={
                "{": col.per_level(field="per_level"),
                "}": col.per_level(field="per_level", form="multi"),
            }, costs=col.costs(formula="cost_formula", unit=" points")),
        ],
    )


class Minigames(Subject):
    """The Hoops and Darts minigames' upgrades, and how Darts plays."""

    hoops = _upgrade_table("Hoops")
    darts = _upgrade_table("Darts")
    # The rings' colours are the wiki's: a note's name= on the notes page.
    rings = Table(
        "ring_rows", key="ring", caption="Darts Rings", form="table", footer="streak_lines", footer_form="lines",
        columns=[
            col.plain("Ring", "ring_name", id="name"),
            col.amount("Points", "points", before="+"),
            col.plain("Stops Scoring", "stops"),
        ],
    )
    wind = Table(
        "wind_rows", key="hits", caption="Darts Wind", form="table", notes=False, intro="wind_intro",
        columns=[
            col.amount("Scoring Hits", "hits"),
            col.amount("Wind Speed", "low", id="speed", then=[col.amount(field="high", before=" to ", after=" mph")]),
            # The code's angle, with the board straight ahead at 360 and downward
            # positive, as how far the wind blows up or down.
            col.amount("Direction", "from_off", id="direction", empty="straight", after=Field("from_way"), then=[
                col.choose(by=Field("to_kind"), before=" to ", kinds={
                    "angle": col.amount(field="to_off", after=Field("to_way")),
                    "straight": col.plain(field="to_kind"),
                }),
            ]),
        ],
    )

    def _upgrades(self, minigame: str) -> list[dict[str, Any]]:
        return [
            {"number": int(one.index) + 1, "text": str(one.text).replace("_", " "), "per_level": 1,
             "cost_formula": cost_formula(minigame, int(one.index))}
            for _key, one in self.source.repo(MinigameUpgradeRepo).items()
            if one.minigame == minigame
        ]

    def hoops_rows(self) -> list[dict[str, Any]]:
        return self._upgrades("Hoops")

    def darts_rows(self) -> list[dict[str, Any]]:
        return self._upgrades("Darts")

    def ring_rows(self) -> list[dict[str, Any]]:
        rings = _darts(self.source)["rings"]
        out = []
        for one in rings:
            where = " (outermost)" if one["ring"] == 1 else " (bullseye)" if one["ring"] == len(rings) else ""
            misses = one["missesAfterHits"]
            out.append({
                "ring": one["ring"], "ring_name": f"Ring {one['ring']}{where}", "points": one["points"],
                "stops": f"A miss after the {ordinal(int(misses))} scoring hit" if misses else "Never",
            })
        return out

    def streak_lines(self, _rows: object) -> str:
        """What a run of bullseyes pays, from the code: every streak count a reward
        divides is paid, so one run can pay two."""
        lines = []
        for one in _darts(self.source)["streaks"]:
            lives = float(one["lives"])
            paid = [f"+{_figure(lives)} {'life' if lives == 1 else 'lives'}", f"+{_figure(float(one['points']))} points"]
            paid += [f"the {{{{ItemDisplay|{item}}}}} trophy" for item in one["items"]]
            lines.append(f"* Every {ordinal(int(one['every']))} bullseye in a row: {_listed(paid)}.")
        return "\n".join(lines) + "\n* A run that is a multiple of more than one of these is paid each."

    def wind_rows(self) -> list[dict[str, Any]]:
        def heading(degrees: float) -> tuple[float | None, str]:
            off = degrees - 360
            return (None, "") if off == 0 else (abs(off), "° " + ("up" if off < 0 else "down"))

        out = []
        for one in _darts(self.source)["wind"]:
            from_off, from_way = heading(float(one["fromDegrees"]))
            to_off, to_way = heading(float(one["toDegrees"]))
            out.append({
                "hits": one["hits"], "low": one["low"], "high": one["high"],
                "from_off": from_off, "from_way": from_way, "to_off": to_off, "to_way": to_way,
                "to_kind": "angle" if to_off is not None else "straight",
            })
        return out

    def wind_intro(self, _rows: object) -> str:
        play = _darts(self.source)
        return (f"The wind changes after every {ordinal(int(play['windEvery']))} scoring hit. While it blows, a change "
                f"brings new wind {_figure(float(play['newWindChance']) * 100)}% of the time and calm otherwise; "
                "a calm always gives way to new wind.")

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Minigames`` reads until its tables are drawn from ``_tables``."""
        return {
            "hoops": _upgrades(self.source, "Hoops"),
            "darts": _upgrades(self.source, "Darts"),
            "dartsPlay": _darts(self.source),
        }
