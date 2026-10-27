"""``Module:BigFish/data.json``: the Big Fish's shop in Doodle Reef, "Advice 4 $".

`BigFishBonusRepo` holds each piece of advice: its name and the game's text, its
bonus mark ``{`` or ``}`` as the game writes it, the bonus it approaches, and its
curve (`BigFishBonus.bonus_curve`, the game's ``Spelunk("BigFishBonuses")``,
``level / (HALF + level) * max``); ``}`` marks a multiplier, which the game
applies as ``1 + bonus / 100``.

The table draws each piece's name and the game's text, its marks filled from
its curve with a level box.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world_7.big_fish.big_fish_bonus import BigFishBonus
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.big_fish.big_fish_bonus_repo import BigFishBonusRepo

#: The level at which a piece of advice gives half its max, as its repository row holds it.
HALF = BigFishBonus.HALF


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

    place = Place("Big Fish")

    # A piece of advice gives max × level ÷ (half + level): { is that bonus, } a
    # multiplier the game applies as 1 + bonus ÷ 100. Its curve fills them per
    # level; without one, the curve is written out.
    advice = Table("advice_rows", key="name", notes=False)

    def advice_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _advice(self.source):
            curve = one.get("curve")
            half, most = figure(HALF, 14), float(one["max"])
            out.append({
                "name": one["name"], "text": one["text"], "fill": "curve" if curve else "text", "curve": curve,
                "bonus_text": None if curve else f"{{{figure(most, 14)} × level ÷ ({half} + level)}}",
                "multi_text": None if curve else f"{{1 + {figure(most / 100, 14)} × level ÷ ({half} + level)}}",
            })
        return out
