"""``Module:Divinity/data.json``: Divinity's offering costs, meditation styles and gods.

- **Styles** (`DivinityStyleRepo`): each style's picture, the Divinity level it
  opens at (``StyleLvReq``) and the game's text.
- **Offerings** (`DivinityOfferingCostRepo`): per divines pleased, each
  offering's cost, one column per offering headed by its odds, from the game's
  ``OfferingCost``.
- **Links** and **Blessings** (`DivinityGodRepo`): each god in the game's order:
  what linking to it grants (the major bonus, and the passive with its curve by
  Divinity level and the most it approaches), and its blessing: the game's
  text, its curve by blessing level, its most level, and its price in the
  currency it is paid in: the next level's at ``L`` (``costFormula``) and
  every level's to the most.

The keys the unconverted ``Module:Divinity`` reads (``odds``, ``offerings``,
``styles``, ``gods``) are published beside the declared tables until nothing
reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.subjects.shared import fitted_curve
from idleonwikibot.models.world5.divinity_god import DivinityGod
from idleonwikibot.repos.world5.divinity_god_repo import DivinityGodRepo
from idleonwikibot.repos.world5.divinity_offering_cost_repo import (
    DivinityOfferingCostRepo,
)
from idleonwikibot.repos.world5.divinity_style_repo import DivinityStyleRepo

#: The wiki's file for a god's name where it spells the god as the game does not.
GOD_FILES = {"Kattlekruk": "Kattlecruk"}

#: How a blessing's price is written in each currency, where not as an amount.
COST_FORMATS = {"Bits": "bits", "Coins": "coins"}

#: What follows a blessing's price in a currency written as an amount.
COST_UNITS = {"Treasure": " Treasure", "Atoms": " Atoms"}


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    return str(text or "").replace("_", " ")


def _picture(head: str) -> col.Picture:
    """A god's name as its picture, linked to the god's page."""
    return col.picture(head, file="Divine Name- {god_file}.png", id="name", link=Field("name"))


class Divinity(Subject):
    """Divinity's styles, offerings, links and blessings."""

    styles = Table(
        rows=DivinityStyleRepo, key="name", caption="Styles",
        columns=[
            col.picture("Style", file="Divinity Style {name}.png", size=57),
            col.amount("Level Requirement", "level_required", id="level"),
            col.text("Description", "desc", id="text"),
        ],
    )
    offerings = Table(
        rows=DivinityOfferingCostRepo, key="divines_pleased", caption="Sacrifice Costs",
        collapsible=True,
        columns=[
            col.number("Divines Pleased Before", "divines_pleased", id="pleased"),
            col.spread("costs", heads="odds", head=lambda odds: f"{odds * 100:g}%", each=col.amount, id="c"),
        ],
    )
    links = Table(
        rows="gods", key="name", wide=True,
        columns=[
            _picture("Name"),
            col.text("Major Link Bonus", "granted_major", id="major"),
            col.text(
                "Minor Link Bonus (by Divinity Level)", "granted_passive", id="minor",
                fill={"{": col.per_level(field="passive_curve")},
                under=[col.amount(field="granted_passive_max", before="Approaches ", small=True)],
            ),
        ],
    )
    blessings = Table(
        rows="gods", key="name", max_level="blessing_max_level", wide=True,
        columns=[
            _picture("Name"),
            col.text("Blessing (by Blessing Level)", "blessing_bonus", id="blessing",
                     fill={"{": col.per_level(field="blessing_curve")}),
            col.costs(
                "Blessing Cost", id="cost", formula="cost_formula", max="blessing_max_level",
                format=Field("cost_format"), unit=Field("cost_unit"),
                today=col.price(field="total_cost", currency=Field("blessing_currency"),
                                before="'''Total:''' "),
            ),
        ],
    )

    def gods(self) -> list[DivinityGod]:
        """Every god, in the game's order."""
        return [one for one in self.source.repo(DivinityGodRepo).as_list if isinstance(one, DivinityGod)]

    def god_file(self, one: DivinityGod) -> str:
        return GOD_FILES.get(said(one.name), said(one.name))

    def cost_formula(self, one: DivinityGod) -> str:
        """The next blessing level's price at level ``L``: ``baseCost × increment^L``."""
        return geometric(float(one.blessing_base_cost), float(one.blessing_increment))

    def total_cost(self, one: DivinityGod) -> float | None:
        """Every blessing level's price, from none to the most."""
        most = one.blessing_max_level
        return None if most is None else sum(one.blessing_cost_at(level) for level in range(most))

    def cost_format(self, one: DivinityGod) -> str:
        return COST_FORMATS.get(one.blessing_currency or "", "game")

    def cost_unit(self, one: DivinityGod) -> str | None:
        return COST_UNITS.get(one.blessing_currency or "")

    def legacy(self) -> dict[str, Any]:
        """The keys ``Module:Divinity`` reads until its tables are drawn from ``_tables``."""
        offerings = self.source.repo(DivinityOfferingCostRepo).as_list
        return {
            "odds": list(offerings[0].odds) if offerings else [],
            "offerings": [{"pleased": one.divines_pleased, "costs": list(one.costs)} for one in offerings],
            "styles": [
                {"name": str(one.name), "text": str(one.desc).replace("_", " "), "level": one.level_required}
                for one in self.source.repo(DivinityStyleRepo).as_list
            ],
            "gods": [_god(one) for one in self.gods()],
        }


def _god(one: DivinityGod) -> dict[str, Any]:
    """One god as ``Module:Divinity`` reads it: what linking to it grants, and its blessing."""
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
