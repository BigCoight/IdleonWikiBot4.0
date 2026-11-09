"""What the game's code decides about a boss fight that ``BossDetails`` does not say.

``BossDetails[b]`` holds a boss's health, defence, EXP and keys per difficulty,
and damage lists. The door (``_event_BossDoor2``) copies the chosen
difficulty's health and defence into ``BossInfo[b]``; each boss scene's
``init`` then sets ``BossHP``. Six rules are read where the engine applies
them:

**Health** (each scene's ``init``). ``BossHP`` is ``BossInfo[b][1]``, the row's
health; or that times a multiplier per difficulty (Kattlekruk); or a
``Thingies`` formula on a save counter (the Emperor, the boss after the others)::

    BossHP = base * ratio ** OptionsListAccount[counter]

**Difficulties** (the door). Only the bosses the door names can be raised
above the first difficulty.

**Damage row** (each scene). ``BossDmgValuesZ``, the list the attacks index,
is ``BossDetails[row][4 + difficulty]``; the door loads the boss's own row, and a
scene may load another. A scene's map is the first ``CurrentMap`` it sets.

**Hits that are not a damage list.** The Emperor's hit takes
``PlayerHPmax / divisor`` (at most ``cap``) and heals it ``heal`` of its
health; a minion alive ``delay`` milliseconds on Kattlekruk's map heals it
``percent`` of its health per difficulty; on one map a hit ends the round.

**Kills** (each kill handler). A handler rolls ``MonsterDrops[key]`` ``rolls``
times, ``key`` chosen by difficulty, then splices items into the drops: a
crystal always, and others on a merit purchased
(``Tasks[2][world][index] / per > random + offset``), some only while a save
counter is below a limit.

**World-boss spawns.** A world boss spawns
``min(cap, floor((OptionsListAccount[counter] - offset) ** power))`` times.
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Behaviour, Collect, Method
from idleonwikibot.facts.shapes.composite import Entry, Within
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.inside import After, Every, Readings
from idleonwikibot.facts.shapes.join import InBlock, Join, Part
from idleonwikibot.facts.shapes.values import decimal, dug, maybe, rows, table
from idleonwikibot.models.enemies.bosses.boss_rules import BossRules
from idleonwikibot.repos._core.places import Place

#: A scene's ``init``, setting the health it worked out first, then counting with the same local
#: (so the pattern, like the code, keeps the local rather than moving its value in). A game
#: attribute set to a table's entry is written as the bundle writes it: a bare name reads as an alias.
SETS_HEALTH = "for (a.engine.gameAttributes.h.BossHP = i, $$$, i = 0; $_ > i; ) { $$$ }"
#: The health times a multiplier per difficulty: the first, second, or any other.
TIMES = (
    "if (BossInfo[$boss][0] == 0) { i = $first * BossInfo[$boss][1] } else { BossInfo[$boss][0] == 1"
    " ? i = $second * BossInfo[$boss][1] : i = $third * BossInfo[$boss][1] }"
)
#: The difficulty's percent a minion heals: the first, second, or any other.
SHARES = (
    "BossInfo[$boss][0] == 0 ? (DummyNumber = $first, $$$) : BossInfo[$_][0] == 1 ? (DummyNumber = $second, $$$)"
    " : (DummyNumber = $third, $$$)"
)
#: A merit's test, with the random number's offset or without.
MERIT = "Tasks[2][$world][$index] / $per > random.randomFloat()"
MERIT_HOLES: dict[str, HoleType] = {"world": Int(), "index": Int(), "per": Number()}
#: How many times a world boss spawns, kept from going below 0 or not.
SPAWNS = ("min($cap, floor(pow(OptionsListAccount[$counter] - $offset, $power)))",
          "min($cap, max(0, floor(pow(OptionsListAccount[$counter] - $offset, $power))))")



def _in_scene(patterns: str, holes: Mapping[str, HoleType]) -> Collect:
    """Each match in a function setting the boss's health, by the scene it sits in."""
    return Collect(patterns, holes, anchor=Name("BossHP"), by=Behaviour(), least=0)


def _in_kill(patterns: str, holes: Mapping[str, HoleType]) -> Collect:
    """Each match in a function rolling a monster's drops, by the handler it sits in."""
    return Collect(patterns, holes, anchor=Name("_customBlock_GenerateMonsterDrops"), by=Method())


HEALTH: dict[str, Part] = {
    "row": _in_scene("for (a.engine.gameAttributes.h.BossHP = BossInfo[$boss][1], $$$; $_; ) { $$$ }", {"boss": Int()}),
    "row_times": _in_scene(f"{TIMES} {SETS_HEALTH}", {"boss": Int(), "first": Number(), "second": Number(),
                                                     "third": Number()}),
    "showdowns": _in_scene(f"i = Thingies($thingy, $$$); {SETS_HEALTH}", {"thingy": Text()}),
}
PARTS: dict[str, Part] = {
    **HEALTH,
    "maps": _in_scene("CurrentMap = $map", {"map": Int()}),
    "loads": Collect("DNSM.h.BossDmgValuesZ = CustomLists.h.BossDetails[$row][round(BossInfo[$row][0] + 4)]",
                     {"row": Int()}, anchor=Name("BossDmgValuesZ"), by=Behaviour(), least=0),
    "formulas": InBlock("Thingies", Collect("$base * pow($ratio, OptionsListAccount[$counter])",
                                            {"base": Number(), "ratio": Number(), "counter": Int()}, keyed=True)),
    # The door raises a boss it names, below the highest difficulty.
    "raise": Collect("$$$ && $bosses && $highest > BossInfo[this._GeneralInfo[4][6]][0] && $$$",
                     {"bosses": Every("$boss == this._GeneralInfo[4][6]", {"boss": Int()}, flat=True),
                      "highest": Int()}, anchor=Name("_event_BossDoor2"), one=True),
    "share": Collect("dummyDamageDealt = PlayerHPmax() / $divisor", {"divisor": Number()},
                     anchor=Name("_customEvent_Boss_HIT"), by=Behaviour()),
    "cap": Collect("$cap < dummyDamageDealt && (dummyDamageDealt = $cap)", {"cap": Number()},
                   anchor=Name("_customEvent_Boss_HIT"), by=Behaviour()),
    "heal": Collect("BossHP = min(Thingies($thingy, $$$), BossHP + $heal * Thingies($thingy, $$$))",
                    {"thingy": Text(), "heal": Number()}, anchor=Name("_customEvent_Boss_HIT"), by=Behaviour()),
    "minion": Collect("this._MonsterType == $monster && CurrentMap == $map && $heal", {
        "monster": Text(), "map": Int(), "heal": Readings({
            "delay": Entry(Within("engine.runLater($delay, function ($_) { if ($_ > 0.5 && $$$) { $$$ } }, $$$)",
                                  {"delay": Number()}), "delay"),
            "shares": Within(SHARES, {"boss": Int(), "first": Number(), "second": Number(), "third": Number()}),
        })}, anchor=Name("_MonsterType"), one=True),
    "round": Collect('CurrentMap == $map && ($_._STUFF[6] = -1, engine.shoutToScene("_customEvent_Minigame_over"))',
                     {"map": Int()}, anchor=Literal("_customEvent_Minigame_over"), one=True),
    # A handler's keys are the ones set just before its first roll.
    "keys": _in_kill('$keys; $_._DummyList = GenerateMonsterDrops(1, "" + DummyText3)',
                    {"keys": Every("DummyText3 = $key", {"key": Text()}, flat=True)}),
    "rolls": _in_kill("GenerateMonsterDrops(1, $_)", {}),
    "splices": Collect("$_._DummyList3.push($item), $_._DummyList3.push($quantity)",
                       {"item": Text(), "quantity": Number()}, anchor=Name("_DummyList3"), by=Method(), optional=(
                           (f"{MERIT} + $offset", {**MERIT_HOLES, "offset": Number()}),
                           (MERIT.replace("$", "$plain_"), {"plain_world": Int(), "plain_index": Int(), "plain_per": Number()}),
                           ("$limit > OptionsListAccount[$counter]", {"limit": Number(), "counter": Int()}),
                       )),
    # A count of world bosses, and the first monster the function goes on to create.
    "spawns": Collect(SPAWNS,
                      {"cap": Int(), "counter": Int(), "offset": Number(), "power": Number()},
                      whole=("monster", After(Entry(Within("CreateMonster($monster, $$$)", {"monster": Text()}), "monster"))),
                      anchor=Name("pow")),
}


def _first(parts: dict[str, Json], part: str, scene: str) -> dict[str, Json] | None:
    """The first match of ``part`` in ``scene``, or None."""
    found = rows(parts, part, scene) if scene in table(parts, part) else []
    return found[0] if found else None


def fights(parts: dict[str, Json]) -> list[Json]:
    """Each boss's fight, by its scene.

    Raises:
        FactNotFound: If a kind of health has no scene, or the bosses are not one run from 0.
    """
    health: dict[str, tuple[int, dict[str, Json]]] = {}
    for scene, found in table(parts, "row").items():
        health[scene] = dug(rows(found)[0], int, "boss"), {"kind": "row"}
    for kind in ("row_times", "showdowns"):
        if len(table(parts, kind)) != 1:
            raise FactNotFound(f"health: {len(table(parts, kind))} scenes of {kind}, wanted one")
    (scene, found), = table(parts, "row_times").items()
    times = rows(found)[0]
    health[scene] = dug(times, int, "boss"), {"kind": "row_times", "times": [times[n] for n in ("first", "second", "third")]}
    (scene, found), = table(parts, "showdowns").items()
    thingy = dug(rows(found)[0], str, "thingy")
    formula = next((one for one in rows(parts, "formulas") if one["key"] == thingy), None)
    if formula is None:
        raise FactNotFound(f"health: Thingies {thingy} is not a power of a save counter")
    health[scene] = max(boss for boss, _ in health.values()) + 1, {
        "kind": "showdowns", "thingy": thingy, **{name: formula[name] for name in ("base", "ratio", "counter")}}
    raise_ = table(parts, "raise")
    raisable, highest = dug(raise_, list, "bosses"), dug(raise_, int, "highest")
    fights: list[Json] = []
    for scene, (boss, read) in sorted(health.items(), key=lambda pair: pair[1][0]):
        place, load = _first(parts, "maps", scene), _first(parts, "loads", scene)
        fights.append({
            "boss": boss,
            "map": place["map"] if place is not None else None,
            "health": read,
            # A scene that loads no list keeps the one the door loaded: the boss's own.
            "damage_row": load["row"] if load is not None else boss,
            "difficulties": highest + 1 if boss in raisable else 1,
        })
    if [table(one)["boss"] for one in fights] != list(range(len(fights))):
        raise FactNotFound(f"fights: bosses {[table(one)['boss'] for one in fights]} are not one run from 0")
    return fights


def emperor_hit(parts: dict[str, Json]) -> dict[str, Json]:
    """The hit of the scene whose health is the ``Thingies`` formula.

    Raises:
        FactNotFound: If that scene's hit lacks a part.
    """
    (scene, found), = table(parts, "showdowns").items()
    share, cap, heal = (_first(parts, part, scene) for part in ("share", "cap", "heal"))
    if share is None or cap is None or heal is None or heal["thingy"] != rows(found)[0]["thingy"]:
        raise FactNotFound("hit: Boss_HIT is not the shape it was")
    return {"max_hp_divisor": share["divisor"], "cap": cap["cap"], "heal": heal["heal"]}


def _splice(one: dict[str, Json]) -> Json:
    record: dict[str, Json] = {"item": one["item"], "quantity": one["quantity"]}
    if one["world"] is not None:
        record["merit"] = {"world": one["world"], "index": one["index"], "per": decimal(one, "per"),
                           "offset": decimal(one, "offset")}
    elif one["plain_world"] is not None:
        record["merit"] = {"world": one["plain_world"], "index": one["plain_index"], "per": decimal(one, "plain_per"),
                           "offset": 0.0}
    if one["counter"] is not None:
        record["below"] = {"counter": one["counter"], "limit": decimal(one, "limit")}
    return record


def kills(parts: dict[str, Json]) -> list[Json]:
    """Each kill handler's keys, rolls and splices.

    Raises:
        FactNotFound: If a handler rolls or splices nothing, or there are fewer than two.
    """
    kills: list[Json] = []
    for handler, found in table(parts, "keys").items():
        rolls = len(rows(parts, "rolls", handler)) if handler in table(parts, "rolls") else 0
        splices = [_splice(one) for one in rows(parts, "splices", handler)] if handler in table(parts, "splices") else []
        monsters = [key for one in rows(found) for key in dug(one, list, "keys")]
        if not rolls or not splices:
            raise FactNotFound(f"kill: the handler for {monsters[:1]} is not the shape it was")
        kills.append({"monsters": monsters, "rolls": rolls, "splices": splices})
    if len(kills) < 2:
        raise FactNotFound(f"kill: {len(kills)} boss kill handlers")
    return kills


def spawns(parts: dict[str, Json]) -> list[Json]:
    """Each world boss's spawn schedule, once.

    Raises:
        FactNotFound: If a monster has two schedules.
    """
    spawns: dict[str, Json] = {}
    for one in rows(parts, "spawns"):
        monster = dug(one, str, "monster")
        read: Json = {"monster": monster, "counter": one["counter"], "offset": decimal(one, "offset"),
                      "power": one["power"], "cap": one["cap"]}
        if spawns.setdefault(monster, read) != read:
            raise FactNotFound(f"spawns: {monster} has two schedules")
    return list(spawns.values())


def _record(parts: dict[str, Json]) -> Record:
    minion = table(parts, "minion")
    heal = table(minion, "heal")
    shares = table(heal, "shares")
    return {
        "fights": fights(parts),
        "emperor_hit": emperor_hit(parts),
        "minion_heal": {"monster": minion["monster"], "map": minion["map"], "boss": shares["boss"],
                        "delay": heal["delay"], "percent": [shares["first"], shares["second"], shares["third"]]},
        "round_ends_on_map": maybe(parts, int, "round", "map"),
        "kills": kills(parts),
        "spawns": spawns(parts),
    }


BOSS_RULES = Fact(
    name="boss_rules",
    at=WHOLE_FILE,
    about="boss fight health, difficulties, damage rows and hits, the drops each kill rolls and splices, and world-boss spawns",
    read=Join(PARTS, record=_record),
    gives=BossRules,
    place=Place("Bosses"),
)
