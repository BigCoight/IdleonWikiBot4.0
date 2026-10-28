"""What an Organic Label does to the Exotic Market upgrade it is put on.

``Spelunk[50]`` lists the labelled upgrades. Two branches of ``FarmingStuffs``
read it:

- ``ExoticBonusQTY``: a labelled upgrade's bonus is multiplied (``bonus``)::

      D.contains(Spelunk[50], i) && (DNSM.ExoticFarmBon[i] = 2 * DNSM.ExoticFarmBon[i])

- ``ExoticLVQTY``: the levels one purchase gives a labelled upgrade are
  multiplied before they are rounded up (``levels``)::

      D.contains(Spelunk[50], i) ? Math.ceil(1.5 * (...)) : Math.ceil(...)

How many labels a player holds is the ``MenagerieStuff.OrganicLabelOwned``
stat, named in ``overrides/names/stat_names.toml``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models.plumbing.rules.organic_labels import OrganicLabels
from idleonwikibot.repos._core.places import Place

#: The labelled upgrade's bonus, multiplied where its list holds it.
BONUS = InBranch("FarmingStuffs", "ExoticBonusQTY", Pieces(
    ("engine.contains(Spelunk[$list], i) && (DNSM.h.ExoticFarmBon[i] = $bonus * DNSM.h.ExoticFarmBon[i])",),
    holes={"list": Int(), "bonus": Number()},
))

#: The levels a purchase gives, multiplied before rounding up where the list holds the upgrade.
LEVELS = InBranch("FarmingStuffs", "ExoticLVQTY", Pieces(
    ("engine.contains(Spelunk[$list], i) ? ceil($levels * $_ * $_ * $_) : ceil($_)",),
    holes={"list": Int(), "levels": Number()},
))



def _record(parts: dict[str, Json]) -> Record:
    """The list both branches read, and each multiplier.

    Raises:
        FactNotFound: If the branches read different lists.
    """
    bonus, levels = table(parts, "bonus"), table(parts, "levels")
    if bonus["list"] != levels["list"]:
        raise FactNotFound(f"the bonus reads Spelunk[{bonus['list']}], the levels Spelunk[{levels['list']}]")
    return {"list": bonus["list"], "bonus": bonus["bonus"], "levels": levels["levels"]}


ORGANIC_LABELS = Fact(
    name="organic_labels",
    at=WHOLE_FILE,
    about="what an Organic Label does to the Exotic Market upgrade it is put on",
    read=Join({"bonus": BONUS, "levels": LEVELS}, record=_record),
    gives=OrganicLabels,
    place=Place("Rules"),
)
