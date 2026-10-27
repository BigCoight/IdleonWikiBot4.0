"""The Gaming superbits: each one's text and whether it can be bought."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants.world_5.gaming import UNBUYABLE
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit import (
    GamingSuperbit,
)
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_place_repo import (
    GamingSuperbitPlaceRepo,
)
from idleonwikibot.subjects._core.shared import without_phrases

#: The power of ten from which a Superbit is a placeholder nobody can buy.


#: What the Superbits screen fills from a save: cut to the end of the line.
TOTALS = ("Total bonus", "Total Bonus")


def superbit_text(text: str) -> str:
    """A Superbit's text without its save-filled running total and count."""
    return " ".join(without_phrases(text.replace("(})", ""), TOTALS).split())


def superbits(source: Source) -> list[dict[str, Any]]:
    bits = source.repo(GamingSuperbit)
    rows = []
    for at, one in enumerate(bits.as_list):
        place = bits.part(one, GamingSuperbitPlaceRepo)
        if int(one.cost_exponent) >= UNBUYABLE or place is None:
            continue
        rows.append({"index": at, "page": place.page, "row": place.row, "column": place.column,
                     "name": spaced(one.name).replace("|", " "), "text": superbit_text(spaced(one.description)),
                     "cost": float(one.cost_mantissa) * 10 ** int(one.cost_exponent)})
    return rows
