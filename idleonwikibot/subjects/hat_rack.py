"""``Module:HatRack/data.json``: the hats the Hat Rack takes, and its rules.

- **Hats** (`HatRackHatRepo`): each hat the rack takes, in the game's order, and the stats and
  bonuses it gives there before the rack's multiplier.
- **Rules** (`HatRackRulesView`): one row, the multiplier's terms, the map whose portal unlocks the
  rack and what each of the four other terms of its count is; ``Module:HatRack``'s calculator reads them.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.hat_rack.hat_rack_hat_repo import HatRackHatRepo
from idleonwikibot.repos.world_3.hat_rack.hat_rack_page_views import HatRackRulesView


class HatRack(Subject):
    """``Module:HatRack/data.json``'s hats table and rules, data only: ``Module:HatRack`` lays them out."""

    place = Place("Hat Rack")
    table_notes = False

    hats = Table(
        HatRackHatRepo, key="item",
        fields=("display_name", "weapon_power", "strength", "agility", "wisdom", "luck", "defence",
                "bonus1_value", "bonus1_words", "bonus2_value", "bonus2_words"),
        files={"picture_file": "{display_name}.png"},
    )
    rules = Values(HatRackRulesView)
