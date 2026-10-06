"""What the game's code decides about a boss fight that ``BossDetails`` does not say.

``BossDetails[b]`` holds a boss's health, defence, EXP and keys per difficulty,
and damage lists. The door (``_event_BossDoor2``) copies the chosen
difficulty's health and defence into ``BossInfo[b]``; each boss scene's
``init`` then sets ``BossHP``. Six rules are read where the engine applies
them:

**Health** (each scene's ``init``). ``BossHP`` is ``BossInfo[b][1]``, the row's
health; or that times a multiplier per difficulty (Kattlekruk); or a
``Thingies`` formula on a save counter (the Emperor)::

    BossHP = base * ratio ** OptionsListAccount[counter]

**Difficulties** (the door). Only the bosses the door names can be raised
above the first difficulty.

**Damage row** (each scene). ``BossDmgValuesZ``, the list the attacks index,
is ``BossDetails[row][4 + difficulty]``; the door loads the boss's own row, and a
scene may load another.

**Hits that are not a damage list.** The Emperor's hit takes
``PlayerHPmax / divisor`` (at most ``cap``) and heals it ``heal`` of its
health; a minion alive ``delay`` milliseconds on Kattlekruk's map heals it
``percent`` of its health per difficulty; on one map a hit ends the round.

**Kills** (``MonsterKill``). Each kill handler rolls ``MonsterDrops[key]``
``rolls`` times, ``key`` chosen by difficulty, then splices items into the
drops: a crystal always, and others on a merit purchased
(``Tasks[2][world][index] / per > random + offset``), some only while a save
counter is below a limit.

**World-boss spawns.** A world boss spawns
``min(cap, ⌊(OptionsListAccount[counter] - offset) ** power⌋)`` times.
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.enemy.boss_rules import BossRules

NUMBER = r"(-?\d+(?:\.\d+)?(?:e-?\d+)?|\.\d+)"
GET = r'a\.engine\.getGameAttribute\("(?:{})"\)'
INFO = GET.format("BossInfo")
SAVE = GET.format("OptionsListAccount")
#: How far past a scene's ``init`` its map and damage row are looked for.
SCENE = 25000


def _own_health(text: str) -> dict[int, int]:
    """Boss index -> offset of the scene ``init`` that sets ``BossHP`` to the row's health."""
    found = {int(m.group(1)): m.start() for m in re.finditer(
        r"c\.asNumber\(" + INFO + r"\[(\d)\]\[1\]\);for\(\w\.gameAttributes\.h\.BossHP=\w,", text)}
    if not found:
        raise FactNotFound("health: no scene sets BossHP from BossInfo")
    return found


def _times_health(text: str) -> tuple[int, int, list[float]]:
    """The scene whose health is the row's times a multiplier per difficulty."""
    row = INFO + r"\[(\d)\]\[1\]\)"
    match = re.search(
        r"if\(0==" + INFO + r"\[(\d)\]\[0\]\)var t=a\.engine,i=" + NUMBER + r"\*c\.asNumber\(" + row
        + r";else 1==" + INFO + r"\[\d\]\[0\]\?\(t=a\.engine,i=" + NUMBER + r"\*c\.asNumber\(" + row
        + r"\):\(t=a\.engine,i=" + NUMBER + r"\*c\.asNumber\(" + row + r"\);for\(t\.gameAttributes\.h\.BossHP=i",
        text,
    )
    if match is None:
        raise FactNotFound("health: the multiplied scene is not the shape it was")
    return int(match.group(1)), match.start(), [float(match.group(n)) for n in (2, 4, 6)]


def _formula_health(text: str) -> tuple[int, dict[str, Any]]:
    """The scene whose health is a ``Thingies`` formula, and the formula."""
    scene = re.search(r'i=m\._customBlock_Thingies\("(\w+)",0,0\);for\(t\.gameAttributes\.h\.BossHP=i', text)
    if scene is None:
        raise FactNotFound("health: no scene sets BossHP from Thingies")
    name = scene.group(1)
    formula = re.search(
        '"' + name + r'"==e\)return ' + NUMBER + r"\*Math\.pow\(" + NUMBER + r",c\.asNumber\(" + SAVE
        + r"\[(\d+)\]\)\)", text)
    if formula is None:
        raise FactNotFound(f"health: Thingies {name} is not a power of a save counter")
    return scene.start(), {"kind": "showdowns", "thingy": name, "base": float(formula.group(1)),
                           "ratio": float(formula.group(2)), "counter": int(formula.group(3))}


def _raisable(text: str) -> tuple[list[int], int]:
    """The bosses whose difficulty the door can raise, and the highest difficulty."""
    match = re.search(
        r"&&\(((?:\d+==this\._GeneralInfo\[4\]\[6\]\|\|)*\d+==this\._GeneralInfo\[4\]\[6\])\)&&(\d+)>c\.asNumber\("
        + INFO + r"\[0\|c\.asNumber\(this\._GeneralInfo\[4\]\[6\]\)\]\[0\]\)", text)
    if match is None:
        raise FactNotFound("difficulties: the door's raise is not the shape it was")
    return [int(one) for one in re.findall(r"(\d+)==", match.group(1))], int(match.group(2))


def _fights(text: str) -> dict[str, Any]:
    starts: dict[int, int] = dict(_own_health(text))
    health: dict[int, dict[str, Any]] = {boss: {"kind": "row"} for boss in starts}
    times_boss, times_at, times = _times_health(text)
    starts[times_boss] = times_at
    health[times_boss] = {"kind": "row_times", "times": times}
    formula_at, formula = _formula_health(text)
    formula_boss = max(starts) + 1
    starts[formula_boss] = formula_at
    health[formula_boss] = formula
    loads = [(m.start(), int(m.group(1))) for m in re.finditer(
        r'getGameAttribute\("DNSM"\),\w=a\.engine\.getGameAttribute\("CustomLists"\)\.h\.BossDetails\[(\d)\]'
        r"\[Math\.round\(4\+c\.asNumber\(" + INFO + r"\[\1\]\[0\]\)\)\],\w\.h\.BossDmgValuesZ=\w", text)]
    raisable, highest = _raisable(text)
    # A scene runs from its `init` to the next boss scene's, and no further than SCENE.
    order = sorted(starts.values())
    fights = []
    for boss in sorted(starts):
        at = starts[boss]
        later = [one for one in order if one > at]
        end = min([at + SCENE, *later[:1]])
        place = re.search(r"CurrentMap=(\d+)", text[at:end])
        rows = [row for where, row in loads if at < where < end]
        fights.append({
            "boss": boss,
            "map": int(place.group(1)) if place else None,
            "health": health[boss],
            # A scene that loads no list keeps the one the door loaded: the boss's own.
            "damage_row": rows[0] if rows else boss,
            "difficulties": highest + 1 if boss in raisable else 1,
        })
    if [one["boss"] for one in fights] != list(range(len(fights))):
        raise FactNotFound(f"fights: bosses {sorted(starts)} are not one run from 0")
    return {"fights": fights}


def _emperor_hit(text: str, thingy: str) -> dict[str, float]:
    start = text.find("_customEvent_Boss_HIT:function(){")
    if start < 0:
        raise FactNotFound("hit: no Boss_HIT event")
    body = text[start:start + 2500]
    share = re.search(r"i=x\._customBlock_PlayerHPmax\(\)/" + NUMBER + r";", body)
    cap = re.search(NUMBER + r'<a\.engine\.getGameAttribute\("dummyDamageDealt"\)', body)
    heal = re.search(r'getGameAttribute\("BossHP"\)\+' + NUMBER + r'\*m\._customBlock_Thingies\("' + thingy + '"', body)
    if share is None or cap is None or heal is None:
        raise FactNotFound("hit: Boss_HIT is not the shape it was")
    return {"max_hp_divisor": float(share.group(1)), "cap": float(cap.group(1)), "heal": float(heal.group(1))}


def _minion_heal(text: str) -> dict[str, Any]:
    head = re.search(r'"(\w+)"==this\._MonsterType&&(\d+)==a\.engine\.getGameAttribute\("CurrentMap"\)&&\(', text)
    if head is None:
        raise FactNotFound("minion: no monster tied to a boss map")
    body = text[head.end():head.end() + 3000]
    delay = re.search(r"c\.runLater\(" + NUMBER + r",\(function\(t\)\{if\(\.5<c\.asNumber\(", body)
    shares = re.search(
        r"0==" + INFO + r"\[(\d)\]\[0\]\?\(a\.engine\.gameAttributes\.h\.DummyNumber=" + NUMBER
        + r",[^?]*?\):1==" + INFO + r"\[\d\]\[0\]\?\(a\.engine\.gameAttributes\.h\.DummyNumber=" + NUMBER
        + r",[^?]*?\):\(a\.engine\.gameAttributes\.h\.DummyNumber=" + NUMBER + ",", body)
    if delay is None or shares is None:
        raise FactNotFound("minion: the heal is not the shape it was")
    return {"monster": head.group(1), "map": int(head.group(2)), "boss": int(shares.group(1)),
            "delay": float(delay.group(1)),
            "percent": [float(shares.group(n)) for n in (2, 3, 4)]}


def _round_ends(text: str) -> int:
    match = re.search(
        r'(\d+)==a\.engine\.getGameAttribute\("CurrentMap"\)&&\(n\.__cast\(c\.engine\.behaviors\.getBehavior\('
        r'"SceneEvents_\d+"\),\w+\)\._STUFF\[6\]=-1,c\.shoutToScene\("_customEvent_Minigame_over"\)\)', text)
    if match is None:
        raise FactNotFound("round: no hit ends a minigame")
    return int(match.group(1))


def _splices(handler: str) -> list[dict[str, Any]]:
    out = []
    for match in re.finditer(r'\w\._DummyList3\.push\("(\w+)"\),\w\._DummyList3\.push\(' + NUMBER + r"\)", handler):
        before = handler[max(0, match.start() - 260):match.start()]
        # The condition ends at the splice; a gate further back belongs to an earlier one.
        before = before[before.rfind("splice(") + 1:] if "splice(" in before else before
        merit = re.findall(r'c\.asNumber\(a\.engine\.getGameAttribute\("Tasks"\)\[2\]\[(\d)\]\[(\d)\]\)/(\d+)>'
                           r"c\.randomFloat\(\)(?:\+" + NUMBER + r")?", before)
        below = re.findall(r"(\d+)>c\.asNumber\(" + SAVE + r"\[(\d+)\]\)", before)
        one: dict[str, Any] = {"item": match.group(1), "quantity": float(match.group(2))}
        if merit:
            world, index, per, offset = merit[-1]
            one["merit"] = {"world": int(world), "index": int(index), "per": float(per),
                            "offset": float(offset) if offset else 0.0}
        if below:
            limit, counter = below[-1]
            one["below"] = {"counter": int(counter), "limit": float(limit)}
        out.append(one)
    return out


def _kills(text: str) -> list[dict[str, Any]]:
    marks = [(m.start(), m.group(1)) for m in re.finditer(
        r'a\.engine\.gameAttributes\.h\.DummyText3="((?:wolf|Boss\d)[A-Z]?)"', text)]
    groups: list[list[tuple[int, str]]] = []
    for mark in marks:
        if groups and mark[0] - groups[-1][-1][0] < 600:
            groups[-1].append(mark)
        else:
            groups.append([mark])
    kills = []
    for group in groups:
        start = group[0][0]
        end = text.find("_DummyList.length;", start)
        handler = text[start:end]
        rolls = handler.count("GenerateMonsterDrops(1,")
        splices = _splices(handler)
        if end < 0 or not rolls or not splices:
            raise FactNotFound(f"kill: the handler for {group[0][1]} is not the shape it was")
        kills.append({"monsters": [key for _, key in group], "rolls": rolls, "splices": splices})
    if len(kills) < 2:
        raise FactNotFound(f"kill: {len(kills)} boss kill handlers")
    return kills


def _spawns(text: str) -> list[dict[str, Any]]:
    spawns: dict[str, dict[str, Any]] = {}
    for match in re.finditer(
        r"Math\.min\((\d+),(?:Math\.max\(0,)?Math\.floor\(Math\.pow\(c\.asNumber\(" + SAVE
        + r"\[(\d+)\]\)-(\d+)," + NUMBER + r"\)\)", text,
    ):
        after = re.search(r'CreateMonster\("(\w+)"', text[match.end():match.end() + 3000])
        if after is None:
            continue
        monster = after.group(1)
        one = {"monster": monster, "counter": int(match.group(2)), "offset": float(match.group(3)),
               "power": float(match.group(4)), "cap": int(match.group(1))}
        held = spawns.setdefault(monster, one)
        if held != one:
            raise FactNotFound(f"spawns: {monster} has two schedules")
    if not spawns:
        raise FactNotFound("spawns: no world-boss schedule")
    return list(spawns.values())


def read_boss_rules(root: Node, source: bytes) -> Record:
    """The rules above.

    Raises:
        FactNotFound: If any rule is missing or not the shape above.
    """
    text = text_of(root, source)
    fights = _fights(text)
    formula = next(one["health"] for one in fights["fights"] if one["health"]["kind"] == "showdowns")
    return {
        **fights,
        "emperor_hit": _emperor_hit(text, formula["thingy"]),
        "minion_heal": _minion_heal(text),
        "round_ends_on_map": _round_ends(text),
        "kills": _kills(text),
        "spawns": _spawns(text),
    }


BOSS_RULES = Fact(
    name="boss_rules",
    at=WHOLE_FILE,
    about="boss fight health, difficulties, damage rows and hits, the drops each kill rolls and splices, and world-boss spawns",
    read=read_boss_rules,
    gives=BossRules,
    publish=OneRow("bosses", category="Enemies"),
)
