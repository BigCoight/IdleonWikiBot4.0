"""Grandfrog's Gazebo: where each frog part drops, what it summons, what each stage asks.

All of it is literals in code, in four places:

- **the kill handler**: ``if ("frogG" == monster) 100*random() < 40*dropRate*...
  && DropSomething("DungeonA1", ...)`` -- the part a monster drops, and the
  percent before the drop rate;
- **the cauldron**, ``_customEvent_DungeonStuffs4``: ``"MobSpawn1" == trigger ?
  (CreateMonster("frogP", ...), this._DungINFO[2] -= 1)`` -- the monster part
  ``n`` summons, and the stage slots it spends, some only at one stage
  (``2 == _DungINFO[0] && ...``). **A slot a part spends at a stage is how
  that stage's count in it is known to be that part's**, and a spend guarded
  to the stage outranks one made at every stage;
- **the stages**: the counts the dungeon's behaviour (``scripts.ActorEvents_498``)
  sets in those slots, once when it starts (stage 0) and in each
  ``k == _DungINFO[0] ? (...)`` or ``&& (...)`` arm after;
- **the Choppin summons**, ``_customBlock_DungAction("ChopTree")``: per stage,
  a threshold, the hatchet's popup key and the monster.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.frog_cauldron import FrogCauldron
from idleonwikibot.models._core.base import Model


class FrogCauldronPart(Model):
    """One of ``FrogCauldronRecord.parts``."""

    part: int
    item: str
    source: str
    percent: float
    summons: str | None


class Ingredient(Model):
    """One of ``Stage.ingredients``."""

    part: int
    count: int


class Stage(Model):
    """One of ``FrogCauldronRecord.stages``."""

    stage: int
    ingredients: list[Ingredient]


class Chop(Model):
    """One of ``FrogCauldronRecord.chops``."""

    stage: int | None
    threshold: int
    hatchet: str
    summons: str


class FrogCauldronRecord(Model):
    """The ``frog_cauldron`` record."""

    parts: list[FrogCauldronPart]
    stages: list[Stage]
    chops: list[Chop]


FROG_CAULDRON = Fact(
    name="frog_cauldron",
    at=WHOLE_FILE,
    about="where Grandfrog's parts drop, what each summons, and what each stage asks",
    read=FrogCauldron(),
    gives=FrogCauldronRecord,
)
