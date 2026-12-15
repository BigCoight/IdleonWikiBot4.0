"""``Module:Tome/data.json``: the tome's lines and the account level each unlocks at, and its bonuses.

Each line carries ``pointsFormula``: its points with ``L`` its quantity, for a
calculator.
Where the screen explains a line when it is tapped, the line carries
``explanation``: the game's text, its glyphs left for ``Module:Tome`` to draw.

The bonuses come in the Tome page's three groups:

- **pages** (`TomeRulesFacts`, `TomeBonusRepo`): each of ``Summoning("TomeBonus")``'s
  formula bonuses, with the text the Tome screen draws, its rule's numbers,
  what it needs (an account slot, an event-shop upgrade, named by the shop),
  and, for a multiplier, the bonus it sits beside;
- **bubbles** (`AlchemyBubbleRepo`): the bubbles whose value is a Tome bonus
  (by the rule's bonus keys), then every other bubble whose text counts Tome
  Completion Points, with its curve;
- **epilogue** (`TomeEpilogueBonusRepo`, `TomeRulesFacts`): each bonus, its most
  and the points it counts from, in the epilogue rule's shape.

The **wishes** (`TomeTierWishes`): each Tome tier by the screen's number, its name, and the
Glimmerwick Candle's chance to come true there; the tier below 0, an account in no tier, has no name.

Each is a data-only table: ``Module:Tome`` draws them itself.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.tome.tome_bonus_repo import TomeBonusRepo
from idleonwikibot.repos.account.tome.tome_line_repo import TomeLineRepo
from idleonwikibot.repos.account.tome.tome_rules_facts import TomeRulesFacts
from idleonwikibot.repos.account.tome.tome_wish_repos import TomeTierWishes
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_4.tome_epilogue.tome_epilogue_bonus_repo import (
    TomeEpilogueBonusRepo,
)
from idleonwikibot.subjects._core.shared import name_key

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
        if str(one.explanation):
            rows[-1]["explanation"] = spaced(one.explanation)
        formula = points_formula(int(one.scaling_id), float(one.key_quantity), float(one.total_value))
        if formula is not None:
            rows[-1]["pointsFormula"] = formula
    rows.sort(key=lambda row: row["position"])
    return rows


#: The game's ``getLOG`` of the quantity, as the formula language writes it.
_LOG10 = "(log(max(L, 1)) / 2.30259)"


def points_formula(shape: int, key: float, points: float) -> str | None:
    """A line's points with ``L`` its quantity: the game's ``TomePTS``,
    ``ceil(TomePCT × points)``, ``TomePCT`` the line's shape (`TomeScaling`) of
    ``L`` and its key quantity, in the calculator gadget's language. None for a
    shape the game's number names none of."""
    k, q = number(key), "L"
    shares = {
        0: f"pow(1.7 * {q} / ({q} + {k}), 0.7)",
        1: f"2.4 * {_LOG10} / (2 * {_LOG10} + {k})",
        2: f"min(1, {q} / {k})",
        3: f"ifless({number(5 * key)}, {q}, 0, pow(1.2 * ({number(6 * key)} - {q}) / ({number(7 * key)} - {q}), 5))",
        4: f"pow(2 * min({k}, {q}) / (min({k}, {q}) + {k}), 0.7)",
    }
    if shape not in shares:
        return None
    return check(f"ceil({shares[shape]} * {number(points)})")


def tome_bonuses(source: Source) -> dict[str, list[dict[str, Any]]]:
    """The Tome's bonuses, in its three groups."""
    rules = source.repo(TomeRulesFacts).by_key.get("tome")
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
    chosen += [b for b in bubbles if b not in chosen and TOME_POINTS in spaced(b.description)]
    shown = [{
        "name": spaced(b.name), "cauldron": b.cauldron, "number": b.index + 1, "text": spaced(b.description),
        "curve": b.scaling.func if b.scaling else None,
        "x1": b.scaling.x1 if b.scaling else None, "x2": b.scaling.x2 if b.scaling else None,
    } for b in chosen]
    epilogue = [{
        "index": one.index, "text": str(one.bonus), "most": one.bonus_max, "from": one.tome_score_threshold,
        "step": rules.epilogue.step, "power": rules.epilogue.power, "half": rules.epilogue.half,
    } for one in source.repo(TomeEpilogueBonusRepo).as_list if str(one.bonus) != "filler"]
    return {"pages": pages, "bubbles": shown, "epilogue": epilogue}


class Tome(Subject):
    """The tome's lines and its bonuses: data-only tables, drawn by ``Module:Tome``
    itself (its Cargo store, a line's points box, the bonuses table)."""

    place = Place("Tome")

    lines = Table("line_rows", key="nameKey", notes=False)
    bonusPages = Table("page_rows", key="bonus", notes=False)  # noqa: N815 - the module's name for the table
    bonusBubbles = Table("bubble_rows", key="name", notes=False)  # noqa: N815
    bonusEpilogue = Table("epilogue_rows", key="index", notes=False)  # noqa: N815
    # One row: the nametag claim interval's length; Module:Tome dates the
    # intervals around the day a page is drawn.
    nametagReset = Table("nametag_rows", key="seconds", notes=False)  # noqa: N815
    wishes = Table(TomeTierWishes, key="tier", fields=("name", "chance"), notes=False)

    def line_rows(self) -> list[dict[str, Any]]:
        return tome_rows(self.source)

    def page_rows(self) -> list[dict[str, Any]]:
        return tome_bonuses(self.source)["pages"]

    def bubble_rows(self) -> list[dict[str, Any]]:
        return tome_bonuses(self.source)["bubbles"]

    def epilogue_rows(self) -> list[dict[str, Any]]:
        return tome_bonuses(self.source)["epilogue"]

    def nametag_rows(self) -> list[dict[str, Any]]:
        rules = self.source.repo(TomeRulesFacts).by_key.get("tome")
        seconds = None if rules is None else rules.nametag_reset_seconds
        return [] if seconds is None else [{"seconds": seconds}]
