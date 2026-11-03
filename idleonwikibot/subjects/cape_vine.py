"""``Module:CapeVine/data.json``: the capes the Cape Vine takes, and its rules.

- **Capes** (`CapeVineCapeRepo`): each cape the vine takes, in the game's order, the stats and
  bonuses it gives there before the vine's multiplier, and whether the vine takes it on its own.
- **Rules** (`CapeVineRulesView`): one row, the multiplier's terms, the golden vines, the map whose
  portal unlocks the vine and the companion that adds to the count; ``Module:CapeVine``'s
  calculator reads them, and a generated note where the code keeps only the last cape's stats.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.effect_notes import LastOnlyNote
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.cape_vine.cape_vine_cape_repo import CapeVineCapeRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_page_views import CapeVineRulesView


class CapeVine(Subject):
    """``Module:CapeVine/data.json``'s capes table and rules, data only: ``Module:CapeVine`` lays them out."""

    place = Place("Cape Vine")
    table_notes = False

    capes = Table(
        CapeVineCapeRepo, key="item",
        fields=("display_name", "weapon_power", "strength", "agility", "wisdom", "luck", "defence",
                "bonus1_value", "bonus1_words", "bonus2_value", "bonus2_words", "auto_deposit"),
        files={"picture_file": "{display_name}.png"},
    )
    rules = Values(CapeVineRulesView, row=LastOnlyNote)
