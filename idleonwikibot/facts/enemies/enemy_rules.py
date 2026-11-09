"""What the game's code decides about a monster that its tables do not say.

Five rules, each read where the engine applies it:

**Damage** (``MonsterDamage``). A monster with attack ``A`` hitting a player
with defence ``D`` deals::

    (A - defence_times * D ** defence_power) / max(1 + D / max(A, 1) * D ** scale_power / scale_divide, 1)

and nothing at all below ``zero_below``; the rest is rounded up.

**Crystals** (``MonsterKill``). A crystal spawned on map ``M`` is
``"Crystal" + floor(M / per_world)``, and its definition is rewritten from the monster
that spawned it::

    coins = coins * 100;  HP = 15 * HP;  EXP = 30 * CrystalEmbiggener * EXP
    Defence = 2.5 * Defence;  Damages[0] = 2.5 * Damages[0]

**Monsters scaled to the player** (item triggers). A few event monsters are
spawned from an item with their HP and EXP set from the player's level ``Lv``::

    MonsterHPTotal = floor(Lv ** hp_power);  ExpGiven = floor(exp_times * Lv ** exp_power)

**Ninja hats** (``performETCaction``). With Jade Emporium upgrade
``emporium_bonus`` bought, each hat ``e`` found in the Ninja Castle
(``owned_prefix + e`` in ``Ninja[owned_slot]``) is spliced second from the end
of the drop list of the monster ``RANDOlist[monster_list][e]``::

    item = item_prefix + (first + e);  chance = base * ratio ** e  (or an override);  quantity 1

**Drops handed over by code** (``MonsterKill`` and a map's actor): a monster
that drops an item only while the player holds none, and an NPC fight that
hands over cards.

Each rule is found from a name or string its code holds and read by patterns
on the canonical tree.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, MemberOf, OneOf, Within
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.inside import Every, Readings
from idleonwikibot.facts.shapes.join import InBlock, Join, Read
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, number, rows, table
from idleonwikibot.models.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos._core.places import Place

#: The damage a monster deals, in ``MonsterDamage``: the defence it takes off, its scale, its floor.
DAMAGE = InBlock("MonsterDamage", Read(Readings({
    **{name: Entry(Within("$_ = $_ - pow(DNSM.h.MonsterDmgRedux2, $defence_power) * $defence_times",
                          {"defence_times": Number(), "defence_power": Number()}), name)
       for name in ("defence_times", "defence_power")},
    "scale": Within("DNSM.h.MonsterDmgRedux = $_ / max(DNSM.h.MonsterDmgRedux2 / max($_, 1)"
                    " * (pow(DNSM.h.MonsterDmgRedux2, $scale_power) / $scale_divide) + 1, 1)",
                    {"scale_power": Number(), "scale_divide": Number()}),
    "floor": Within("$zero_below > DNSM.h.MonsterDmgRedux && (DNSM.h.MonsterDmgRedux = 0)", {"zero_below": Number()}),
}, spread=("scale", "floor"))))

#: The monster a crystal copies, as the rewrite reads it.
SPAWNER = 'e.behaviors.getBehavior("ActorEvents_1")._MonsterType'


def _times(rewrite: str) -> Entry:
    """The multiplier of the one assignment ``rewrite`` (``... * $value``) in the code."""
    return Entry(Within(rewrite, {"value": Number()}), "value")


#: The crystal's spawn: its name by map, then the rewrite of its definition from its spawner's.
CRYSTAL = Pieces(
    (Same("{ $$$, DummyText = $prefix + floor(CurrentMap / $maps_per_world), $$$rewrite }"),),
    {"prefix": Text(), "maps_per_world": Int(), "rewrite": Readings({
        "coins": _times(f"CustomMaps.h.MonsterDrops.h[DummyText][0][2] = CustomMaps.h.MonsterDrops.h[{SPAWNER}][0][2] * $value"),
        "hp": _times(f"$_.h.MonsterHPTotal = MonsterDefinitionsGET.h[{SPAWNER}].h.MonsterHPTotal * $value"),
        **{name: Entry(Within("$_ = ArbitraryCode($exp_bonus) * $exp", {"exp": Number(), "exp_bonus": Text()}), name)
           for name in ("exp", "exp_bonus")},
        "defence": _times(f"$_.h.Defence = MonsterDefinitionsGET.h[{SPAWNER}].h.Defence * $value"),
        "damage": _times(f"MonsterDefinitionsGET.h[DummyText].h.Damages[0] = MonsterDefinitionsGET.h[{SPAWNER}].h.Damages[0] * $value"),
    })},
    # The literal places the spawn; the prefix is read from its hole.
    anchor=Literal("Crystal"), spread=("rewrite",),
)

#: Each spawn of a monster scaled to the player: the names it may take, then its HP and EXP by class level.
SCALED = Collect(
    "($$$, $named, $defined, $_.h.MonsterHPTotal = floor(pow(Lv0[0], $hp_power)),"
    " $defined, $_.h.ExpGiven = floor($exp_times * pow(Lv0[0], $exp_power)), $$$)",
    {"named": Every("DummyText = $name", {"name": Text()}, flat=True), "hp_power": Number(),
     "defined": OneOf((("defined", "$_ = MonsterDefinitionsGET.h[DummyText]", {}),), key=None),
     "exp_times": Number(), "exp_power": Number()},
    anchor=Name("MonsterHPTotal"),
)


def _scaled(read: Json) -> Record:
    """Every player-scaled monster, under the one formula they share.

    Raises:
        FactNotFound: If none is found, or they are scaled two ways.
    """
    found = rows(read)
    monsters: list[Json] = list(dict.fromkeys(dug(name, str) for one in found for name in entries(one, "named")))
    formulas = {(number(one, "hp_power"), number(one, "exp_times"), number(one, "exp_power")) for one in found}
    if not monsters or len(formulas) != 1:
        raise FactNotFound(f"player-scaled monsters: {len(monsters)} monsters, {len(formulas)} formulas")
    hp_power, exp_times, exp_power = formulas.pop()
    return {"monsters": monsters, "hp_power": hp_power, "exp_times": exp_times, "exp_power": exp_power}


#: The Mob Cosplay Craze splice of a hat into each world 6 monster's drops.
HATS = Pieces(
    ('if (Ninja("EmporiumBonus", $emporium_bonus, 0) == 1) { $$$body }',),
    {"emporium_bonus": Int(), "body": Readings({
        "count": Within("for ($_; $count > $_; ) { $$$ }", {"count": Int()}),
        "owned": Within("engine.contains(Ninja[$owned_slot], $owned_prefix + $_)", {"owned_slot": Int(), "owned_prefix": Text()}),
        "item": Within("DNSM.h.AddLewtzL.push($item_prefix + round($first + $_))", {"item_prefix": Text(), "first": Int()}),
        **{name: Entry(Within("DNSM.h.AddLewtzL.push(pow($ratio, $_) * $base)", {"base": Number(), "ratio": Number()}), name)
           for name in ("base", "ratio")},
        "overrides": Every("$_ == $index ? DNSM.h.AddLewtzL.push($chance) : $_", {"index": Int(), "chance": Number()}),
        "quantity": Entry(Within('($$$, DNSM.h.AddLewtzL.push($quantity), DNSM.h.AddLewtzL.push("N/A"), $$$)',
                                 {"quantity": Number()}), "quantity"),
        "monster_list": Entry(Within("CustomLists.h.RANDOlist[$list][$_]", {"list": Int()}), "list"),
    }, spread=("count", "owned", "item"))},
    anchor=Name("AddLewtzL"), spread=("body",),
)

#: A drop made only while the player holds none.
HELD = Collect(
    "$_._MonsterType == $monster && (engine.contains(InventoryOrder, $item) || DropSomething($item, $quantity, $$$))",
    {"monster": Text(), "item": Text(), "quantity": Number()}, anchor=Literal("InventoryOrder"), least=0,
)
#: An NPC fight's first meeting: the NPC unmet, the node it is fought on, and what it hands over.
MEETING = Collect(
    ("if ($npc == 0) { $$$body }", "if ($npc == 0) { $$$body } else { $$$ }"),
    {"npc": MemberOf("NPCdialogue.h"), "body": Within(
        "$_._PlayerNode == $node ? engine.runLater(200, $handed, $$$) : $_",
        {"node": Int(), "handed": Within("DropSomething($item, $quantity, $$$)", {"item": Text(), "quantity": Number()})},
    )},
    anchor=Literal("NPCdialogue"), least=0,
)


def _code_drops(parts: dict[str, Json]) -> Json:
    """The drops the code hands over, each at certain chance, held-once drops first.

    Raises:
        FactNotFound: If either kind has none.
    """
    held, met = rows(parts, "held"), rows(parts, "meeting")
    if not held or not met:
        raise FactNotFound(f"code drops: {len(held)} held-once drops, {len(met)} meeting grants")
    drops: list[Json] = [{**one, "chance": 1.0, "condition": "none_held"} for one in held]
    drops += [
        {"monster": one["npc"], **table(one, "body", "handed"), "chance": 1.0, "condition": "first_meeting",
         "node": table(one, "body")["node"]} for one in met]
    return drops


#: The player-scaled monsters and the drops code hands over, each as one part.
PLAYER_SCALED = Join({"found": SCALED}, record=lambda parts: _scaled(parts["found"]))
CODE_DROPS = Join({"held": HELD, "meeting": MEETING}, record=_code_drops)
#: The five rules, each read where the code keeps it.
RULES = Join({"damage": DAMAGE, "crystal": CRYSTAL, "player_scaled": PLAYER_SCALED, "ninja_hats": HATS,
              "code_drops": CODE_DROPS})

ENEMY_RULES = Fact(
    name="enemy_rules",
    at=WHOLE_FILE,
    about="the damage a monster deals, crystal and player-scaled monster stats, the ninja-hat drops, and drops handed over by code",
    read=RULES,
    gives=EnemyRules,
    place=Place("Enemies"),
)
