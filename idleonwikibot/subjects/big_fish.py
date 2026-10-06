"""``Module:BigFish/data.json``: the Big Fish's shop in Doodle Reef, "Advice 4 $".

`BigFishBonusRepo` holds each piece of advice: its name and the game's text, its
bonus mark ``{`` or ``}`` as the game writes it, the bonus it approaches, and its
curve (`BigFishBonus.bonus_curve`, the game's ``Spelunk("BigFishBonuses")``,
``level / (HALF + level) * max``); ``}`` marks a multiplier, which the game
applies as ``1 + bonus / 100``.

The table draws each piece's name and the game's text, its marks filled from
its curve with a level box. The keys the unconverted ``Module:BigFish`` reads
(half, advice) are published beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world7.big_fish_bonus import BigFishBonus
from idleonwikibot.repos.world7.big_fish_bonus_repo import BigFishBonusRepo

#: The level at which a piece of advice gives half its max, as its repository row holds it.
HALF = BigFishBonus.HALF


def _plain(value: float) -> str:
    """A number as the written-out curve has it: whole where it is whole."""
    return f"{int(value)}" if value == int(value) else f"{value:.14g}"


def _advice(source: Source) -> list[dict[str, Any]]:
    return [
        {"name": str(one.name).replace("_", " "), "text": str(one.description).replace("_", " "),
         "max": one.max_bonus,
         **({"curve": drawn} if one.bonus_curve is not None
            and (drawn := fitted_curve(one.bonus_curve)) is not None else {})}
        for one in source.repo(BigFishBonusRepo).as_list
    ]


class BigFish(Subject):
    """Each piece of advice the Big Fish sells, in the game's order."""

    # A piece of advice gives max × level ÷ (half + level): { is that bonus, } a
    # multiplier the game applies as 1 + bonus ÷ 100. Its curve fills them per
    # level; without one, the curve is written out.
    advice = Table(
        "advice_rows", key="name", caption="Advice 4 $", notes=False,
        columns=[
            col.plain("Name", "name"),
            col.text("Info", "text", id="info", fill={
                "{": col.choose(by=Field("fill"), kinds={
                    "curve": col.per_level(field="curve", bold=True),
                    "text": col.plain(field="bonus_text", bold=True),
                }),
                "}": col.choose(by=Field("fill"), kinds={
                    "curve": col.per_level(field="curve", form="multi", bold=True),
                    "text": col.plain(field="multi_text", bold=True),
                }),
            }),
        ],
    )

    def advice_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _advice(self.source):
            curve = one.get("curve")
            half, most = _plain(HALF), float(one["max"])
            out.append({
                "name": one["name"], "text": one["text"], "fill": "curve" if curve else "text", "curve": curve,
                "bonus_text": None if curve else f"{{{_plain(most)} × level ÷ ({half} + level)}}",
                "multi_text": None if curve else f"{{1 + {_plain(most / 100)} × level ÷ ({half} + level)}}",
            })
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:BigFish`` reads until its table is drawn from ``_tables``."""
        return {"half": HALF, "advice": _advice(self.source)}
