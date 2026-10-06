"""``Module:Forging/data.json``: the cards the forge drops.

`ForgeCardDropRepo` holds the game's rule: each tab's slots, its card and the
size of its roll, the bars a collection must exceed, the power the bars are
raised to, and the Puff Puff Go bonus that multiplies them. **Every chance and
threshold here is worked by that model** (`ForgeCardDrop.chance`,
`ForgeCardDrop.bars_for_certain`), never in the page's Lua, so the page and the
tests share one arithmetic.

Tabs that roll the same size are one column: they differ only in their card,
which the tab table already shows. The examples are taken at the lowest and
the highest multiplier the upgrade reaches.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world1.forge_card_drop import ForgeCardDrop
from idleonwikibot.repos.world1.forge_card_drop_repo import ForgeCardDropRepo

#: The collections the examples are worked for: the fewest bars that roll, then
#: sizes up to what a slot holds late in the game (its cap is two billion).
EXAMPLE_BARS = (4, 100, 1_000, 1_000_000, 100_000_000)


def forging_data(source: Source, version: str) -> DataPage:
    """The forge's card drop, or an empty rule where the build has none."""
    rule = source.repo(ForgeCardDropRepo).get("forge")
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "cards": card_rows(source, rule) if rule is not None else None,
    }
    return DataPage(
        title="Module:Forging/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Forging-data.json",
    )


def card_rows(source: Source, rule: ForgeCardDrop) -> dict[str, Any]:
    """The tabs, the multiplier by upgrade level, and the worked examples."""
    steps = rule.multiplier_steps()
    lowest, highest = steps[0][0], steps[-1][0]
    rolls: dict[int, list[int]] = {}
    for tab in rule.tabs:
        rolls.setdefault(int(tab.roll), []).append(int(tab.tab))
    return {
        "moreThanBars": int(rule.more_than_bars),
        "fewestBars": int(rule.more_than_bars) + 1,
        "exponent": whole(rule.exponent),
        "perLevel": whole(rule.bonus_per_level),
        "maxLevel": int(rule.bonus_max_level),
        "maxBonus": whole(rule.bonus_per_level * rule.bonus_max_level),
        "tabs": [
            {
                "tab": int(tab.tab),
                "firstSlot": int(tab.first_slot),
                "lastSlot": int(tab.last_slot),
                "card": source.card_name(tab.card),
                "roll": int(tab.roll),
            }
            for tab in rule.tabs
        ],
        "multipliers": [
            {"fromLevel": first, "toLevel": last, "multiplier": whole(value)} for first, last, value in steps
        ],
        "rolls": [
            {
                "roll": roll,
                "tabs": tabs,
                "certain": [
                    {"multiplier": whole(rule.multiplier(level)), "bars": rule.bars_for_certain(level, roll)}
                    for level in (lowest, highest)
                ],
            }
            for roll, tabs in rolls.items()
        ],
        "examples": [
            {
                "bars": bars,
                "chances": [
                    {
                        "roll": roll,
                        "multiplier": whole(rule.multiplier(level)),
                        "chance": rule.chance(bars, level, roll),
                    }
                    for roll in rolls
                    for level in (lowest, highest)
                ],
            }
            for bars in EXAMPLE_BARS
        ],
    }
