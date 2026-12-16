"""``Module:Caverns/data.json``: every Caverns table, each over its repository."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_5.the_caverns.monuments.made_monument import (
    MonumentRewardLine,
)
from idleonwikibot.repos.world_5.the_caverns import index as the_caverns
from idleonwikibot.repos.world_5.the_caverns.monuments.bravery_sword_repo import (
    BraverySwordRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_chest_repo import (
    MonumentChestRepo,
)
from idleonwikibot.subjects.world_5.bravery_sword import BraverySwordCalculator
from idleonwikibot.subjects.world_5.monument_chest import MonumentChestCalculator
from idleonwikibot.views.plumbing.bonus_index.bonus_display import stacking_words

#: How far each sampled table runs, as the article numbers its rows, where the game sets no end.
VILLAGER_LEVELS = d.page_rows(1, 200, why="Module:Caverns lists villager levels 1 to 199; VillagerExpREQ grows without a top level")
LAYERS = d.page_rows(1, 41, why="Module:Caverns lists layers 1 to 40; MotherlodeEffBase and TotalOreREQ go on past any layer")
WELL_OPALS = d.page_rows(1, 19, why="Module:Caverns lists the first 18 opals; WellOpal_cost has no last opal")
HOUND_OPALS = d.page_rows(1, 51, why="Module:Caverns lists the first 50 hound opals; HoundNextOpalScoreReq has no last opal")
BRAVERY_WAVES = d.page_rows(1, 101, why="Module:Caverns lists waves 1 to 100; Bravery_MonsterHP has no last wave")
BELL_PINGS = d.page_rows(0, 30, why="Module:Caverns lists the first 30 pings; BellEXPreq has no last ping")
GLOOMIE_OPALS = d.page_rows(0, 21, why="Module:Caverns lists Gloomie opals 0 to 20; MushKillsLeft and MonarchHP have no last opal")
LAMP_WISHES = d.page_rows(0, 21, why="Module:Caverns lists wish counts 0 to 20; LampWishCost has no last count, wish 0's cost staying 999999 from 11")


class RewardShown(d.Shown[MonumentRewardLine]):
    """A monument's reward as its card writes it, with how it stacks."""

    bonus: str
    decays: bool
    value: float
    curve: LevelCurve | None = None
    wave: int | None = None
    stacks: str = ""

    @classmethod
    def of(cls, one: MonumentRewardLine, source: Source, **given: object) -> RewardShown:
        return super().of(one, source, bonus=spaced(one.bonus), stacks=stacking_words(one))


class MonumentShown(d.Shown[the_caverns.MadeMonument]):
    """A made monument's rewards, each with how it stacks."""

    rewards: list[RewardShown]


class Caverns(d.Subject):
    """``Module:Caverns/data.json``'s tables, data only: ``Module:Caverns`` draws them itself."""

    place = d.Place("The Caverns")
    table_notes = False

    villagers = d.Table(d.Sampled((the_caverns.VillagerExpRepo,), VILLAGER_LEVELS), key="key")
    layers = d.Table(d.Sampled((the_caverns.LayerEfficiencyRepo, the_caverns.LayerResourceRepo), LAYERS, offset=1), key="key")
    caverns = d.Table(the_caverns.LayeredCavernRepo, key="index")
    monuments = d.Table(the_caverns.MadeMonumentRepo, key="name", row=MonumentShown)
    schematics = d.Table(the_caverns.SchematicRepo, key="position")
    cove = d.Table(the_caverns.Cove, key="index")
    studies = d.Table(the_caverns.Study, key="index")
    gambit = d.Table(the_caverns.Gambit, key="index")
    sediments = d.Table(the_caverns.WellSedimentRepo, key="index")
    bellActions = d.Table(the_caverns.BellActionRepo, key="index", order="index")  # noqa: N815 - the module's name for the table
    bellMethods = d.Table(the_caverns.BellMethodRepo, key="index")  # noqa: N815 - the module's name for the table
    bellBonuses = d.Table(the_caverns.BellBonusRepo, key="index")  # noqa: N815 - the module's name for the table
    amplifiers = d.Table(the_caverns.Amplifier, key="index")
    measurements = d.Table(the_caverns.Measurement, key="index")
    lamp = d.Table(the_caverns.Lamp, key="name")
    justiceCases = d.Table(the_caverns.JusticeCases, key="index")  # noqa: N815 - the module's name for the table
    justiceChanges = d.Table(the_caverns.JusticeLooseChangeRepo, key="at")  # noqa: N815 - the module's name for the table

    well_opals = d.Values(d.Sampled((the_caverns.WellOpalCostRepo,), WELL_OPALS, offset=1), under="grids.wellOpals")
    hound_opals = d.Values(d.Sampled((the_caverns.HoundOpalScoreRepo,), HOUND_OPALS, offset=1), under="grids.houndOpals")
    bravery_waves = d.Values(d.Sampled((the_caverns.BraveryWaveHpRepo,), BRAVERY_WAVES, offset=1), under="grids.braveryWaves")
    bell_pings = d.Values(d.Sampled((the_caverns.BellPingCostRepo,), BELL_PINGS), under="grids.bellPings")
    gloomie_opals = d.Values(d.Sampled((the_caverns.GloomieKillsRepo, the_caverns.MonarchHpRepo), GLOOMIE_OPALS), under="grids.gloomieOpals")
    amp_multi = d.Values(d.Sampled((the_caverns.AmpMultiRepo,)), under="grids.ampMulti")
    schematics_offered = d.Values(d.Sampled((the_caverns.SchematicsOfferedRepo,)), under="grids.schematicsOffered")
    harp_notes = d.Values(d.Sampled((the_caverns.HarpNoteCostRepo,)), under="grids.harpNotes")
    jar_costs = d.Values(d.Sampled((the_caverns.JarCostRepo,)), under="grids.jarCosts")
    fountain = d.Values(the_caverns.Fountain, group="group", order=("group", "unlocked_by", "index"))
    fountain_bars = d.Values(the_caverns.FountainBarFills)
    lamp_costs = d.Values(d.Sampled((the_caverns.LampWishCostStepRepo,), LAMP_WISHES), under="grids.lampCosts")
    lamp_cost_curves = d.Values(the_caverns.LampWishCostFacts)
    harp_strings = d.Values(the_caverns.HarpStringRepo, under="harp.strings")
    harp_rules = d.Values(the_caverns.HarpRulesRecordFacts, under="harp.rules", one=True)
    jars = d.Values(the_caverns.JarTypeRepo, under="jars.jars")
    jar_collectibles = d.Values(the_caverns.JarCollectible, under="jars.collectibles")
    jar_rupies = d.Values(the_caverns.JarRupieRepo, under="jars.rupies")
    bell_odds = d.Values(the_caverns.BellMethodOddsRecordFacts, one=True)
    bravery_lines = d.Values(the_caverns.BraveryScriptRepo, one=True)
    justice_endings = d.Values(the_caverns.JusticeEndingFacts, key="kind")
    majiks = d.Values(the_caverns.Majik, group="group")
    braverySword = d.Values(BraverySwordRepo, row=BraverySwordCalculator)  # noqa: N815 - the module's name for the table
    monumentChests = d.Values(MonumentChestRepo, row=MonumentChestCalculator)  # noqa: N815 - the module's name for the table
