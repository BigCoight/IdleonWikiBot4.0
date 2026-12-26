"""``Module:Stamps/data.json``: every stamp by category, with its bonus by level.

The stamps are `ItemRepo` items whose type ends in ``Stamp`` (Combat, Skills,
Misc). Each carries the game's text (``+{ Base Damage``) and the curve its
``{`` stands for at each level (`StampData.bonus_curve`, the stamp's own
scaling), which ``Module:Stamps`` fills and gives a level box. The order is the
game's: the stamp's internal key (``StampA1``, ``StampB12``) by letter, then
number.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.core.wiki.upgrade_caps import cap_column
from idleonwikibot.models.items.stamp_item import StampItem
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo

#: The stamps' categories, in the order the Stamps screen shows them.
CATEGORIES = ("Combat Stamp", "Skills Stamp", "Misc Stamp")

_KEY = re.compile(r"^Stamp([A-Z])(\d+)$")


def _order(internal: str) -> tuple[str, int]:
    found = _KEY.match(internal)
    return (found.group(1), int(found.group(2))) if found else ("~", 0)


def stamp_rows(source: Source) -> dict[str, list[dict[str, Any]]]:
    """Each category's stamps: name, internal name, the game's text and its curve."""
    out: dict[str, list[dict[str, Any]]] = {kind: [] for kind in CATEGORIES}
    stamps = [(str(one.internal_name), str(one.display_name), one.specific) for one in source.repo(ItemRepo).as_list
              if isinstance(one.specific, StampItem) and str(one.specific.type) in out]
    for internal, name, stamp in sorted(stamps, key=lambda found: _order(found[0])):
        curve = stamp.stamp_data.bonus_curve
        row: dict[str, Any] = {
            "name": name.replace("_", " "),
            "internal": internal,
            "text": str(stamp.bonus or "").replace("_", " "),
            **cap_column(source, ItemRepo, internal),
        }
        drawn = fitted_curve(curve) if curve is not None else None
        if drawn is not None:
            row["curve"] = drawn
        out[str(stamp.type)].append(row)
    return out


class Stamps(Subject):
    """Every stamp by category, in the game's order.

    **No table is declared**: ``Module:Stamps`` draws its lists from these keys
    and from ``Module:ItemSources`` while the page renders, which joins each
    stamp's sources with the removals editors make; a declaration publishes
    values, and the sources are not the bot's alone to publish.
    """

    place = Place("Stamps")

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Stamps`` reads."""
        return {"stamps": stamp_rows(self.source)}
