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

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import behaviour_prototype
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import push_at
from idleonwikibot.facts.shapes.anchors import Name, canonical_of
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pattern import matches, pattern
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model

#: The farming screen's behaviour, which holds the base chances.
FARMING = "scripts.ActorEvents_623"
COLUMN = Int(0, 99)
SECONDS = Number(0, 1e9)

#: ``NextCropChance``: the seed's decay to the power of the crop, times the base.
CHANCE = InBranch("FarmingStuffs", "NextCropChance", Pieces(
    (
        'pow(FarmingStuffs("NextCropChanceDENOM", CustomLists.h.SeedInfo[FarmPlot[$p][0]][$decay], 0), FarmPlot[$p][2])',
        'PixelHelperActor[$_].behaviors.getBehavior("ActorEvents_623")._GenINFO[$index][FarmPlot[$p][0]]',
    ),
    holes={"p": Code(), "decay": COLUMN, "index": Int(0, 999)},
))

#: ``GrowthReq``: the medal seed's seconds times the growth rate, any other's grown by the seed.
GROWTH = InBranch("FarmingStuffs", "GrowthReq", Pieces(
    ("FarmPlot[$p][0] == $medal ? FarmingStuffs(\"GrowthRate\", 0, 0) * $medal_seconds"
     " : pow($growth, FarmPlot[$p][0]) * $seconds",),
    holes={"p": Code(), "medal": Int(0, 99), "medal_seconds": SECONDS, "growth": Number(0, 100), "seconds": SECONDS},
))

#: The harvest's EXP, before its bonuses.
EXP = Pieces(
    ("giveEXP(16, (pow($exp_seed, FarmPlot[$p][0]) * pow($exp_crop, FarmPlot[$p][2]) * FarmPlot[$p][0] * $exp_scale"
     " + $exp_base) * $$$)",),
    holes={"p": Code(), "exp_seed": Number(0, 100), "exp_crop": Number(0, 100), "exp_scale": SECONDS, "exp_base": SECONDS},
    anchor=Name("_customBlock_giveEXP"),
)

#: In the loop before the list is kept: the one cell read, and its push per seed.
READ_ONCE = "this._DN1 = CustomLists.h.SeedInfo[$seed][$column]"
PUSHED = "this._DL1.push(this._DN1)"


def read_base(root: Node, source: bytes) -> Record:
    """Where every seed's base chance is read from: a seed row and column.

    Raises:
        FactNotFound: If the list the chance reads is not pushed per seed from one cell.
    """
    index = CHANCE(root, source)["index"]
    push = push_at(behaviour_prototype(root, source, FARMING), index)
    arguments = push.child_by_field_name("arguments")
    pushed = arguments.named_children[0] if arguments is not None and arguments.named_children else None
    if pushed is None or source[pushed.start_byte : pushed.end_byte] != b"this._DL1":
        raise FactNotFound(f"_GenINFO[{index}] is not pushed as a list built per seed")
    statement = push
    while statement.parent is not None and not statement.type.endswith("statement"):
        statement = statement.parent
    loop = statement.prev_named_sibling
    tree = canonical_of(loop) if loop is not None and loop.type == "for_statement" else None
    found = [one for node in tree.walk() for one in matches(pattern(READ_ONCE), node)] if tree is not None else []
    pushes = [node for node in tree.walk() if matches(pattern(PUSHED), node)] if tree is not None else []
    if len(found) != 1 or not pushes:
        raise FactNotFound(f"_GenINFO[{index}] is not filled by one loop over the seeds")
    holes = {"seed": COLUMN, "column": COLUMN}
    values = {name: holes[name].read(code) for name, code in found[0].items() if name in holes}
    return {"index": index, "seed": values["seed"], "column": values["column"]}


def _record(parts: dict[str, Any]) -> Record:
    """``{"base", "decay_column", "medal_seed", "medal_seconds", "seconds", "growth", "exp"}``."""
    growth, exp = parts["growth"], parts["exp"]
    return {
        "base": parts["base"],
        "decay_column": parts["chance"]["decay"],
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
    read=Join({"base": read_base, "chance": CHANCE, "growth": GROWTH, "exp": EXP}, record=_record),
    gives=CropRulesRecord,
)
