"""``Module:Tome/data.json``: the tome's lines and the account level each unlocks at, and its bonuses.

The bonuses come in the Tome page's three groups:

- **pages** (`TomeRulesRepo`, `TomeBonusRepo`): each of ``Summoning("TomeBonus")``'s
  formula bonuses, with the text the Tome screen draws, its rule's numbers,
  what it needs (an account slot, an event-shop upgrade, named by the shop),
  and, for a multiplier, the bonus it sits beside;
- **bubbles** (`AlchemyBubbleRepo`): the bubbles whose value is a Tome bonus
  (by the rule's bonus keys), then every other bubble whose text counts Tome
  Completion Points, with its curve;
- **epilogue** (`TomeEpilogueBonusRepo`, `TomeRulesRepo`): each bonus, its most
  and the points it counts from, in the epilogue rule's shape.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    name_key,
)
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.event_shop_upgrade_repo import EventShopUpgradeRepo
from idleonwikibot.repos.misc.tome_bonus_repo import TomeBonusRepo
from idleonwikibot.repos.misc.tome_line_repo import TomeLineRepo
from idleonwikibot.repos.misc.tome_rules_repo import TomeRulesRepo
from idleonwikibot.repos.world2.alchemy_bubble_repo import AlchemyBubbleRepo
from idleonwikibot.repos.world7.tome_epilogue_bonus_repo import TomeEpilogueBonusRepo

#: What a bubble's text says when it grows with the Tome.
TOME_POINTS = "Tome Completion Points"


def tome_level(position: int) -> int:
    """The account level a tome line unlocks at, by its place in the list.

    The game's own `Summoning.TomeLvReq`, which reproduces every one of the
    118 levels the wiki lists by hand::

        40t + 5max(0, t-35) + 10max(0, t-60) + 10max(0, t-80) + 15max(0, t-100) + 350

    **Worth publishing rather than typing** because a line added in the middle
    moves the level of every line after it, which by hand is an edit to the
    whole table.

    Copied rather than read from the bundle, so a build that moves a breakpoint
    leaves this stale; `tests` holds the check against the extracted logic.
    """
    return (
        40 * position
        + 5 * max(0, position - 35)
        + 10 * max(0, position - 60)
        + 10 * max(0, position - 80)
        + 15 * max(0, position - 100)
        + 350
    )


def tome_rows(source: Source) -> list[dict[str, Any]]:
    """Every line the tome scores, in the order the interface lists them."""
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(TomeLineRepo).items():
        rows.append(
            {
                "name": str(key),
                "nameKey": name_key(str(key)),
                "position": one.ui_position,
                "unlockLevel": tome_level(int(one.ui_position)),
                "keyQuantity": one.key_quantity,
                "totalValue": one.total_value,
                "scaling": str(one.scaling),
                "scalingId": one.scaling_id,
            }
        )
    rows.sort(key=lambda row: row["position"])
    return rows


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def tome_bonuses(source: Source) -> dict[str, list[dict[str, Any]]]:
    """The Tome's bonuses, in its three groups."""
    rules = source.repo(TomeRulesRepo).by_key.get("tome")
    if rules is None:
        return {}
    texts = [str(one.bonus) for one in source.repo(TomeBonusRepo).as_list]
    upgrades = {one.index: str(one.name) for one in source.repo(EventShopUpgradeRepo).as_list}
    pages = []
    for one in rules.bonuses:
        if one.coefficient is None:
            continue
        base = one.beside if one.beside is not None else one.bonus
        pages.append({
            "bonus": one.bonus, "text": texts[base] if base < len(texts) else "", "beside": one.beside,
            "coefficient": one.coefficient, "from": one.from_points, "step": one.step, "power": one.power,
            "slot": one.slot, "upgrade": upgrades.get(one.upgrade) if one.upgrade is not None else None,
        })
    keys = [one.bubble for one in rules.bonuses if one.bubble]
    bubbles = source.repo(AlchemyBubbleRepo).as_list
    chosen = [b for key in keys for b in bubbles if b.bonus_key == key]
    chosen += [b for b in bubbles if b not in chosen and TOME_POINTS in said(b.description)]
    shown = [{
        "name": said(b.name), "cauldron": b.cauldron, "number": b.index + 1, "text": said(b.description),
        "curve": b.scaling.func if b.scaling else None,
        "x1": b.scaling.x1 if b.scaling else None, "x2": b.scaling.x2 if b.scaling else None,
    } for b in chosen]
    epilogue = [{
        "index": one.index, "text": str(one.bonus), "most": one.bonus_max, "from": one.tome_score_threshold,
        "step": rules.epilogue.step, "power": rules.epilogue.power, "half": rules.epilogue.half,
    } for one in source.repo(TomeEpilogueBonusRepo).as_list if str(one.bonus) != "filler"]
    return {"pages": pages, "bubbles": shown, "epilogue": epilogue}


def tome_data(source: Source, version: str) -> DataPage:
    """The tome's lines, one row each."""
    rows = tome_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "lines": len(rows),
        },
        "lines": rows,
        "bonuses": tome_bonuses(source),
    }
    return DataPage(
        title="Module:Tome/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Tome-data.json",
    )
