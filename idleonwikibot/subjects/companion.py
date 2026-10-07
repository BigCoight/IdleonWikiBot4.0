"""``Module:Companion/data.json``: every companion the game has released."""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.companion_repo import CompanionRepo
from idleonwikibot.subjects.shared import name_key

#: What the game writes as a companion's bonus for a row it has not released.
#: The developer's own sentence, and a better answer than anything derived.
SHELVED = "Not officially in the game and may never be"


#: What the game writes for a companion Pet Mart+ does not sell. Not a price:
#: the seven rows carrying it are Glunko Supreme and the six Champion tiers,
#: none of which the shop offers.
NOT_FOR_SALE = 9999


def companion_rows(source: Source) -> list[dict[str, Any]]:
    """Every companion the game has released, in the game's own order.

    **The shelved rows are left out.** 81 of the 175 carry the developer's own
    sentence saying they are not in the game, and publishing those would put
    companions on the wiki that nobody can obtain.
    """
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(CompanionRepo).items():
        if _said(one.desc) == SHELVED:
            continue
        rows.append(
            {
                "name": str(one.display_name or key),
                "nameKey": name_key(str(one.display_name or key)),
                "internalName": key,
                "order": one.order,
                "effect": _said(one.desc),
                "bonus": one.bonus,
                "effectUpgraded": _said(one.desc2),
                "bonusUpgraded": one.bonus2,
                "recycleCrystals": one.recycle_crystals,
                "tournamentPower": one.tournament_power,
                "tournamentPowerPlus": one.tournament_power_plus,
                "upgradeCost": _cost(one.upgrade_cost),
                "group": one.group,
                "groupOrder": one.pool,
                "band": one.band,
                "chances": one.chances,
                "bundle": one.bundle,
            }
        )
    rows.sort(key=lambda row: row["order"] if row["order"] is not None else -1)
    return rows


def _said(text: object) -> str:
    """One of the game's strings as a reader sees it.

    Two substitutions, both of them the game's own spelling rather than this
    project's.
    The underscore is the game's space. **The brace is the game's plus**: it
    writes ``{5% All Skill Efficiency`` where the wiki writes ``+5%``, and the
    number is already in the string -- checked against the ``bonus`` field on
    every row that starts with one, where **23 of 26 agree**. So it is not a
    slot to fill, which is what the brace means in a talent's description; here
    filling it would write the number twice.

    Nothing here touches ``}``: **no companion string contains one.**
    """
    return str(text).replace("_", " ").replace("{", "+")


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The companion data page, warning and all.

    JSON takes no comments, so the warning is a field. It leads the object so a
    person opening the page reads it before the rows.
    """
    rows = companion_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "companions": len(rows),
        },
        "companions": rows,
    }


def _cost(cost: int | None) -> int | None:
    """What upgrading a companion costs, or None where it cannot be bought.

    **A sentinel is not a price.** Seven rows carry 9999, and publishing it
    would put a cost on the page for companions Pet Mart+ does not sell.
    """
    return None if cost == NOT_FOR_SALE else cost


class Companion(Subject):
    """``Module:Companion/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Companion`` draws them itself."""

    companions = Table("_companions_rows", key="name", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _companions_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["companions"])

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
