"""``Module:Bubba/data.json``: Bubba's upgrades, gifts, the bonuses he gives and his Megaflesh.

- **Upgrades** (`BubbaUpgradeRepo`): each upgrade's picture, name and the
  game's text without its running-total lines, its `{` and `}` per level and
  its `$` as the screen fills it (a discount, Happi Boi's pats per hour, Buyer
  Grin's Happiness), and the cost of a level as a formula on ``L`` in the
  calculator gadget's language: the game's ``UpgCost`` before the player's
  discounts, ``((t + 1)² × L + (2.4 + t ÷ 3.65)^t × growth^L) × multiplier`` at
  position ``t``.
- **Gifts** (`BubbaGiftRepo`): picture, name, and the game's text with its `{`
  or `}` filled.
- **Bonuses** (`BubbaBonusRepo`): the rest-of-game bonus and its amount per
  level.
- **Megaflesh** (`BubbaMegafleshRepo`): picture, name and the game's text
  without the line reporting the player's current bonus.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world_3.bubba.bubba_cost_rule import BUBBA_COST
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_3.bubba.bubba_upgrade import BubbaUpgrade
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.bubba.bubba_bonus_repo import BubbaBonusRepo
from idleonwikibot.repos.world_3.bubba.bubba_fills_repo import BubbaFillsRepo
from idleonwikibot.repos.world_3.bubba.bubba_gift_repo import BubbaGiftRepo
from idleonwikibot.repos.world_3.bubba.bubba_megaflesh_repo import BubbaMegafleshRepo
from idleonwikibot.repos.world_3.bubba.bubba_upgrade_repo import BubbaUpgradeRepo


def fills(source: Source) -> dict[str, object] | None:
    """What the screen fills Happi Boi's, Buyer Grin's and the discounts' ``$`` with, from the game's code."""
    found = source.repo(BubbaFillsRepo).by_key.get("bubba")
    if found is None:
        return None
    return {
        "patsCap": found.pats_cap,
        "happinessMost": found.happiness_most,
        "happinessHalf": found.happiness_half,
        "discounts": found.discounts,
    }


#: ``UpgCost``, read with an upgrade's level as ``L``.
COST = CostRead(BUBBA_COST, "UpgCost", "Bubba[1][t]")

#: Every discount ``UpgCost`` reads, at none: the published cost is the price before them.
NO_DISCOUNTS: dict[str, object] = {
    'Minehead("BonusQTY",5,0)': 0,
    'Bubbastuff("TotUpgBonus",4,0)': 0,
    'Bubbastuff("TotUpgBonus",18,0)': 0,
    'Bubbastuff("TotUpgBonus",26,0)': 0,
    'Bubbastuff("CharismaBonus",1,0)': 0,
    'MenagerieStuff("BubbaCheapener",t,0)': 1,
    # Event shop purchases (``EventShopOwned``, 1.24 on), whichever the rule reads: none bought.
    "Summoning(...)": lambda *_: 0,
}


def cost_formula(source: Source, position: int, one: BubbaUpgrade) -> str:
    """The cost of the upgrade at ``position``'s next level at level ``L``, before discounts: ``UpgCost``."""
    upgrade = {position: {1: float(one.cost_multiplier), 2: float(one.cost_exponent)}}
    bindings = {**NO_DISCOUNTS, "CustomLists": {"h": {"BubbaUpg": upgrade}}}
    return COST.price(source, [position, 0], bindings, int(one.max_level)).formula


MEGAFLESH_FILLS = {11: "{2 + 0.2 per Megaflesh owned past 12}"}


def _without(text: str, kept: Any) -> str:
    """The game's text without the ``@``-separated lines ``kept`` refuses."""
    return "@".join(line for line in text.split("@") if kept(line))


class Bubba(Subject):
    """Bubba's upgrades, gifts, bonuses and Megaflesh."""

    place = Place("Bubba")

    upgrades = Table("upgrade_rows", key="name", caps=(BubbaUpgradeRepo, "name"), files={"image_file": "BubbaUpgrade{number}.png"})
    gifts = Table(
        BubbaGiftRepo,
        key="name",
        fields=("description", "bonus"),
        files={"image_file": "Bubba Gift {number}.png"},
    )
    bonuses = Table(
        BubbaBonusRepo,
        key="index",
        fields=("bonus", "bonus_per_level"),
        files={"image_file": "Bubba Bonus {index}.png"},
    )
    megaflesh = Table(
        BubbaMegafleshRepo,
        key="shown_name",
        fields=("name", "shown_description", "megaflesh_fill"),
        files={"image_file": "Bubba Megaflesh {number}.png"},
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade in the market's order, with what the screen fills its marks with."""
        found = fills(self.source)
        out = []
        for at, (name, one) in enumerate(self.source.repo(BubbaUpgradeRepo).items()):
            row: dict[str, Any] = {
                "index": at, "name": name, "bonus": one.bonus, "max_level": one.max_level,
                "effect": _without(spaced(one.description), lambda line: "~" not in line),
                "cost_formula": cost_formula(self.source, at, one), "dollar": None, "pats": None,
                "happiness_most": None, "happiness_half": None,
            }
            if found is not None:
                if at in found["discounts"]:  # type: ignore[operator]
                    row["dollar"] = "discount"
                elif at == 1:
                    row["dollar"] = "pats"
                    row["pats"] = f"{{log₂(level) + min(level, {figure(float(found['patsCap']))}), rounded up}}"  # type: ignore[arg-type]
                elif at == 5:
                    row["dollar"] = "happiness"
                    row["happiness_most"] = f") + {figure(float(found['happinessMost']))} × "  # type: ignore[arg-type]
                    row["happiness_half"] = f" ÷ ({figure(float(found['happinessHalf']))} + "  # type: ignore[arg-type]
            out.append(row)
        return out

    def number(self, one: Any) -> int:
        """An upgrade's, a gift's or a Megaflesh's number, from 1, as its picture is named."""
        return int(one["index"] if isinstance(one, dict) else one.index) + 1

    def shown_name(self, one: Any) -> str:
        return shown_name(spaced(one.name))

    def shown_description(self, one: Any) -> str:
        """The Megaflesh's text without the line reporting the player's current bonus."""
        return _without(spaced(one.description), lambda line: not line.strip().lower().startswith("current bonus"))

    def megaflesh_fill(self, one: Any) -> str | None:
        return MEGAFLESH_FILLS.get(int(one.index))
