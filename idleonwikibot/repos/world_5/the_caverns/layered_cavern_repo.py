"""The layered caverns, and what each next layer needs (``MotherlodeEffBase``) and takes (``TotalOreREQ``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import CAVERN_RULES
from idleonwikibot.models.world_5.the_caverns.layered_cavern import LayeredCavern
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

#: The share of ``MotherlodeEffBase`` the layer screen draws as the efficiency needed.
SHOWN_EFFICIENCY = pending(0.25, why="fact: the layer screen's NotateNumber(.25 * MotherlodeEffBase)")


class LayeredCavernRepo(Repository[LayeredCavern]):
    """One row per layered cavern, keyed by its number: the screen's efficiency label, the item a layer drops
    and the word a layer is numbered with."""

    caverns = Across(LayeredCavern, "HolesInfo", position="index", fixed={"shown_efficiency": SHOWN_EFFICIENCY},
                     efficiency="MotherlodeEfficiencies", drop="MotherlodeDrops", layer="MotherlodeLayers")
    place = Place("The Caverns", plumbing=True)


class LayerEfficiencyRepo(SteppedRepo):
    """The efficiency each cavern's next layer needs, by the layers cleared."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "MotherlodeEffBase", over=LayeredCavernRepo, args=("index",), mode=Mode.STEPPED)


class LayerResourceRepo(SteppedRepo):
    """The resource each cavern's next layer takes, by the layers cleared, as the screen rounds it."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(CAVERN_RULES, "TotalOreREQ", over=LayeredCavernRepo, args=("index",), shown="round", mode=Mode.STEPPED)
