"""``Module:PostOffice/data.json``: the Post Office's streaks, shipments and boxes.

`PostOfficeStreakFacts` holds the bonus boxes by streak; `PostOfficeBoxUpgradeRepo`
each shipment's three bonuses and their curves, with `PostOfficeBoxCapRepo`
their values at the most boxes the game allows; `PostOfficeOrderRepo` and
`PostOfficeRewardRepo` each box's orders and rewards, the rewards with the
game's own odds and the shipments that put them on offer.

**A reward's chance is one pick's with every reward on offer**, the figure
the page's table has always shown, now counted from the game's loop rather
than simulated.

The streaks, boxes, orders and rewards are declared tables; the calculator's
{{Boxdata}} boxes stay drawn by ``Module:PostOffice``, which reads ``boxes``.
The keys the unconverted module reads are published beside the declared tables
until nothing reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import AtLevel, Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world2.post_office_box_cap_repo import PostOfficeBoxCapRepo
from idleonwikibot.repos.world2.post_office_box_upgrade_repo import (
    PostOfficeBoxUpgradeRepo,
)
from idleonwikibot.repos.world2.post_office_order_repo import PostOfficeOrderRepo
from idleonwikibot.repos.world2.post_office_reward_repo import PostOfficeRewardRepo
from idleonwikibot.repos.world2.post_office_streak_facts import PostOfficeStreakFacts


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


#: The {{Boxdata}} arguments a shipment's bonuses fill: each bonus's text, curve
#: and its curve's two figures on its own axis, and the boxes the second and
#: third count from.
CALCULATOR_FIELDS = ("textArr1", "form1", "x1", "x2", "textArr2", "form2", "y1", "y2", "offset2",
                     "textArr3", "form3", "z1", "z2", "offset3")


def _figure(value: float | None) -> str | None:
    """A number as a calculator box takes it, to ten significant figures."""
    return None if value is None else f"{value:.10g}"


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


def _streaks(source: Source) -> list[dict[str, Any]]:
    return [{"streak": one.streak, "boxes": one.bonus_boxes} for one in source.repo(PostOfficeStreakFacts).as_list]


def _streak_table(**options: Any) -> Table:
    """The streaks, one column each as the Post Office lists them across."""
    return Table(
        "streak_rows", key="key", caption="Order Streaks", form="table", style="text-align: center; min-width:50%",
        notes=False,
        columns=[
            col.plain("Streak", "what", bold=True),
            col.spread("streaks", heads=lambda rows: [str(one["streak"]) for one in rows[0]["streaks"]] if rows else [],
                       id="streak", align="center", each=col.amount(field="boxes", before="+")),
        ],
        **options,
    )


class PostOffice(Subject):
    """The Post Office's streaks, shipments and companies; the calculator's boxes stay drawn by the module."""

    # Any streak, from the formula: one box, over the call that starts at the first
    # listed streak (an article splits the streaks over several calls).
    streaks = _streak_table(at_level=AtLevel("streaks", "Streak", (("Extra Boxes", STREAK_FORMULA),), least=0))
    laterStreaks = _streak_table()
    # The bonus by boxes spent in a box, counted from the boxes past its threshold
    # (none below it), and its value at the box's cap. A shipment's picture is the
    # wiki's: a note's picture=.
    boxes = Table(
        "box_rows", key="name", range="number", caption_anchor=True, sortable=True, collapsible=True,
        style="width:100%;", placeholder="Boxes", max_level="most",
        columns=[
            col.picture("Image", file=lambda row: "", id="image", size=50, link=False,
                        noted=Noted("picture", format="{}.png")),
            col.link("Name", "name", to=Field("calculator")),
            col.spread("bonuses", heads=["Bonus 1", "Bonus 2", "Bonus 3"], id="bonus", each=col.choose(
                by=Field("kind"), kinds={
                    "fill": col.per_level(field="fill", before="+", after=Field("tail"), under=[
                        col.amount(field="at_most", before=Field("most_before"), small=True)]),
                    "plain": col.amount(field="at_most", before="+", after=Field("tail")),
                })),
            col.amount("Maximum Boxes", "most"),
        ],
    )
    orders = Table(
        "order_rows", key="item", caption="Orders", filters=["company"], collapsed=True, sortable=True, notes=False,
        columns=[col.item("Item", "item"),
                 col.amount("Base Amount", "base", cell='style="text-align:center;"')],
    )
    rewards = Table(
        "reward_rows", key="item", caption="Rewards", filters=["company"], collapsed=True, sortable=True, notes=False,
        columns=[
            col.item("Item", "item"),
            col.amount("Base Amount", "quantity", cell='style="text-align:center;"'),
            col.chance("{{Tooltip|The chance one pick lands on this reward once every reward is on offer, counted "
                       "from the game's own pick.|Chance|symbol=?|nocolor=y}}", "chance"),
            col.amount("{{Tooltip|Some items cannot be rolled until a minimum number of shipments have been "
                       "completed.|Min Ship #|symbol=?|nocolor=y}}", "least"),
        ],
    )

    # One {{Boxdata}} calculator a shipment (from= to=, by its place), its
    # bonuses' curves for the gadget; its picture is the boxes' note picture=.
    calculator = Table(
        "calculator_rows", key="name", range="number", template="Boxdata", row_sep="\n\n",
        columns=[
            col.plain(None, "name"),
            col.plain(None, "no_file", id="fileName", noted=Noted("picture", table="boxes", key="name"), empty=""),
            col.plain(None, "max"),
            *[col.plain(None, field) for field in CALCULATOR_FIELDS],
        ],
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """``streaks|from=<a>|to=<b>`` draws those streaks' columns, the first call
        (from the first streak) with the box computing any streak."""
        found = re.match(r"^\|from=(\d+)\|to=(\d+)$", args) if function == "streaks" else None
        if not found:
            return function, args
        first, last = int(found.group(1)), int(found.group(2))
        streaks = [int(one["streak"]) for one in _streaks(self.source)]
        kept = [f"streak{at}" for at, streak in enumerate(streaks, 1) if first <= streak <= last]
        table = "streaks" if streaks and first <= streaks[0] else "laterStreaks"
        return table, "|columns=what," + ",".join(kept)

    def streak_rows(self) -> list[dict[str, Any]]:
        return [{"key": "boxes", "what": "Extra Boxes", "streaks": _streaks(self.source)}]

    def box_rows(self) -> list[dict[str, Any]]:
        out = []
        for number, box in enumerate(_boxes(self.source), 1):
            bonuses = []
            for one in box["bonuses"]:
                # A unit the text opens with (% Fight AFK Gains) follows the number unspaced.
                gap = "" if one["text"].startswith("%") else " "
                after = -(one["fill"].get("offset") or 0) if one.get("fill") else 0
                bonuses.append({
                    "kind": "fill" if one.get("fill") else "plain", "fill": one.get("fill"),
                    "at_most": one["atMost"], "tail": gap + one["text"] if one.get("fill") else " " + one["text"],
                    "most_before": (f"From {after:g} boxes; " if after > 0 else "") + "at most +",
                })
            out.append({"number": number, "name": box["name"], "most": box["most"], "bonuses": bonuses,
                        "calculator": f"Post Office/calculator#{box['name']}"})
        return out

    def calculator_rows(self) -> list[dict[str, Any]]:
        out = []
        for number, box in enumerate(_boxes(self.source), 1):
            row: dict[str, Any] = {"number": number, "name": box["name"], "no_file": None,
                                   "max": _figure(box["most"])} | dict.fromkeys(CALCULATOR_FIELDS)
            for which, bonus in enumerate(box["bonuses"], 1):
                axis = "xyz"[which - 1]
                row |= {f"textArr{which}": bonus["text"], f"form{which}": bonus["curve"],
                        f"{axis}1": _figure(bonus["x1"]), f"{axis}2": _figure(bonus["x2"])}
                # BonusAmount rounds the boxes past the threshold (24.9), so a
                # whole count of boxes starts counting at 25.
                if which > 1:
                    row[f"offset{which}"] = _figure(math.floor(bonus["after"] + 0.5))
            out.append(row)
        return out

    def order_rows(self) -> list[dict[str, Any]]:
        return [one | {"company": company["name"]} for company in _companies(self.source) for one in company["orders"]]

    def reward_rows(self) -> list[dict[str, Any]]:
        return [one | {"company": company["name"], "least": one["leastShipments"]}
                for company in _companies(self.source) for one in company["rewards"]]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:PostOffice`` reads until its tables are drawn from ``_tables``."""
        return {"streaks": _streaks(self.source), "streakFormula": STREAK_FORMULA, "boxes": _boxes(self.source),
                "companies": _companies(self.source)}
