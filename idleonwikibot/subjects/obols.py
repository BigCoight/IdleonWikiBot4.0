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
- **Reroll** (`ObolRerollStepRepo`, `ObolShapeRepo`): the rolls a reroll makes,
  and per stat the chance one roll sets it on an obol of each shape and the range
  it is set in. The chain tries each stat in turn, so a stat's chance is its own
  draw's times every earlier draw missing; a shape a step skips has 0 there and
  its later chances unchanged. The misc bonus a roll falls through to depends on
  the obol: with two misc bonuses, half each; with one, all of it; with none,
  nothing changes.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from typing import Any

from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc.obol_reroll_step_repo import ObolRerollStepRepo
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


#: The stats a reroll sets, as the altar names them; the misc bonuses are rows of their own.
STATS = {"Weapon_Power": "Weapon Power", "STR": "Str", "AGI": "Agi", "WIS": "Wis", "LUK": "Luk"}


#: A roll's top as the game writes it: a number, or the obol's tier (``ID``,
#: from 0 at Bronze) with a number added.
BY_TIER = re.compile(r"^(?:(\d+)\+)?ID$")


def _high(high: str) -> dict[str, Any]:
    """A roll's top: ``high`` where it is a number, ``highCurve`` where it grows
    with the obol's tier."""
    found = BY_TIER.match(high.replace(" ", ""))
    if found is None:
        return {"high": high}
    return {"highCurve": curve("add", per=1, base=float(found.group(1) or 0), counter="tier")}


def _reroll(source: Source) -> dict[str, Any]:
    repo = source.repo(ObolRerollStepRepo)
    steps = repo.as_list
    shapes = [str(one.name) for one in source.repo(ObolShapeRepo).as_list]
    rows: list[dict[str, Any]] = []
    left = dict.fromkeys(shapes, 1.0)
    misc = [one for one in steps if one.needs]
    for step in steps:
        if step.needs:
            continue
        chances = {}
        for shape in shapes:
            if f"{shape.upper()}_OBOL" in step.skips:
                chances[shape] = 0.0
                continue
            chances[shape] = left[shape] * step.chance
            left[shape] *= 1 - step.chance
        rows.append({"stat": STATS.get(step.stat, step.stat), "low": step.low,
                     **_high(step.high), "chances": chances})
    # What is left falls through to the misc bonuses, by what the obol has.
    first = misc[0].chance if misc else 0.0
    rows.append({"stat": "Misc (an obol with one misc bonus)", "low": -1, "high": "1", "chances": dict(left)})
    rows.append({"stat": "Misc 1 and Misc 2, each (an obol with two)", "low": -1, "high": "1",
                 "chances": {shape: left[shape] * first for shape in shapes}})
    rows.append({"stat": "Nothing (an obol with no misc bonus)", "low": None, "high": "",
                 "chances": dict(left)})
    return {"rolls": repo.rolls, "shapes": shapes, "rows": rows}


def obols_data(source: Source, version: str) -> DataPage:
    """The altar's slots, each tier's combining and fragmenting, and the reroll's chances."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "slots": _slots(source),
        "tiers": _tiers(source),
        "reroll": _reroll(source),
    }
    return DataPage(
        title="Module:Obols/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Obols-data.json",
    )
