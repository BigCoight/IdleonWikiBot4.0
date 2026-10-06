"""``Module:Divinity/data.json``: Divinity's offering costs, meditation styles and gods.

- **Offerings** (`DivinityOfferingCostRepo`): per divines pleased, each
  offering's odds and its cost, from the game's ``OfferingCost``.
- **Styles** (`DivinityStyleRepo`): each style's name, the game's text and the
  Divinity level it opens at (``StyleLvReq``).
- **Gods** (`DivinityGodRepo`): each god in the game's order: what linking to it
  grants (the major bonus, and the passive with its curve by Divinity level and
  its maximum), and its blessing: the game's text, its curve by blessing level,
  its most level, what it is paid in, its next level's price at level ``L``
  (``costFormula``) and the price of every level to the most (``totalCost``).
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    fitted_curve,
)
from idleonwikibot.models.world5.divinity_god import DivinityGod
from idleonwikibot.repos.world5.divinity_god_repo import DivinityGodRepo
from idleonwikibot.repos.world5.divinity_offering_cost_repo import (
    DivinityOfferingCostRepo,
)
from idleonwikibot.repos.world5.divinity_style_repo import DivinityStyleRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    return str(text or "").replace("_", " ")


def _god(one: DivinityGod) -> dict[str, Any]:
    """One god: what linking to it grants, and its blessing."""
    most = one.blessing_max_level
    out: dict[str, Any] = {
        "name": said(one.name),
        "major": said(one.granted_major),
        "passive": said(one.granted_passive),
        "passiveMax": one.granted_passive_max,
        "blessing": said(one.blessing_bonus),
        "costFormula": geometric(float(one.blessing_base_cost), float(one.blessing_increment)),
    }
    for key, found in (("passiveCurve", one.passive_curve), ("blessingCurve", one.blessing_curve)):
        drawn = fitted_curve(found) if found is not None else None
        if drawn is not None:
            out[key] = drawn
    if most is not None:
        out["blessingMax"] = most
        out["totalCost"] = sum(one.blessing_cost_at(level) for level in range(most))
    if one.blessing_currency is not None:
        out["currency"] = one.blessing_currency
    return out


def divinity_data(source: Source, version: str) -> DataPage:
    """The offering costs by divines pleased, and the meditation styles."""
    offerings = source.repo(DivinityOfferingCostRepo).as_list
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "odds": list(offerings[0].odds) if offerings else [],
        "offerings": [{"pleased": one.divines_pleased, "costs": list(one.costs)} for one in offerings],
        "styles": [
            {"name": str(one.name), "text": str(one.description).replace("_", " "), "level": one.level_required}
            for one in source.repo(DivinityStyleRepo).as_list
        ],
        "gods": [_god(one) for one in source.repo(DivinityGodRepo).as_list if isinstance(one, DivinityGod)],
    }
    return DataPage(
        title="Module:Divinity/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Divinity-data.json",
    )
