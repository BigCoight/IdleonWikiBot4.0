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

from collections.abc import Sequence
from typing import NamedTuple

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import OneOf
from idleonwikibot.facts.shapes.gathered import Numbered
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every, Items, Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.ladder import AllOf, Ladder
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, entries, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: The dungeon's behaviour, which sets the stages and spawns the cauldron's monsters.
DUNGEON = Screen(named="scripts.ActorEvents_498")
#: The parts' item ids share this prefix; the number after it is the part.
PART = "DungeonA"
#: A test of the dungeon's stage.
STAGE = ("$stage == $_._DungINFO[0]", {"stage": Int()})

#: Each part's drop: the monster tested for, and the percent before the drop rate.
DROPS = Collect(
    "random.randomFloat() * 100 < $percent * $$$ && DropSomething($item, $$$)",
    {"percent": Number(), "item": Readings({"part": Numbered(PART, number=True), "item": Text()})},
    anchor=Name("_customBlock_DropSomething"), tests=(("$source == $_._MonsterType", {"source": Text()}),),
    spread=("item",), order=("part", "item", "source", "percent"),
)
#: Each ``MobSpawn<n>`` trigger: the monsters it creates, and each slot it spends with its stage guard.
SPAWNS = Collect(
    ("this._TRIGGEREDtext == $key ? $then : $_", "this._TRIGGEREDtext == $key && $then"),
    {"key": Numbered("MobSpawn", number=True), "then": Readings({
        "monsters": Every("CreateMonster($monster, $$$)", {"monster": Text()}, flat=True, least=0),
        "spent": Every("this._DungINFO[$slot] = round(this._DungINFO[$slot] + -1)", {"slot": Int(), "stage": Int()},
                       optional=(STAGE,), distinct=True),
    })},
    anchor=DUNGEON, spread=("then",),
)
#: The ``slot = count`` items of a run.
SETS = Items(OneOf((("set", "$_[$slot] = $count", {"slot": Int(), "count": Int()}),), key=None, ordered=True), skip=True)
#: Each arm a stage test runs, with the slots it sets; and the first stage, set on entering.
STAGES = Collect(("$stage == $_._DungINFO[0] ? $sets : $_", "$stage == $_._DungINFO[0] && $sets"),
                 {"stage": Int(), "sets": SETS}, anchor=DUNGEON)
FIRST = Collect("Dungon() == 1 && $sets", {"sets": SETS}, anchor=DUNGEON)
#: ChopTree's chain on the stage: the threshold, hatchet key and monster of each, then of any other.
CHOPS = Pieces(
    ("$_ && ($chops, $$$)",),
    {"chops": Ladder(AllOf((STAGE,)), OneOf((("chop",
        "(DNSM.h.DungActDN = $threshold, DNSM.h.DungActDN2 = $hatchet, DNSM.h.DungActDN3 = $summons)",
        {"threshold": Int(), "hatchet": Text(), "summons": Text()}),), key=None, ordered=True), closing=(("stage", None),))},
    anchor=Name("DungActDN3"),
)


class _Spawn(NamedTuple):
    """A trigger: the monster it summons (None where it summons several), and the stage each slot is spent at."""

    monster: Json
    slots: dict[int, Json]


def _counts(sets: Sequence[dict[str, Json]], stage: int, spawns: dict[int, _Spawn]) -> dict[int, int]:
    """Each slot's count by the part that spends the slot at ``stage``: a spend
    guarded to the stage outranks one made at every stage.

    Raises:
        FactNotFound: If two parts spend one slot at the stage, or one part's
            slots are set to different counts.
    """
    counts: dict[int, int] = {}
    for one in sets:
        slot, count = dug(one, int, "slot"), dug(one, int, "count")
        spenders = [part for part, spawn in spawns.items() if spawn.slots.get(slot, -1) == stage] or [
            part for part, spawn in spawns.items() if slot in spawn.slots and spawn.slots[slot] is None]
        if len(spenders) > 1:
            raise FactNotFound(f"stage {stage}: slot {slot} is spent by parts {spenders}")
        if spenders and counts.setdefault(spenders[0], count) != count:
            raise FactNotFound(f"stage {stage}: part {spenders[0]}'s slots hold different counts")
    return counts


def _stages(parts: dict[str, Json], spawns: dict[int, _Spawn]) -> list[Json]:
    """Each stage's ingredients by part, from every arm that sets it.

    Raises:
        FactNotFound: If the first stage is set in other than one place, or two
            arms set one stage to different ingredients.
    """
    first = [rows(one, "sets") for one in rows(parts, "first") if one["sets"]]
    if len(first) != 1:
        raise FactNotFound(f"the dungeon's first stage is set in {len(first)} places")
    arms: dict[int, list[list[dict[str, Json]]]] = {0: first}
    for one in rows(parts, "stages"):
        arms.setdefault(dug(one, int, "stage"), []).append(rows(one, "sets"))
    stages: list[Json] = []
    for stage, sets in sorted(arms.items()):
        found = [counts for counts in (_counts(one, stage, spawns) for one in sets) if counts]
        if any(one != found[0] for one in found):
            raise FactNotFound(f"stage {stage} is set to different ingredients in {len(found)} places")
        if found:
            stages.append({"stage": stage, "ingredients": [
                {"part": part, "count": count} for part, count in sorted(found[0].items())]})
    return stages


def _record(parts: dict[str, Json]) -> Record:
    """Each part with its drop and the monster its trigger summons; each stage's
    ingredients; each ChopTree arm.

    Raises:
        FactNotFound: If no part drops or no trigger spawns, or a part drops in two places.
    """
    spawns = {dug(one, int, "key"): _Spawn(
        entries(one, "monsters")[0] if len(entries(one, "monsters")) == 1 else None,
        {dug(row, int, "slot"): row["stage"] for row in rows(one, "spent")}) for one in rows(parts, "spawns")}
    drops: dict[int, dict[str, Json]] = {}
    for one in rows(parts, "drops"):
        if drops.setdefault(dug(one, int, "part"), one) is not one:
            raise FactNotFound(f"{PART}{one['part']} drops in two places")
    if not drops or not spawns:
        raise FactNotFound(f"{len(drops)} parts drop and {len(spawns)} triggers spawn")
    return {
        "parts": [{"part": n, "item": f"{PART}{n}",
                   **{key: value for key, value in drops.get(n, {}).items() if key not in ("part", "item")},
                   "summons": spawns[n].monster if n in spawns else None} for n in sorted(set(drops) | set(spawns))],
        "stages": _stages(parts, spawns),
        "chops": table(parts["chops"])["chops"],
    }


FROG_CAULDRON = Fact(
    name="frog_cauldron",
    at=WHOLE_FILE,
    about="where Grandfrog's parts drop, what each summons, and what each stage asks",
    read=Join({"drops": DROPS, "spawns": SPAWNS, "stages": STAGES, "first": FIRST, "chops": CHOPS}, record=_record),
    gives=FrogCauldronRecord,
    place=Place("Dungeons"),
)
