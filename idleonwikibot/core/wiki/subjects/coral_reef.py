"""``Module:CoralReef/data.json``: the Coral Reef, Coral Kid and Dancing Coral.

- **Fish** (`CoralReefFishRepo`, `MapNameRepo`): each reef fish, the POW it
  needs (a mantissa and a power of ten in the game) and the map its cage is on.
- **Coral Kid** (`CoralKidUpgradeRepo`, `CoralRulesFacts`): each upgrade's text,
  and from the game's code its cost, cost growth, bonus curve and unlock.
- **Dancing Coral** (`DancingCoralUpgradeRepo`, `CoralRulesFacts`): each coral's cost,
  bonus text, amount per level, the shrine it raises and by how many levels,
  and the shrine level its bonus counts from.
- **Corals** (`CoralReefUpgradeRepo`, `CoralReefFillFacts`): each reef coral's text,
  most levels, base cost and cost growth (a level costs ``base * growth^level``,
  ``ReefCost``), each mark's amount per level where the screen fills it so, and
  ``fills``: each mark as a curve of the coral's level, the coral's own share
  where another system adds to it.
  The game's placeholders (``Orange...``) are left out. Pillar Coral's levels
  unlock Sneaking upgrades (`SneakingUpgradeRepo`'s ``coral_level_required``);
  Anemone Coral's add the Tome Epilogue's bonuses in order (`TomeEpilogueBonusRepo`).
"""

from __future__ import annotations

import json
import re
from typing import Any

from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    curve,
    fitted_curve,
)
from idleonwikibot.facts.world7.coral_rules import CORAL_RULES
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.coral_rules import CoralRules
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world6.sneaking_upgrade_repo import SneakingUpgradeRepo
from idleonwikibot.repos.world7.coral_kid_upgrade_repo import CoralKidUpgradeRepo
from idleonwikibot.repos.world7.coral_reef_fill_facts import CoralReefFillFacts
from idleonwikibot.repos.world7.coral_reef_fish_repo import CoralReefFishRepo
from idleonwikibot.repos.world7.coral_reef_upgrade_repo import CoralReefUpgradeRepo
from idleonwikibot.repos.world7.dancing_coral_upgrade_repo import DancingCoralUpgradeRepo
from idleonwikibot.repos.world7.tome_epilogue_bonus_repo import TomeEpilogueBonusRepo

#: The corals whose levels unlock a list of their own: Anemone Coral's adds the
#: Tome Epilogue's bonuses, Pillar Coral's Sneaking's upgrades.
ANEMONE, PILLAR = 2, 3

#: A coral the game has not written yet: one word and an ellipsis (``Orange...``).
PLACEHOLDER = re.compile(r"^\w+\.\.\.$")


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _kid_curve(bonus: Any) -> dict[str, Any] | None:
    """A Coral Kid bonus as a curve: so much per level, or ``most * level / (half + level)``."""
    if bonus.kind == "linear" and bonus.per is not None:
        return curve("add", per=bonus.per)
    if bonus.most is not None and bonus.half is not None:
        return curve("decay", x1=bonus.most, x2=bonus.half)
    return None


def kid_rules(rules: CoralRules | None, index: int) -> dict[str, Any]:
    """A Coral Kid upgrade's cost, cost growth, bonus curve and unlock, from the game's code."""
    if rules is None or index >= len(rules.kid_bonuses):
        return {}
    first = index == 0
    return {
        "cost": rules.kid_base * rules.kid_position_growth**index,
        "costGrowth": rules.kid_level_growth[index],
        "bonus": rules.kid_bonuses[index].model_dump(exclude_none=True),
        "curve": _kid_curve(rules.kid_bonuses[index]),
        "unlockLevel": None if first else rules.kid_unlock_levels[index],
        "unlockCost": rules.kid_first_cost if first else None,
        "unlockChance": rules.kid_first_chance if first else None,
    }


def _with_cost(row: dict[str, Any]) -> dict[str, Any]:
    """A Coral Kid upgrade with ``costFormula``, ``cost × growth^L`` (the game's
    ``CoralKidUpgCost``), where its cost is known."""
    if row.get("cost") is not None and row.get("costGrowth") is not None:
        row["costFormula"] = geometric(float(row["cost"]), float(row["costGrowth"]))
    return row


def _corals(source: Source) -> list[dict[str, Any]]:
    fills = source.repo(CoralReefFillFacts).as_list
    out = []
    for at, one in enumerate(source.repo(CoralReefUpgradeRepo).as_list):
        text = said(one.desc)
        if PLACEHOLDER.match(text):
            continue
        row: dict[str, Any] = {
            "index": at, "text": text, "maxLevel": one.max_level,
            "costBase": one.cost_base, "costGrowth": one.cost_scaling,
            "costFormula": geometric(float(one.cost_base), float(one.cost_scaling)),
            "perLevel": {fill.mark: fill.per_level for fill in fills if fill.coral == at and fill.per_level},
            "fills": {fill.mark: drawn for fill in fills
                      if fill.coral == at and (drawn := fitted_curve(fill.curve)) is not None},
        }
        if at == PILLAR:
            unlocks = [u for u in source.repo(SneakingUpgradeRepo).as_list if u.coral_level_required]
            row["levels"] = [{"level": u.coral_level_required, "upgrade": said(u.name)}
                             for u in sorted(unlocks, key=lambda u: u.coral_level_required or 0)]
        if at == ANEMONE:
            bonuses = source.repo(TomeEpilogueBonusRepo).as_list[: int(one.max_level)]
            row["levels"] = [{"level": n + 1, "bonus": str(b.bonus)} for n, b in enumerate(bonuses)]
        out.append(row)
    return out


def coral_reef_data(source: Source, version: str) -> DataPage:
    """The reef's fish and corals, Coral Kid's upgrades and the Dancing Corals."""
    rules = source.repo(published(CORAL_RULES)).row()
    maps = source.repo(MapNameRepo).as_list
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "fish": [
            {"index": one.index, "pow": one.pow_mantissa * 10 ** one.pow_exponent, "mapId": one.map_id,
             "place": said(maps[int(one.map_id)].name) if int(one.map_id) < len(maps) else None}
            for _key, one in source.repo(CoralReefFishRepo).items()
        ],
        "kid": [
            _with_cost({"index": one.index, "text": said(one.description), **kid_rules(rules, one.index)})
            for _key, one in source.repo(CoralKidUpgradeRepo).items()
        ],
        "dancing": [
            {"index": one.index, "cost": one.cost, "text": said(one.bonus),
             "perLevel": one.bonus_per_level, "curve": curve("add", per=one.bonus_per_level),
             "shrine": said(one.shrine),
             "currency": (said(rules.dancing_currencies[one.index])
                          if rules and one.index < len(rules.dancing_currencies) else None),
             "shrineLevels": rules.shrine_levels if rules else None,
             "bonusFrom": rules.bonus_from if rules else None}
            for _key, one in source.repo(DancingCoralUpgradeRepo).items()
        ],
        "corals": _corals(source),
    }
    return DataPage(
        title="Module:CoralReef/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="CoralReef-data.json",
    )
