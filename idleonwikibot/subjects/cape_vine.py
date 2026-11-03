"""``Module:CapeVine/data.json``: the capes the Cape Vine takes, and its rules.

- **Capes** (`CapeVineCapeRepo`): each cape the vine takes, in the game's order, the stats and
  bonuses it gives there before the vine's multiplier, and whether the vine takes it on its own.
- **Rules** (`CapeVineRulesView`): one row, the multiplier's terms, the golden vines, the map whose
  portal unlocks the vine and the companion that adds to the count; ``Module:CapeVine``'s
  calculator reads them.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.cape_vine.cape_vine_cape_repo import CapeVineCapeRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_page_views import CapeVineRulesView


class CapeVine(Subject):
    """``Module:CapeVine/data.json``'s values, data only: ``Module:CapeVine`` draws them itself."""

    place = Place("Cape Vine")
    table_notes = False

    capes = Values(CapeVineCapeRepo)
    rules = Values(CapeVineRulesView)
