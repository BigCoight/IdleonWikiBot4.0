"""``Module:PostOffice/data.json``: the Post Office's streaks, shipments and boxes.

`PostOfficeStreakRepo` holds the bonus boxes by streak; `PostOfficeBoxUpgradeRepo`
each shipment's three bonuses and their curves, with `PostOfficeBoxCapRepo`
their values at the most boxes the game allows; `PostOfficeOrderRepo` and
`PostOfficeRewardRepo` each box's orders and rewards, the rewards with the
game's own odds and the shipments that put them on offer.

**A reward's chance is one pick's with every reward on offer**, the figure
the page's table has always shown, now counted from the game's loop rather
than simulated.
"""

from __future__ import annotations

import json
import math
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world2.post_office_box_cap_repo import PostOfficeBoxCapRepo
from idleonwikibot.repos.world2.post_office_box_upgrade_repo import (
    PostOfficeBoxUpgradeRepo,
)
from idleonwikibot.repos.world2.post_office_order_repo import PostOfficeOrderRepo
from idleonwikibot.repos.world2.post_office_reward_repo import PostOfficeRewardRepo
from idleonwikibot.repos.world2.post_office_streak_repo import PostOfficeStreakRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ").strip()


def _fill(one: Any) -> dict[str, Any]:
    """A box bonus's curve over the boxes spent in its box: the repository's curve,
    counted from the boxes past the bonus's threshold (``investment_req``, which
    the game reads rounded up: 24.9 is 25)."""
    drawn = fitted_curve(one.bonus_curve) if one.bonus_curve is not None else None
    if drawn is None:
        return {}
    after = math.ceil(float(one.investment_req or 0))
    if after:
        drawn["offset"] = -after
    return {"fill": drawn}


def _boxes(source: Source) -> list[dict[str, Any]]:
    """Every shipment in the game's order, its bonuses' curves and values at its cap."""
    caps = source.repo(PostOfficeBoxCapRepo)
    rows = []
    for name, box in source.repo(PostOfficeBoxUpgradeRepo).items():
        cap = caps.by_key.get(name)
        rows.append({
            "name": said(box.name),
            "most": cap.most_boxes if cap else None,
            "bonuses": [
                {
                    "text": said(one.bonus),
                    "curve": one.scaling.func if one.scaling else None,
                    "x1": one.scaling.x1 if one.scaling else None,
                    "x2": one.scaling.x2 if one.scaling else None,
                    "after": one.investment_req,
                    "atMost": cap.at_most[at] if cap else None,
                    **_fill(one),
                }
                for at, one in enumerate(box.bonuses)
            ],
        })
    return rows


def _companies(source: Source) -> list[dict[str, Any]]:
    """Every company: what its orders ask for and what its rewards pay."""
    rewards = source.repo(PostOfficeRewardRepo)
    rows = []
    for name, box in source.repo(PostOfficeOrderRepo).items():
        rows.append({
            "name": name,
            "orders": [
                {"item": source.item_name(one.item), "base": one.base, "growth": one.increment}
                for one in box.orders
            ],
            "rewards": [
                {
                    "item": source.item_name(one.item),
                    "quantity": one.quantity,
                    "chance": one.chance,
                    "leastShipments": one.least_shipments,
                }
                for one in rewards.as_list
                if one.box == name
            ],
        })
    return rows


#: The bonus boxes an order gives at streak ``L``: the game's chain, the first of
#: its tests (a multiple of 100, of 50, of 20, of 5) the streak passes.
STREAK_FORMULA = check(
    "ifequal(L % 100, 0, 9, ifequal(L % 50, 0, 5, ifequal(L % 20, 0, 3, ifequal(L % 5, 0, 1, 0))))"
)


def post_office_data(source: Source, version: str) -> DataPage:
    """The Post Office's streaks, shipments and companies."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "streaks": [
            {"streak": one.streak, "boxes": one.bonus_boxes}
            for one in source.repo(PostOfficeStreakRepo).as_list
        ],
        "streakFormula": STREAK_FORMULA,
        "boxes": _boxes(source),
        "companies": _companies(source),
    }
    return DataPage(
        title="Module:PostOffice/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="PostOffice-data.json",
    )
