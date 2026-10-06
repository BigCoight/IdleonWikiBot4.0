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

The keys the unconverted ``Module:Bubba`` reads (upgrades, gifts, bonuses,
megaflesh, fills) are published beside the declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.models.world7.bubba_upgrade import BubbaUpgrade
from idleonwikibot.repos.world7.bubba_bonus_repo import BubbaBonusRepo
from idleonwikibot.repos.world7.bubba_fills_repo import BubbaFillsRepo
from idleonwikibot.repos.world7.bubba_gift_repo import BubbaGiftRepo
from idleonwikibot.repos.world7.bubba_megaflesh_repo import BubbaMegafleshRepo
from idleonwikibot.repos.world7.bubba_upgrade_repo import BubbaUpgradeRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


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


def cost_formula(position: int, one: BubbaUpgrade) -> str:
    """The cost of the upgrade at ``position``'s next level at level ``L``, before discounts: ``UpgCost``."""
    linear, start = (position + 1) ** 2, (2.4 + position / 3.65) ** position
    rule = f"{number(linear)} * L + {number(start)} * pow({number(float(one.cost_exponent))}, L)"
    return check(f"({rule}) * {number(float(one.cost_multiplier))}")


#: The Megaflesh whose ``$`` the screen fills from the Megaflesh owned: CHROMATIC
#: MEAT's 2 + (Megaflesh owned - 12) / 5, written as its curve. GLAZED HAM's is
#: the player's running total, on a line of its own, which is left out.
MEGAFLESH_FILLS = {11: "{2 + 0.2 per Megaflesh owned past 12}"}


def _without(text: str, kept: Any) -> str:
    """The game's text without the ``@``-separated lines ``kept`` refuses."""
    return "@".join(line for line in text.split("@") if kept(line))


class Bubba(Subject):
    """Bubba's upgrades, gifts, bonuses and Megaflesh."""

    upgrades = Table(
        "upgrade_rows", key="name", caption="Upgrades", max_level="max_level",
        columns=[
            col.picture('colspan="2" | Upgrade', file="BubbaUpgrade{number}.png", id="image"),
            col.plain(None, "name"),
            col.text("Effect", "effect", fill={
                "{": col.per_level(field="bonus"),
                "}": col.per_level(field="bonus", scale=0.01, before="(1 + ", after=")"),
                # An upgrade's $: a discount for those the screen draws as one, Happi
                # Boi's pats per hour, or Buyer Grin's Happiness per upgrade.
                "$": col.choose(by=Field("dollar"), kinds={
                    "discount": col.per_level(field="bonus", before="100 × (1 − 1 ÷ (1 + ", after=" ÷ 100))"),
                    "pats": col.plain(field="pats"),
                    "happiness": col.per_level(field="bonus", before="{min(1, ", after=Field("happiness_most"), then=[
                        col.per_level(field="bonus", after=Field("happiness_half")),
                        col.per_level(field="bonus", after=")}"),
                    ]),
                }),
            }, costs=col.costs(formula="cost_formula", max="max_level", note="Before discounts.")),
        ],
    )
    gifts = Table(
        BubbaGiftRepo, key="name", caption="Gifts",
        columns=[
            col.picture('colspan="2" | Gift', file="Bubba Gift {number}.png", id="image"),
            col.plain(None, "name"),
            col.text("Description", "description", fill={
                "{": col.number(field="bonus", format="%.10g"),
                "}": col.number(field="bonus", format="%.10g", scale=0.01, offset=1),
            }),
        ],
    )
    bonuses = Table(
        BubbaBonusRepo, key="index", caption="Bonuses from Bubba",
        columns=[
            col.picture("Image", file="Bubba Bonus {index}.png"),
            col.text("Bonus per Level", "bonus", fill={"{": col.number(field="bonus_per_level", format="%.10g")}),
        ],
    )
    megaflesh = Table(
        BubbaMegafleshRepo, key="shown_name", caption="Megaflesh",
        columns=[
            col.picture('colspan="2" | Megaflesh', file="Bubba Megaflesh {number}.png", id="image", link=False),
            col.name(None, "name"),
            col.text("Description", "shown_description", id="description",
                     fill={"$": col.plain(field="megaflesh_fill", bold=True)}),
        ],
    )

    def upgrade_rows(self) -> list[dict[str, Any]]:
        """Each upgrade in the market's order, with what the screen fills its marks with."""
        found = fills(self.source)
        out = []
        for at, (name, one) in enumerate(self.source.repo(BubbaUpgradeRepo).items()):
            row: dict[str, Any] = {
                "index": at, "name": name, "bonus": one.bonus, "max_level": one.max_level,
                "effect": _without(said(one.description), lambda line: "~" not in line),
                "cost_formula": cost_formula(at, one), "dollar": None, "pats": None,
                "happiness_most": None, "happiness_half": None,
            }
            if found is not None:
                if at in found["discounts"]:  # type: ignore[operator]
                    row["dollar"] = "discount"
                elif at == 1:
                    row["dollar"] = "pats"
                    row["pats"] = f"{{log₂(level) + min(level, {float(found['patsCap']):.10g}), rounded up}}"  # type: ignore[arg-type]
                elif at == 5:
                    row["dollar"] = "happiness"
                    row["happiness_most"] = f") + {float(found['happinessMost']):.10g} × "  # type: ignore[arg-type]
                    row["happiness_half"] = f" ÷ ({float(found['happinessHalf']):.10g} + "  # type: ignore[arg-type]
            out.append(row)
        return out

    def number(self, one: Any) -> int:
        """An upgrade's, a gift's or a Megaflesh's number, from 1, as its picture is named."""
        return int(one["index"] if isinstance(one, dict) else one.index) + 1

    def shown_name(self, one: Any) -> str:
        return shown_name(said(one.name))

    def shown_description(self, one: Any) -> str:
        """The Megaflesh's text without the line reporting the player's current bonus."""
        return _without(said(one.description), lambda line: not line.strip().lower().startswith("current bonus"))

    def megaflesh_fill(self, one: Any) -> str | None:
        return MEGAFLESH_FILLS.get(int(one.index))

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Bubba`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {
            "upgrades": [
                {"index": at, "name": name, "text": said(one.description), "bonus": one.bonus,
                 "maxLevel": one.max_level, "costFormula": cost_formula(at, one)}
                for at, (name, one) in enumerate(source.repo(BubbaUpgradeRepo).items())
            ],
            "gifts": [
                {"index": one.index, "name": said(one.name), "text": said(one.description), "bonus": one.bonus}
                for _key, one in source.repo(BubbaGiftRepo).items()
            ],
            "bonuses": [
                {"index": one.index, "text": said(one.bonus), "perLevel": one.bonus_per_level}
                for _key, one in source.repo(BubbaBonusRepo).items()
            ],
            "megaflesh": [
                {"index": one.index, "name": said(one.name), "text": said(one.description)}
                for _key, one in source.repo(BubbaMegafleshRepo).items()
            ],
            "fills": fills(source),
        }
