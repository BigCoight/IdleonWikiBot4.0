"""``Module:Obols/data.json``: the obol altar's slots, and what combining and fragmenting each tier gives.

- **Slots** (`ObolSlotRepo`, `ObolShapeRepo`): each tab's slots (a character's,
  the family's) in the screen's rows, top to bottom, each left to right, with
  its shape by name and the level it opens at. A row is the slots within
  ``ROW_HEIGHT`` of its highest: the screen staggers a row's slots up and down.
- **Tiers** (`ObolRuleRepo`): per tier, its name (the first word its obols'
  names share most), the chance a combine succeeds and loses the obols, what
  combining two of them costs, and the fragments one breaks into, without and
  with the achievement. **Combining costs both obols' costs**: the screen adds
  the cost of the obol in each slot. A tier's figures are those most of its
  obols share; ``exceptions`` names the obols that differ (the random events'
  obols carry another tier's). A tier combines only where a tier above it exists.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.repos.misc.obol_rule_repo import ObolRuleRepo
from idleonwikibot.repos.misc.obol_slot_repo import ObolSlotRepo
from idleonwikibot.repos.namedlist.obol_shape_repo import ObolShapeRepo

#: How far below a row's highest slot a slot still belongs to the row.
ROW_HEIGHT = 30

#: The two tabs, by `ObolSlot.tab`.
TABS = {0: "personal", 1: "family"}


def _slots(source: Source) -> dict[str, list[list[dict[str, Any]]]]:
    shapes = [str(one.name if hasattr(one, "name") else one) for one in source.repo(ObolShapeRepo).as_list]
    out: dict[str, list[list[dict[str, Any]]]] = {}
    for tab, name in TABS.items():
        slots = sorted((one for one in source.repo(ObolSlotRepo).as_list if one.tab == tab), key=lambda one: one.y)
        rows: list[list[Any]] = []
        for one in slots:
            if not rows or one.y - rows[-1][0].y > ROW_HEIGHT:
                rows.append([])
            rows[-1].append(one)
        out[name] = [
            [{"shape": shapes[int(one.shape)], "level": one.level_required} for one in sorted(row, key=lambda one: one.x)]
            for row in rows
        ]
    return out


def _tiers(source: Source) -> list[dict[str, Any]]:
    by_tier: dict[int, list[Any]] = defaultdict(list)
    for one in source.repo(ObolRuleRepo).as_list:
        by_tier[int(one.tier)].append(one)
    out = []
    for tier in sorted(by_tier):
        obols = by_tier[tier]

        def figures(one: Any) -> tuple[Any, ...]:
            return (round(one.combine_chance, 12), one.loss_chance, one.fragment_cost, one.coin_cost,
                    one.fragments, one.fragments_with_achievement)

        usual = Counter(figures(one) for one in obols).most_common(1)[0][0]
        words = Counter(source.item_name(str(one.item)).split()[0] for one in obols if figures(one) == usual)
        chance, loss, fragments_cost, coins, fragments, with_achievement = usual
        out.append({
            "tier": tier, "name": words.most_common(1)[0][0],
            "combines": tier + 1 in by_tier,
            "success": chance, "loss": loss, "fragmentCost": 2 * fragments_cost, "coinCost": 2 * coins,
            "fragments": fragments, "fragmentsWithAchievement": with_achievement,
            "exceptions": [source.item_name(str(one.item)) for one in obols if figures(one) != usual],
        })
    return out


def obols_data(source: Source, version: str) -> DataPage:
    """The altar's slots and each tier's combining and fragmenting."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "slots": _slots(source),
        "tiers": _tiers(source),
    }
    return DataPage(
        title="Module:Obols/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Obols-data.json",
    )
