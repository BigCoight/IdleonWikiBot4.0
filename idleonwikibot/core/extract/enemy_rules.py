"""What the game's code decides about a monster that its tables do not say.

Four rules, each read where the engine applies it:

**Crystals** (``MonsterKill``). A crystal spawned on map ``M`` is
``"Crystal" + ⌊M / per_world⌋``, and its definition is rewritten from the monster
that spawned it::

    coins = coins * 100;  HP = 15 * HP;  EXP = 30 * CrystalEmbiggener * EXP
    Defence = 2.5 * Defence;  Damages[0] = 2.5 * Damages[0]

**Monsters scaled to the player** (item triggers). A few event monsters are
spawned from an item with their HP and EXP set from the player's level ``Lv``::

    MonsterHPTotal = ⌊Lv ** hp_power⌋;  ExpGiven = ⌊exp_times * Lv ** exp_power⌋

**Ninja hats** (``performETCaction``). With Jade Emporium upgrade
``emporium_bonus`` bought, each hat ``e`` found in the Ninja Castle
(``owned_prefix + e`` in ``Ninja[owned_slot]``) is spliced second from the end
of the drop list of the monster ``RANDOlist[monster_list][e]``::

    item = item_prefix + (first + e);  chance = base * ratio ** e  (or an override);  quantity 1

**Drops handed over by code** (``MonsterKill`` and a map's actor): a monster
that drops an item only while the player holds none, and an NPC fight that
hands over cards.
"""

from __future__ import annotations

import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record

NUMBER = r"(-?\d+(?:\.\d+)?(?:e-?\d+)?|\.\d+)"
#: The monster the crystal copies, as the rewrite reads it.
SPAWNER = r'_\.h\[o\]'
AS = r"c\.asNumber\("


def _crystal(text: str) -> dict[str, Any]:
    head = re.search(r'r="(\w+)"\+Math\.floor\(a\.engine\.getGameAttribute\("CurrentMap"\)/(\d+)\),'
                     r"s\.gameAttributes\.h\.DummyText=r;", text)
    if head is None:
        raise FactNotFound("crystal: the spawn is not where it was")
    rewrite = text[head.end():head.end() + 2500]
    rules = {
        "coins": r"t\[2\]=" + NUMBER + r"\*" + AS + SPAWNER + r"\[0\]\[2\]\)",
        "hp": r"r=" + NUMBER + r"\*" + AS + SPAWNER + r"\.h\.MonsterHPTotal\),i\.h\.MonsterHPTotal=r",
        "exp": r"r=" + NUMBER + r'\*x\._customBlock_ArbitraryCode\("(\w+)"\)',
        "defence": r"r=" + NUMBER + r"\*" + AS + SPAWNER + r"\.h\.Defence\),i\.h\.Defence=r",
        "damage": r"t\[0\]=" + NUMBER + r"\*" + AS + SPAWNER + r"\.h\.Damages\[0\]\)",
    }
    found: dict[str, Any] = {"prefix": head.group(1), "maps_per_world": int(head.group(2))}
    for name, pattern in rules.items():
        match = re.search(pattern, rewrite)
        if match is None:
            raise FactNotFound(f"crystal: no {name} rule in the rewrite")
        found[name] = float(match.group(1))
        if name == "exp":
            found["exp_bonus"] = match.group(2)
    return found


def _player_scaled(text: str) -> dict[str, Any]:
    level = r'c\.asNumber\(a\.engine\.getGameAttribute\("Lv0"\)\[0\]\)'
    rule = re.compile(
        r'((?:\d+>c\.randomInt\(1,100\)\?)?a\.engine\.gameAttributes\.h\.DummyText="\w+"'
        r'(?::a\.engine\.gameAttributes\.h\.DummyText="\w+")?),'
        r's=a\.engine\.getGameAttribute\("MonsterDefinitionsGET"\),r=a\.engine\.getGameAttribute\("DummyText"\),'
        r"e=s\.h\[r\],t=Math\.floor\(Math\.pow\(" + level + "," + NUMBER + r"\)\),e\.h\.MonsterHPTotal=t,"
        r's=a\.engine\.getGameAttribute\("MonsterDefinitionsGET"\),r=a\.engine\.getGameAttribute\("DummyText"\),'
        r"e=s\.h\[r\],t=Math\.floor\(" + NUMBER + r"\*Math\.pow\(" + level + "," + NUMBER + r"\)\),e\.h\.ExpGiven=t"
    )
    monsters: list[str] = []
    formulas = set()
    for match in rule.finditer(text):
        monsters += [one for one in re.findall(r'DummyText="(\w+)"', match.group(1)) if one not in monsters]
        formulas.add((match.group(2), match.group(3), match.group(4)))
    if not monsters or len(formulas) != 1:
        raise FactNotFound(f"player-scaled monsters: {len(monsters)} monsters, {len(formulas)} formulas")
    hp_power, exp_times, exp_power = formulas.pop()
    return {"monsters": monsters, "hp_power": float(hp_power), "exp_times": float(exp_times),
            "exp_power": float(exp_power)}


def _ninja_hats(text: str) -> dict[str, Any]:
    push = r'a\.engine\.getGameAttribute\("DNSM"\)\.h\.AddLewtzL\.push\('
    match = re.search(
        r'1==m\._customBlock_Ninja\("EmporiumBonus",(\d+),0\)\)for\(g=0;(\d+)>g;\)e=g\+\+,'
        r'D\.contains\(a\.engine\.getGameAttribute\("Ninja"\)\[(\d+)\],"(\w+)"\+e\)&&\([^;]*?'
        + push + r'"(\w+)"\+Math\.round\((\d+)\+e\)\),(\d+)==e\?' + push + NUMBER + r"\):"
        + push + NUMBER + r"\*Math\.pow\(" + NUMBER + r",e\)\)," + push + r"(\d+)\),"
        + push + r'"N/A"\),r=a\.engine\.getGameAttribute\("CustomMaps"\)\.h\.MonsterDrops,'
        r'i=""\+h\.string\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.RANDOlist\[(\d+)\]\[e\]\)',
        text,
    )
    if match is None:
        raise FactNotFound("ninja hats: the Mob Cosplay Craze splice is not the shape it was")
    (bonus, count, slot, owned, prefix, first, special, special_chance, base, ratio, quantity,
     monster_list) = match.groups()
    return {
        "emporium_bonus": int(bonus), "count": int(count), "owned_slot": int(slot), "owned_prefix": owned,
        "item_prefix": prefix, "first": int(first), "base": float(base), "ratio": float(ratio),
        "overrides": [{"index": int(special), "chance": float(special_chance)}],
        "quantity": float(quantity), "monster_list": int(monster_list),
    }


def _code_drops(text: str) -> list[dict[str, Any]]:
    unless_held = re.findall(
        r'"(\w+)"==this\._MonsterType&&\(D\.contains\(a\.engine\.getGameAttribute\("InventoryOrder"\),"(\w+)"\)'
        r'\|\|q\._customBlock_DropSomething\("\2",(\d+),',
        text,
    )
    drops: list[dict[str, Any]] = [
        {"monster": monster, "item": item, "quantity": float(quantity), "chance": 1.0,
         "condition": "none_held"}
        for monster, item, quantity in unless_held
    ]
    meeting = re.findall(
        r'if\(0==a\.engine\.getGameAttribute\("NPCdialogue"\)\.h\.(\w+)\)\{[^{}]{0,300}?'
        r'(\d+)==n\.__cast\(e\.h\[t\]\.behaviors\.getBehavior\("ActorEvents_20"\),A\)\._PlayerNode\?'
        r'c\.runLater\(200,\(function\(e\)\{[^{}]*?q\._customBlock_DropSomething\("(\w+)",(\d+),',
        text,
    )
    drops += [
        {"monster": npc, "item": item, "quantity": float(quantity), "chance": 1.0,
         "condition": "first_meeting", "node": int(node)}
        for npc, node, item, quantity in meeting
    ]
    if not unless_held or not meeting:
        raise FactNotFound(f"code drops: {len(unless_held)} held-once drops, {len(meeting)} meeting grants")
    return drops


def read_enemy_rules(root: Node, source: bytes) -> Record:
    """The four rules above.

    Raises:
        FactNotFound: If any rule is missing or not the shape above.
    """
    text = text_of(root, source)
    return {
        "crystal": _crystal(text),
        "player_scaled": _player_scaled(text),
        "ninja_hats": _ninja_hats(text),
        "code_drops": _code_drops(text),
    }


ENEMY_RULES = Fact(
    name="enemy_rules",
    block=None,
    about="crystal and player-scaled monster stats, the ninja-hat drops, and drops handed over by code",
    read=read_enemy_rules,
)
