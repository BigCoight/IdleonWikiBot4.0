"""How a Farming crop evolves, grows and pays EXP, as the game's code computes it.

``_customBlock_FarmingStuffs("NextCropChance")`` multiplies the save's bonuses
by a base chance and the seed's decay to the power of the crop's place in its
seed::

    ActorEvents_623._GenINFO[68][seed] * Math.pow(SeedInfo[seed][6], crop)

**The base is one value for every seed.** The farming screen's behaviour
fills ``_GenINFO[68]`` when it starts, pushing ``SeedInfo[0][5]`` once per seed
type; ``SeedInfo[n][5]`` for any other ``n`` is not read. The reader takes the
index from ``NextCropChance``, finds that push by counting (see
:func:`core.extract.pushed.push_at`) and records the seed row and column the
pushed value is read from.

The last crop of a seed does not evolve: ``NextCropChance`` is 0 where the
crop is the seed's last (``SeedInfo[seed][3]``).

``GrowthReq`` is the seconds a crop takes::

    medal==seed ? medal_seconds * GrowthRate : seconds * Math.pow(growth, seed)

(the medal seed's time is multiplied by the growth rate its speed divides by,
so no speed bonus shortens it), and a harvest pays
``exp_base + exp_scale * seed * exp_seed ** seed * exp_crop ** crop`` EXP
before bonuses.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The farming screen's behaviour, which holds the base chances.
FARMING = "scripts.ActorEvents_623"
COLUMN = Int()
SECONDS = Number()

#: ``NextCropChance``: the seed's decay to the power of the crop, times the
#: base, the farming screen's list built per seed.
CHANCE = InBranch("FarmingStuffs", "NextCropChance", Pieces(
    (
        'pow(FarmingStuffs("NextCropChanceDENOM", CustomLists.h.SeedInfo[FarmPlot[$p][0]][$decay], 0), FarmPlot[$p][2])',
        'PixelHelperActor[$_].behaviors.getBehavior("ActorEvents_623")._GenINFO[$list][FarmPlot[$p][0]]',
    ),
    holes={"p": Code(), "decay": COLUMN, "list": Pushed(of=FARMING, code=True, shaped="this._DL1", index="index")},
))

#: ``GrowthReq``: the medal seed's seconds times the growth rate, any other's grown by the seed.
GROWTH = InBranch("FarmingStuffs", "GrowthReq", Pieces(
    ("FarmPlot[$p][0] == $medal ? FarmingStuffs(\"GrowthRate\", 0, 0) * $medal_seconds"
     " : pow($growth, FarmPlot[$p][0]) * $seconds",),
    holes={"p": Code(), "medal": Int(), "medal_seconds": SECONDS, "growth": Number(), "seconds": SECONDS},
))

#: The harvest's EXP, before its bonuses.
EXP = Pieces(
    ("giveEXP(16, (pow($exp_seed, FarmPlot[$p][0]) * pow($exp_crop, FarmPlot[$p][2]) * FarmPlot[$p][0] * $exp_scale"
     " + $exp_base) * $$$)",),
    holes={"p": Code(), "exp_seed": Number(), "exp_crop": Number(), "exp_scale": SECONDS, "exp_base": SECONDS},
    anchor=Name("_customBlock_giveEXP"),
)

#: The screen builds that list from one cell of each seed's row.
BASE = Pieces(
    ("this._DN1 = CustomLists.h.SeedInfo[$seed][$column]", "this._DL1.push(this._DN1)"),
    holes={"seed": COLUMN, "column": COLUMN},
    anchor=Screen(named=FARMING),
)


def _record(parts: dict[str, Json]) -> Record:
    """``{"base", "decay_column", "medal_seed", "medal_seconds", "seconds", "growth", "exp"}``."""
    growth, exp = table(parts, "growth"), table(parts, "exp")
    return {
        "base": {"index": table(parts, "chance")["index"], **table(parts, "base")},
        "decay_column": table(parts, "chance")["decay"],
        "medal_seed": growth["medal"],
        "medal_seconds": growth["medal_seconds"],
        "seconds": growth["seconds"],
        "growth": growth["growth"],
        "exp": {"base": exp["exp_base"], "scale": exp["exp_scale"], "seed": exp["exp_seed"], "crop": exp["exp_crop"]},
    }


class Base(Model):
    """``CropRulesRecord.base``."""

    index: int
    seed: int
    column: int


class Exp(Model):
    """``CropRulesRecord.exp``."""

    base: float
    scale: float
    seed: float
    crop: float


class CropRulesRecord(Model):
    """The ``crop_rules`` record."""

    base: Base
    decay_column: int
    medal_seed: int
    medal_seconds: float
    seconds: float
    growth: float
    exp: Exp


CROP_RULES = Fact(
    name="crop_rules",
    at=WHOLE_FILE,
    about="how a Farming crop evolves, grows and pays EXP",
    read=Join({"base": BASE, "chance": CHANCE, "growth": GROWTH, "exp": EXP}, record=_record),
    gives=CropRulesRecord,
    place=Place("Farming"),
)
