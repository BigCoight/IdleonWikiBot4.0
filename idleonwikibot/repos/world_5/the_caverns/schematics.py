"""Kaipu's schematics: each place in his list with the building there and its price (``BuildCost``), and how many
he offers by his level (``SchematicsAvailable``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import WORKSHOP_RULES
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.world_5.the_caverns.building import (
    FlatCostApplies,
    SchematicSlot,
)
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.hole_building_repo import HoleBuildingRepo

#: The schematic rules' second argument, which neither reads.
UNREAD = bot_parameter(0, why="the schematic rules' second argument, which neither rule reads")
#: The Kaipu levels the page samples, until a fact reads where the offered schematics reach their cap.
KAIPU_LEVELS = pending(range(1, 41), why="fact: the Kaipu level where SchematicsAvailable reaches min(105, HolesBuildings.length), in workshop_rules")


class SchematicRepoRow(SchematicSlot):
    """A schematic Kaipu offers: its place, the building there, and its price (``BuildCost``)."""

    name: DisplayText | None = None
    frame: Count | None = None
    cost_resource: Count | None = None
    flat_cost: Numeric | None = None
    flat_cost_applies: FlatCostApplies | None = None
    description: DisplayText | None = None
    cost: float | None = None

    class Meta(SchematicSlot.Meta):
        #: ``BuildCost``, run on each build: the row holds the price whole. The game names no resource of the Hole.
        costs = (Cost(formula="{cost}", label="Cost", repeats=("cost_resource", "flat_cost", "flat_cost_applies")),)


class SchematicSlotRepo(Repository[SchematicSlot]):
    """Each place in Kaipu's list and the building row it names, keyed by the place."""

    slots = Across(SchematicSlot, "HolesInfo", position="position", building="BuildCost")
    place = Place("The Caverns")


class SchematicRepo(Combined[SchematicRepoRow]):
    """Each schematic Kaipu offers, in his order, with its building and its price as the screen rounds it, with no
    Lamp discount. **A building no place names is a problem**: the screen has not been told where to draw it."""

    primary = SchematicSlotRepo
    joins = (
        Join(HoleBuildingRepo, on="building", to="position", required=True),
        Join(Rule(WORKSHOP_RULES, "BuildCost", over=SchematicSlotRepo, args=("position",), arguments=(UNREAD,), shown="round", mode=Mode.AT),
             drop=("level",), rename={"value": "cost"}),
    )


class SchematicsOfferedRepo(SteppedRepo):
    """How many schematics Kaipu offers, by his level."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(WORKSHOP_RULES, "SchematicsAvailable", arguments=(UNREAD, UNREAD), mode=Mode.STEPPED)
    steps = KAIPU_LEVELS
