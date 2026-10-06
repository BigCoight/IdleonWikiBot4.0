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

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import behaviour_prototype, text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.pushed import push_at
from idleonwikibot.models.base import Model

#: The farming screen's behaviour, which holds the base chances.
FARMING = "scripts.ActorEvents_623"

NUMBER = r"(\d*\.?\d+(?:e\d+)?)"
#: A plot's column, in the code with `c.asNumber` taken off (see :func:`_plain`).
PLOT = r'\(?a\.engine\.getGameAttribute\("FarmPlot"\)\[0\|[\w.]+\]\[(\d)\]\)?'
SEEDS = r'a\.engine\.getGameAttribute\("CustomLists"\)\.h\.SeedInfo'


def _one(pattern: str, text: str, what: str) -> tuple[str, ...]:
    found = set(re.findall(pattern, text))
    if len(found) != 1:
        raise FactNotFound(f"{what}: {len(found)} matches of the known shape")
    one = found.pop()
    return one if isinstance(one, tuple) else (one,)


def _plain(text: str) -> str:
    """The code with ``c.asNumber`` taken off; the game wraps a read in it or not."""
    return text.replace("c.asNumber(", "(")


def _base(root: Node, source: bytes, code: str) -> Record:
    """Where every seed's base chance is read from: a seed row and column."""
    index = int(_one(r'"ActorEvents_623"\),\w+\)\._GenINFO\[(\d+)\]\[0\|' + PLOT.replace(r"(\d)", "0")
                     + r"\]\)\*Math\.pow", code, "NextCropChance's base")[0])
    prototype = behaviour_prototype(root, source, FARMING)
    push = push_at(prototype, index)
    arguments = push.child_by_field_name("arguments")
    pushed = text_of(arguments.named_children[0], source) if arguments is not None else ""
    if pushed != "this._DL1":
        raise FactNotFound(f"_GenINFO[{index}] is pushed `{pushed}`, not a list built per seed")
    before = source[max(0, push.start_byte - 400):push.start_byte].decode("utf-8", "replace")
    row, column = _one(r"this\._DL1=\[\],this\._DN1=c\.asNumber\(" + SEEDS + r"\[(\d+)\]\[(\d+)\]\),i=0,s="
                       + SEEDS + r"\.length;i<s;\)r=i\+\+,this\._DL1\.push\(this\._DN1\);for\($",
                       before, "the base pushed per seed")
    return {"index": index, "seed": int(row), "column": int(column)}


def read_crop_rules(root: Node, source: bytes) -> Record:
    """``{"base", "decay_column", "medal_seed", "medal_seconds", "seconds", "growth", "exp"}``.

    Raises:
        FactNotFound: If a rule is missing or not the shape above.
    """
    code = _plain(text_of(root, source))
    decay = _one(r"Math\.pow\(m\._customBlock_FarmingStuffs\(\"NextCropChanceDENOM\",\(" + SEEDS
                 + r"\[0\|" + PLOT.replace(r"(\d)", "0") + r"\]\[(\d+)\]\)", code, "the decay column")
    growth = _one(r'"GrowthReq"==e\)return (\d+)==' + PLOT + r"\?" + NUMBER
                  + r'\*m\._customBlock_FarmingStuffs\("GrowthRate",0,0\):' + NUMBER + r"\*Math\.pow\("
                  + NUMBER + r",", code, "GrowthReq")
    exp = _one(r"w\._customBlock_giveEXP\(16,\(" + NUMBER + r"\+" + NUMBER + r"\*" + PLOT + r"\*Math\.pow\("
               + NUMBER + r"," + PLOT + r"\)\*Math\.pow\(" + NUMBER + r"," + PLOT + r"\)\)", code,
               "the harvest's EXP")
    if (exp[2], exp[4], exp[6]) != ("0", "0", "2"):
        raise FactNotFound(f"the harvest's EXP reads plot columns {exp[2]}, {exp[4]}, {exp[6]}")
    return {
        "base": _base(root, source, code),
        "decay_column": int(decay[0]),
        "medal_seed": int(growth[0]),
        "medal_seconds": float(growth[2]),
        "seconds": float(growth[3]),
        "growth": float(growth[4]),
        "exp": {"base": float(exp[0]), "scale": float(exp[1]), "seed": float(exp[3]),
                "crop": float(exp[5])},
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
    read=read_crop_rules,
    gives=CropRulesRecord,
)
