"""``Module:Killroy/data.json``: Killroy's Skull Shop, room upgrades and Killroy Prime.

- **Shop** (`KillroySkullShopRepo`): each offer's tier and what opens it, its
  price, the game's text, the items it drops with their shares, and its bonus:
  the range the shop prints it over, the curve of the printed figure, and each
  function that uses it with what it takes. **A reader that applies another
  figure than the shop prints is published as the game has it**, with the
  figure it does apply; the page states both.
- **Rooms** (`KillroyRoomUpgradeFacts`): each upgrade's name, picture, the runs
  that unlock it, its formula with a key to its symbols, and its numbers.
- **Prime** (`KillroyPrimeFacts`): the kills that reach each percent of Killroy
  Prime's damage bonus, and the percent damage takes of it.

Each is a data-only table: ``Module:Killroy`` draws all three itself, over
the rows, with the notes on Data:Killroy Notes.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_2.killroy.skull_shop.killroy_skull_shop_offer import (
    KillroyShopBonus,
    KillroySkullShopOffer,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.killroy.killroy_prime_facts import KillroyPrimeFacts
from idleonwikibot.repos.world_2.killroy.killroy_room_upgrade_facts import (
    KillroyRoomUpgradeFacts,
)
from idleonwikibot.repos.world_2.killroy.killroy_shop_limit_record_facts import (
    KillroyShopLimitRecordFacts,
)
from idleonwikibot.repos.world_2.killroy.skull_shop.killroy_skull_shop_repo import (
    KillroySkullShopRepo,
)

#: Decimal places a worked figure is kept to: ``100 * 0.29`` is ``28.999999999999996``.
PLACES = bot_parameter(9, why="decimal places a worked figure is kept to, against float error")


def curve(bonus: KillroyShopBonus) -> str:
    """The printed figure's curve in ``L``, the purchases: ``1 + 1.3 · L / (200 + L)``."""
    base, gain = bonus.base / bonus.divisor, bonus.gain / bonus.divisor
    lead = f"{figure(base)} + " if base else ""
    scale = "" if gain == 1 else f"{figure(gain)} · "
    return f"{lead}{scale}L / ({figure(bonus.half)} + L)"


def shop_bonus(bonus: KillroyShopBonus) -> dict[str, Any]:
    return {
        "mark": bonus.mark,
        "unit": bonus.unit,
        "from": bonus.base / bonus.divisor,
        "to": bonus.cap / bonus.divisor,
        "curve": curve(bonus),
        "rounding": bonus.rounding,
        "text": spaced(bonus.text, joined=True) if bonus.text else None,
        "firstLine": spaced(bonus.first_line, joined=True) if bonus.first_line else None,
        "textFrom": bonus.text_from,
        "purchaseChance": bonus.purchase_chance,
        "rollWhileBelow": bonus.roll_while_below,
        "examplePurchases": bonus.example_purchases,
        "exampleShown": bonus.example_shown,
        "disagrees": bonus.disagrees,
        "readers": [
            {
                "place": one.place,
                "term": one.term,
                "sum": one.sum,
                "reading": str(one.reading),
                "applied": one.example_applied,
                "capApplied": one.cap_applied,
            }
            for one in bonus.readers
        ],
    }


def offer_row(source: Source, offer: KillroySkullShopOffer) -> dict[str, Any]:
    limit = source.repo(KillroyShopLimitRecordFacts).row()
    return {
        "offer": offer.offer,
        "tier": offer.tier,
        "unlockedBy": offer.unlocked_by,
        "unlockedAt": offer.unlocked_at,
        "price": offer.price,
        "text": spaced(offer.description, joined=True),
        "quantity": offer.quantity,
        "rewards": [{"item": source.item_name(one.item), "share": one.share} for one in offer.rewards],
        "bonus": shop_bonus(offer.bonus) if offer.bonus else None,
        # How many the shop sells a week, where it limits them (`killroy_shop_limits`).
        "weeklyLimit": limit.limit if limit is not None and limit.offer == offer.offer else None,
    }


def shop(source: Source) -> list[dict[str, Any]]:
    return [offer_row(source, one) for one in source.repo(KillroySkullShopRepo).as_list]


def rooms(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "position": one.position,
            "slot": one.slot,
            "name": one.name,
            "picture": one.picture,
            "runs": one.runs_to_unlock,
            "kind": one.kind,
            "formula": one.formula,
            "terms": [
                {"symbol": term.symbol, "means": term.means, "runAt": term.run_at} for term in one.terms
            ],
            "needsLevel": one.needs_level,
            "atLevelOne": one.at_level_one,
            "perLevel": one.per_level,
            "capLevel": one.cap_level,
            "drops": [{"item": source.item_name(drop.item), "share": drop.share} for drop in one.drops],
            "cycle": [source.item_name(item) for item in one.item_cycle],
            "offered": one.offered,
        }
        for one in source.repo(KillroyRoomUpgradeFacts).as_list
    ]


def prime(source: Source) -> list[dict[str, Any]]:
    return [
        {"percent": one.percent, "kills": one.kills_required, "damage": whole(round(one.damage_percent, PLACES))}
        for one in source.repo(KillroyPrimeFacts).as_list
    ]


#: Killroy Prime's percent at ``L`` total kills (the game's ``KillroyDMG``), and the
#: damage it adds, which counts the percent up to 200.
PRIME_FORMULA = check("floor(pow(L, 0.4))")
PRIME_DAMAGE_FORMULA = check("min(2, floor(pow(L, 0.4)) / 100)")


class Killroy(Subject):
    """Killroy's Skull Shop, room upgrades and Killroy Prime: data-only tables,
    each drawn by ``Module:Killroy`` itself."""

    place = Place("Killroy")

    shop = Table("shop_rows", key="offer", notes=False)
    rooms = Table("room_rows", key="slot", notes=False)
    # ``values``: Killroy Prime's percent and the damage it adds at ``L`` total kills.
    prime = Table("prime_rows", key="kills", notes=False, values="prime_values")

    def shop_rows(self) -> list[dict[str, Any]]:
        return shop(self.source)

    def room_rows(self) -> list[dict[str, Any]]:
        return rooms(self.source)

    def prime_rows(self) -> list[dict[str, Any]]:
        return prime(self.source)

    def prime_values(self) -> dict[str, str]:
        return {"percent": PRIME_FORMULA, "damage": PRIME_DAMAGE_FORMULA}
