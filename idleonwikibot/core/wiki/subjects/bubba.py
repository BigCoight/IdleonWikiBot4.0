"""``Module:Bubba/data.json``: Bubba's upgrades, gifts and the bonuses he gives.

- **Upgrades** (`BubbaUpgradeRepo`): name, the game's text, the bonus per
  level the text's `{` stands for, its most levels, and the cost of a level as a
  formula on ``L`` (``costFormula``, in the calculator gadget's language): the
  game's ``UpgCost`` before the player's discounts,
  ``((t + 1)² × L + (2.4 + t ÷ 3.65)^t × growth^L) × multiplier`` at position ``t``.
- **Gifts** (`BubbaGiftRepo`): name, the game's text, and the amount its `{`
  or `}` stands for.
- **Bonuses** (`BubbaBonusRepo`): the rest-of-game bonus and its amount per
  level.
- **Megaflesh** (`BubbaMegafleshRepo`): name and the game's text.

Every text is the game's own, marks and all; `Module:Bubba` fills them.
"""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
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


def bubba_data(source: Source, version: str) -> DataPage:
    """Bubba's upgrades, gifts, bonuses and Megaflesh."""
    upgrades = [
        {"index": at, "name": name, "text": said(one.description), "bonus": one.bonus,
         "maxLevel": one.max_level, "costFormula": cost_formula(at, one)}
        for at, (name, one) in enumerate(source.repo(BubbaUpgradeRepo).items())
    ]
    gifts = [
        {"index": one.index, "name": said(one.name), "text": said(one.description), "bonus": one.bonus}
        for _key, one in source.repo(BubbaGiftRepo).items()
    ]
    bonuses = [
        {"index": one.index, "text": said(one.bonus), "perLevel": one.bonus_per_level}
        for _key, one in source.repo(BubbaBonusRepo).items()
    ]
    megaflesh = [
        {"index": one.index, "name": said(one.name), "text": said(one.description)}
        for _key, one in source.repo(BubbaMegafleshRepo).items()
    ]
    payload: dict[str, Any] = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": upgrades,
        "gifts": gifts,
        "bonuses": bonuses,
        "megaflesh": megaflesh,
        "fills": fills(source),
    }
    return DataPage(
        title="Module:Bubba/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Bubba-data.json",
    )
