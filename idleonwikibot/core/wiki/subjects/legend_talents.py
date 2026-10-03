"""``Module:LegendTalents/data.json``: the Legend Talents.

`LegendTalentRepo` holds the forty talents, listed here in the order the Legend
Talents screen shows them: name, the most levels, the bonus per level its
text's `{` stands for (``curve``), and the game's text, marks and all; its
``$`` as the screen fills it (`LegendTalentFillRepo`): ``dollarCurve`` from
the talent's level, ``dollarReadsSave`` from the player.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    curve,
    fitted_curve,
)
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.legend_talent_fill import LegendTalentFill
from idleonwikibot.repos.world7.legend_talent_fill_repo import LegendTalentFillRepo
from idleonwikibot.repos.world7.legend_talent_repo import LegendTalentRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _dollar(fill: LegendTalentFill | None) -> dict[str, Any]:
    """A talent's ``$`` as its row publishes it."""
    if fill is None:
        return {}
    drawn = fitted_curve(fill.curve)
    return {"dollarCurve": drawn} if drawn is not None else {"dollarReadsSave": True}


def legend_talents_data(source: Source, version: str) -> DataPage:
    """The Legend Talents."""
    talents = source.repo(LegendTalentRepo)
    fills = {int(one.index): one for one in source.repo(LegendTalentFillRepo).as_list}
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        # In the screen's order (Spelunky[26]); index is the talent's place in the game's list.
        "talents": sorted(
            (
                {"index": index, "position": one.position, "name": said(one.name), "maxLevel": one.max_level,
                 "perLevel": one.bonus_value, "text": said(one.description),
                 **({"curve": curve("add", per=float(one.bonus_value))} if one.bonus_value is not None else {}),
                 **_dollar(fills.get(index))}
                for index, one in enumerate(talents.as_list)
                if talents.by_key.get(str(one.name)) is one
            ),
            key=lambda row: (row["position"] is None, row["position"] or 0),
        ),
    }
    return DataPage(
        title="Module:LegendTalents/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="LegendTalents-data.json",
    )
