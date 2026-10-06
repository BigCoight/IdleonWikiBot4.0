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

The three tables are declared, one call drawing them all; ``Module:Forging``
keeps ``value``, a number of the rule written in a sentence.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.world1.forge_card_drop import ForgeCardDrop
from idleonwikibot.repos.world1.forge_card_drop_repo import ForgeCardDropRepo

#: The collections the examples are worked for: the fewest bars that roll, then
#: sizes up to what a slot holds late in the game (its cap is two billion).
EXAMPLE_BARS = (4, 100, 1_000, 1_000_000, 100_000_000)


#: The rule's numbers an article writes in a sentence (``{{#invoke:Forging|value|exponent}}``).
VALUES = ("moreThanBars", "fewestBars", "exponent", "perLevel", "maxLevel", "maxBonus")


def _figure(value: float) -> str:
    return f"{value:.10g}"


def _chance(chance: float) -> dict[str, Any]:
    """A chance as the table writes it: certain, none, or ``{{Chancedisplay}}`` of its figure."""
    if chance >= 1:
        return {"kind": "certain", "text": "Certain", "bars": None}
    if chance <= 0:
        return {"kind": "none", "text": "&mdash;", "bars": None}
    return {"kind": "chance", "text": f"{chance:.10f}".rstrip("0"), "bars": None}


#: A chances row's cell: certain or none as written, a chance by Chancedisplay, a
#: certain-from count in full.
CELL = col.choose(by=Field("kind"), kinds={
    "certain": col.plain(field="text"), "none": col.plain(field="text"),
    "chance": col.template(None, "Chancedisplay", "{text}"),
    "bars": col.number(field="bars", commas=True),
})


class Forging(Subject):
    """The forge's card drop: the tabs, the Puff Puff Go multiplier by level, and the
    chance per collection for a few stack sizes."""

    # One call draws the three tables: the tabs, the multipliers, the chances.
    cards = Table(
        "tab_rows", key="tab", caption="Card Tabs", notes=False, after_tables=("multipliers", "chances"),
        after_sep="\n",
        columns=[
            col.plain("Tab", "tab"),
            col.plain("Slots", "slots"),
            col.item("Card", "card"),
            col.number("Roll", "roll", commas=True, before="1 to "),
        ],
    )
    multipliers = Table(
        "multiplier_rows", key="levels", caption="Card Multipliers", notes=False,
        columns=[
            col.plain("Puff Puff Go level", "levels", id="level"),
            col.template("Multiplier", "Numdisplay", "{multiplier}", id="multiplier", before="&times;"),
        ],
    )
    # A column per roll size at the lowest and highest multiplier, under two
    # heading rows; chances compared across: a table.
    chances = Table(
        "chance_rows", key="key", caption="Card Chances", form="table", style="text-align:center", head=False,
        notes=False, head_rows="chance_heading",
        columns=[
            col.choose(None, by=Field("row_kind"), id="bars", kinds={
                "example": col.template(None, "Numdisplay", "{bars_text}"),
                "certain": col.plain(field="bars_text", bold=True),
            }),
            col.spread("cells", heads=lambda rows: [str(at) for at in range(len(rows[0]["cells"]))] if rows else [],
                       id="r", each=CELL),
        ],
    )

    def _rule(self) -> dict[str, Any] | None:
        rule = self.source.repo(ForgeCardDropRepo).get("forge")
        return card_rows(self.source, rule) if rule is not None else None

    def tab_rows(self) -> list[dict[str, Any]]:
        rule = self._rule()
        return [{"tab": one["tab"], "slots": f"{one['firstSlot']}&ndash;{one['lastSlot']}", "card": one["card"],
                 "roll": one["roll"]} for one in (rule["tabs"] if rule else [])]

    def multiplier_rows(self) -> list[dict[str, Any]]:
        rule = self._rule()
        return [{"levels": str(one["fromLevel"]) if one["fromLevel"] == one["toLevel"]
                 else f"{one['fromLevel']}&ndash;{one['toLevel']}", "multiplier": _figure(one["multiplier"])}
                for one in (rule["multipliers"] if rule else [])]

    def chance_rows(self) -> list[dict[str, Any]]:
        rule = self._rule()
        if not rule:
            return []
        rows = [{"key": str(one["bars"]), "row_kind": "example", "bars_text": _figure(one["bars"]),
                 "cells": [_chance(cell["chance"]) for cell in one["chances"]]} for one in rule["examples"]]
        rows.append({"key": "certain", "row_kind": "certain", "bars_text": "Certain from",
                     "cells": [{"kind": "bars", "text": None, "bars": one["bars"]} for roll in rule["rolls"] for one in roll["certain"]]})
        return rows

    def chance_heading(self, _rows: object) -> list[str]:
        rule = self._rule()
        if not rule:
            return []
        head, under = ['! rowspan="2" | Bars taken'], []
        for roll in rule["rolls"]:
            tabs = roll["tabs"]
            named = f"Tab {tabs[0]}" if len(tabs) == 1 else f"Tabs {tabs[0]}&ndash;{tabs[-1]}"
            head.append(f'! colspan="{len(roll["certain"])}" | {named}')
            under += [f"! &times;{{{{Numdisplay|{_figure(one['multiplier'])}}}}}" for one in roll["certain"]]
        return ["\n".join(head), "\n".join(under)]

    def module_keys(self) -> dict[str, Any]:
        """The rule's numbers ``Module:Forging`` writes in a sentence (``value``)."""
        rule = self._rule()
        return {"cards": {name: rule[name] for name in VALUES} if rule else None}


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
