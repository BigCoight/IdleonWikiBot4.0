"""Frames the game's code picks for an NPC or scenery animation, in place of its sheet's order.

The NPC behaviour checks some NPCs' frames on every draw and others on its clock::

    "Bandit_Bob" == this._NPCname && 6 == getCurrentFrame() && (1 == randomInt(1, 8) ? setCurrentFrame(7) : setCurrentFrame(0))
    runPeriodically(2e3, _event_EveryNsecs)   ... "Mr_Pigibank" == this._NPCname && 4 == getCurrentFrame() && ...

the scenery behaviours do the same on theirs (the Anvil, the Auto Arm, the
Storage Chest, The Button, Coral Kid's town figure), Whattso bobs on the shared
sine (``_SineTimes``, stepped by its own clock), and the Jelly cube stretches on a ``growTo`` cycle.

A sheet frame the game holds for ten seconds is a frame one of these checks
replaces; the GIF writer replays them (:mod:`core.store.frame_replay`).
"""

from __future__ import annotations

from collections.abc import Sequence

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries, number, table, whole
from idleonwikibot.models.npcs.frame_rules import FrameRules
from idleonwikibot.repos._core.places import Place

FRAME = Int()
ODDS = Int()
CLOCK = Int()
#: A clock's handler, bound by a helper whose minified name changes from build to build.
BIND = Code()
SET = "this.actor.setCurrentFrame"
NOW = "this.actor.getCurrentFrame()"
SCENERY = '"" + this.actor.getAnimation() =='

#: The NPC behaviour's checks made on every draw.
NPC_DRAWN = Pieces(
    anchor=Name("_event_draw"),
    pieces=(
        f'this._NPCname == "Bandit_Bob" && {NOW} == $bobAt'
        f" && (random.randomInt(1, $bobOdds) == 1 ? {SET}($bobTo) : {SET}($bobBack))",
        'this._NPCname == "Whattso" && this.actor.setY(round(PixelHelperActor[0].behaviors'
        '.getBehavior("ActorEvents_29")._SineTimes[this._SineTypee] * $whattsoBob + $whattsoY))',
    ),
    holes={"bobAt": FRAME, "bobOdds": ODDS, "bobTo": FRAME, "bobBack": FRAME,
           "whattsoBob": Int(), "whattsoY": Int()},
)

#: The checks the NPC and scenery behaviours make on their clocks.
CLOCKED = Pieces(
    anchor=Name("_event_EveryNsecs"),
    pieces=(
        f'this._NPCname == "Mr_Pigibank" && {NOW} == $pigAt'
        f" && (random.randomInt(1, $pigOdds) == 1 ? {SET}($pigTo) : {SET}($pigBack))",
        f'this._NPCname == "Goldric" && {NOW} == $goldAt && random.randomInt(1, $goldKeep) != 1'
        f" && (random.randomInt(1, $goldOdds) == 2 ? {SET}($goldTo) : {SET}($goldBack))",
        f'this._NPCname == "Promotheus" && {NOW} == $proAt && ({SET}($proTo), engine.runLater($proWait, $$$))',
        "random.randomInt(1, $proOdds) == 1 ? t.actor.setCurrentFrame($proBranch) : t.actor.setCurrentFrame($proBack)",
        f'this._NPCname == "Postboy_Pablob" && ({NOW} == $postAt ? random.randomInt(1, $postOdds) == 1'
        f" ? {SET}($postTo) : random.randomInt(1, $postOdds2) == 1 ? {SET}($postOther) : {SET}($postStay)"
        f" : {NOW} == $postEnd && {SET}($postBack))",
        f'this._NPCname == "Picnic_Stowaway" && $picStep > NPCdialogue.h[this._NPCname] && {SET}($picRest)',
        f'this._NPCname != "Picnic_Stowaway" || {NOW} != $picAt && {NOW} != $picAt2'
        f" || (random.randomInt(1, $picOdds) == 1 ? {SET}($picTo) : {SET}($picBack))",
        f'{SCENERY} "Anvil" && {NOW} == $anvilAt && random.randomInt(1, $anvilOdds) != 1 && {SET}($anvilBack)',
        f'{SCENERY} "AutoArm" ? {NOW} != $armAt && {NOW} != $armAt2 || (random.randomInt(1, $armOdds) == 1'
        f" ? {SET}($armTo) : random.randomInt(1, $armOdds2) == 1 && {SET}($armOther)) : $$$",
        f'{SCENERY} "Chest" ? {NOW} == $chestAt ? MenuType == 1 && MenuType2 == 6 ? {SET}($chestStay) : {SET}($chestOn)'
        f" : {NOW} == $chestEnd && MenuType == 1 && MenuType2 == 6 && {SET}($chestBack) : $$$",
        f'CurrentMap == $spikeMap && {SCENERY} "SpikeTrap" && {NOW} == $spikeAt && {SET}($spikeStay)',
    ),
    holes={
        "pigAt": FRAME, "pigOdds": ODDS, "pigTo": FRAME, "pigBack": FRAME,
        "goldAt": FRAME, "goldKeep": ODDS, "goldOdds": ODDS, "goldTo": FRAME, "goldBack": FRAME,
        "proAt": FRAME, "proTo": FRAME, "proWait": CLOCK, "proOdds": ODDS, "proBranch": FRAME, "proBack": FRAME,
        "postAt": FRAME, "postOdds": ODDS, "postTo": FRAME, "postOdds2": ODDS, "postOther": FRAME,
        "postStay": FRAME, "postEnd": FRAME, "postBack": FRAME,
        "picStep": Int(), "picRest": FRAME, "picAt": FRAME, "picAt2": FRAME, "picOdds": ODDS,
        "picTo": FRAME, "picBack": FRAME,
        "anvilAt": FRAME, "anvilOdds": ODDS, "anvilBack": FRAME,
        "armAt": FRAME, "armAt2": FRAME, "armOdds": ODDS, "armTo": FRAME, "armOdds2": ODDS, "armOther": FRAME,
        "chestAt": FRAME, "chestStay": FRAME, "chestOn": FRAME, "chestEnd": FRAME, "chestBack": FRAME,
        "spikeMap": Int(), "spikeAt": FRAME, "spikeStay": FRAME,
    },
)

#: The NPC behaviour's clock.
NPC_CLOCK = Pieces(
    anchor=Literal("Secretkeeper"),
    pieces=(Each("engine.runPeriodically($npcEvery, $npcCall, this.actor)"),),
    holes={"npcEvery": CLOCK, "npcCall": BIND},
)

#: The scenery behaviour's clock, in the function that starts the Spike Trap.
SCENERY_CLOCK = Pieces(
    anchor=Literal("SpikeTrap"),
    pieces=(Each("engine.runPeriodically($sceneryEvery, $sceneryCall, this.actor)"),),
    holes={"sceneryEvery": CLOCK, "sceneryCall": BIND},
)

#: The third scenery behaviour: The Button's tenth-second check and its click,
#: Coral Kid's town figure on every draw, the Jelly cube's stretch.
SCENERY3 = Pieces(
    anchor=(Literal("ButtonG"), Literal("CoralBoi"), Literal("JellyCube")),
    pieces=(
        Each("engine.runPeriodically($buttonEvery, $buttonCall, this.actor)"),
        f'this.actor.getAnimation() == "ButtonG" ? {NOW} != $buttonRest && {NOW} != $buttonEnd'
        f" || {SET}($buttonBack) : $$$",
        f"{NOW} != $buttonHeld && {SET}($buttonPress)",
        # Coral Kid's two loops, which builds before 1.23 do not have.
        Each(f'this.actor.getAnimation() == "CoralBoi" ? (min(1, OptionsListAccount[$coralFlag]) == 1'
        f" ? $coralSecond > {NOW} && {SET}($coralSecond2) : {NOW} >= $coralSecond3 && {SET}($coralFirst),"
        f" {NOW} == $coralEnd && {SET}($coralFirst2), {NOW} == $coralEnd2 && {SET}($coralSecond4)) : $$$", least=0),
        'this.actor.getAnimation() == "JellyCube" && (this.actor.setCurrentFrame(floor(Research[7][9] / $jellyPer)),'
        " this.actor.growTo($jellyX, $jellyY, $jellyNow, t.linear), this.actor.growTo($jellyOutX, $jellyOutY,"
        " $jellyOut, t.quadOut), engine.runLater($jellyOutMs, $$$), engine.runPeriodically($jellyEvery, $$$))",
        Same("e.actor.growTo($jellyBackX, $jellyBackY, $jellyBack, t.quadIn)"),
    ),
    holes={
        "buttonEvery": CLOCK, "buttonCall": BIND, "buttonRest": FRAME, "buttonEnd": FRAME, "buttonBack": FRAME,
        "buttonHeld": FRAME, "buttonPress": FRAME,
        "coralFlag": Int(), "coralSecond": FRAME, "coralSecond2": FRAME, "coralSecond3": FRAME,
        "coralFirst": FRAME, "coralEnd": FRAME, "coralFirst2": FRAME, "coralEnd2": FRAME, "coralSecond4": FRAME,
        "jellyPer": Int(), "jellyX": Number(), "jellyY": Number(), "jellyNow": Number(),
        "jellyOutX": Number(), "jellyOutY": Number(), "jellyOut": Number(),
        "jellyOutMs": CLOCK, "jellyEvery": CLOCK,
        "jellyBackX": Number(), "jellyBackY": Number(), "jellyBack": Number(),
    },
)

#: The shared sine Whattso reads, stepped by its own clock.
SINE = Pieces(
    anchor=Name("_event_SineTimes"),
    pieces=(Each("engine.runPeriodically($sineEvery, $sineCall, this.actor)"),
            "this._SintimeElapsed += $sineStep",
            "this._SineTimes[0] = round(sin(this._SintimeElapsed * 0.01745329251994278) * 100) / 100"),
    holes={"sineEvery": CLOCK, "sineCall": BIND, "sineStep": Int()},
)

#: The shopkeepers, each checked on every draw by the scenery behaviours.
KEEPERS = Pieces(
    anchor=(Literal("GrassShopKeep"), Literal("DesShop"), Literal("Shop4"), Literal("Shoppy7")),
    pieces=(
        f"{NOW} == $gkAt && (random.randomInt(1, $gkOdds) == 1 ? {SET}($gkTo)"
        f" : random.randomInt(1, $gkOdds2) == 1 ? {SET}($gkTo2) : random.randomInt(1, $gkOdds3) == 1 ? {SET}($gkTo3)"
        f" : {SET}($gkTo4))",
        f"{NOW} == $gkAt && ($$$), {NOW} == $gkEnd && {SET}($gkBack), {NOW} == $gkEnd2 && {SET}($gkBack2)",
        f'if ({SCENERY} "Shop4") {{ {NOW} == $s4At && (random.randomInt(1, $s4Odds) == 1 ? {SET}($s4To)'
        f" : {SET}($s4Back)) }} else {{ $$$ }}",
        f'if ({SCENERY} "DesShop") {{ {NOW} == $dsAt && (random.randomInt(1, $dsOdds) == 1 ? {SET}($dsTo)'
        f" : random.randomInt(1, $dsOdds2) == 1 ? ({SET}($dsTo2), engine.runLater($dsWait2, function (e) {{ $dsBack2Who.actor.setCurrentFrame($dsBack2) }}, this.actor))"
        f" : random.randomInt(1, $dsOdds3) == 1 ? ({SET}($dsTo3), engine.runLater($dsWait3, function (e) {{ $dsBack3Who.actor.setCurrentFrame($dsBack3) }}, this.actor))"
        f" : {SET}($dsRest)) }} else {{ $$$ }}",
        f'if ({SCENERY} "Shop") {{ {NOW} == $shopAt && (random.randomInt(1, $shopOdds) == 1 ? {SET}($shopTo)'
        f" : random.randomInt(1, $shopOdds2) == 1 ? ({SET}($shopTo2), engine.runLater($shopWait2, function (e) {{ $shopBack2Who.actor.setCurrentFrame($shopBack2) }}, this.actor))"
        f" : random.randomInt(1, $shopOdds3) == 1 ? ({SET}($shopTo3), engine.runLater($shopWait3, function (e) {{ $shopBack3Who.actor.setCurrentFrame($shopBack3) }}, this.actor))"
        f" : ({SET}($shopTo4), engine.runLater($shopWait4, function (e) {{ $shopBack4Who.actor.setCurrentFrame($shopBack4) }}, this.actor))) }} else {{ $$$ }}",
        f'this.actor.getAnimation() == "Shoppy7" ? {NOW} == $s7At ? random.randomInt(1, $s7Odds) == 1 ? {SET}($s7To)'
        f" : random.randomInt(1, $s7Odds2) == 1 ? {SET}($s7To2) : random.randomInt(1, $s7Odds3) == 1 ? {SET}($s7To3)"
        f" : random.randomInt(1, $s7Odds4) == 1 ? {SET}($s7To4) : {SET}($s7Back)"
        f" : {NOW} == $s7End ? {SET}($s7Back2) : {NOW} == $s7End2 ? {SET}($s7Back3) : {NOW} == $s7End3 ? {SET}($s7Back4)"
        f" : {NOW} == $s7Wait && random.randomInt(1, $s7Odds5) == 1 && {SET}($s7Woken) : $$$",
    ),
    holes={
        **dict.fromkeys(("gkAt", "gkTo", "gkTo2", "gkTo3", "gkTo4", "gkEnd", "gkBack", "gkEnd2", "gkBack2", "s4At", "s4To", "s4Back", "dsAt", "dsTo", "dsTo2", "dsTo3", "dsRest", "shopAt", "shopTo", "shopTo2", "shopTo3", "shopTo4", "s7At", "s7To", "s7To2", "s7To3", "s7To4", "s7Back", "s7End", "s7Back2", "s7End2", "s7Back3", "s7End3", "s7Back4", "s7Wait", "s7Woken", "dsBack2", "dsBack3", "shopBack2", "shopBack3", "shopBack4"), FRAME),
        **dict.fromkeys(("gkOdds", "gkOdds2", "gkOdds3", "s4Odds", "dsOdds", "dsOdds2", "dsOdds3", "shopOdds", "shopOdds2", "shopOdds3", "s7Odds", "s7Odds2", "s7Odds3", "s7Odds4", "s7Odds5"), ODDS),
        **dict.fromkeys(("dsWait2", "dsWait3", "shopWait2", "shopWait3", "shopWait4"), CLOCK),
        **dict.fromkeys(("dsBack2Who", "dsBack3Who", "shopBack2Who", "shopBack3Who", "shopBack4Who"), BIND),
    },
)

#: The Spirit Village keeper and Killroy's head, on the fourth scenery behaviour's clocks.
CLOCKED_SCENERY2 = Pieces(
    anchor=(Literal("W6shop"), Literal("Skull")),
    pieces=(
        Each("engine.runPeriodically($s2Every, $s2Call, this.actor)"),
        f'this.actor.getAnimation() == "W6shop" && ({NOW} == $w6At && random.randomInt(1, $w6Odds) == 1'
        f" && {SET}($w6To), {NOW} == $w6At2 && random.randomInt(1, $w6Odds2) == 1"
        f" && (random.randomInt(1, $w6Odds3) == 1 ? {SET}($w6To2) : {SET}($w6To3)))",
        f"({NOW} == $skullRest || {NOW} == $skullRest2 || {NOW} == $skullRest3 || {NOW} == $skullRest4)"
        f" ? ({NOW} == $skullLast && {SET}($skullFirst), random.randomInt(1, $skullOdds) == 1"
        f" && (random.randomInt(1, $skullOdds2) == 1 ? {SET}($skullTo) : random.randomInt(1, $skullOdds3) == 1"
        f" ? {SET}($skullTo2) : {SET}($skullTo3))) : {NOW} == $skullEnd && {SET}($skullLoop)",
        # Killroy's own screen sets the head from outside its behaviour.
        Each('$skullWho.getAnimation() == "Skull" && $skullWho2.setCurrentFrame($skullSet)'),
    ),
    holes={
        "s2Every": CLOCK, "s2Call": BIND, "skullWho": BIND, "skullWho2": BIND,
        **dict.fromkeys(("w6At", "w6To", "w6At2", "w6To2", "w6To3", "skullRest", "skullRest2", "skullRest3", "skullRest4", "skullLast", "skullFirst", "skullTo", "skullTo2", "skullTo3", "skullEnd", "skullLoop", "skullSet"), FRAME),
        **dict.fromkeys(("w6Odds", "w6Odds2", "w6Odds3", "skullOdds", "skullOdds2", "skullOdds3"), ODDS),
    },
)

READERS = (NPC_DRAWN, CLOCKED, NPC_CLOCK, SCENERY_CLOCK, SCENERY3, SINE, KEEPERS, CLOCKED_SCENERY2)


def _same(holes: dict[str, Json], *names: str) -> int:
    """One frame the code writes in several places."""
    values = {number(holes, name) for name in names}
    if len(values) != 1:
        raise FactNotFound(f"{', '.join(names)} read {sorted(values)}, where the code means one frame")
    return whole(holes, names[0])


def _clock(every: Sequence[Json], calls: Sequence[Json], event: str) -> Json:
    """The period of the one clock that runs ``event``."""
    found = [one for one, call in zip(every, calls, strict=True) if dug(call, str).endswith(f"(this, this.{event})")]
    exactly_one(found, f"the clock running {event}")
    return found[0]


def _each(holes: dict[str, Json], *names: str) -> list[dict[str, Json]]:
    """An :class:`Each` piece's matches, each as its own holes."""
    return [dict(zip(names, values, strict=True)) for values in zip(*(entries(holes, name) for name in names), strict=True)]


def _check(at: Sequence[Json], to: Sequence[Json], keeps: bool, every: Json) -> dict[str, Json]:
    return {"at": list(at), "to": list(to), "keeps": keeps, "every": every}


def _record(h: dict[str, Json]) -> Record:
    """The holes as one rule per animation, each check as the code makes it.

    ``every`` is 0 for a check on every draw, None for one on a click.
    """
    npc = _clock(entries(h, "npcEvery"), entries(h, "npcCall"), "_event_EveryNsecs")
    scenery = _clock(entries(h, "sceneryEvery"), entries(h, "sceneryCall"), "_event_EveryNsecs")
    button = _clock(entries(h, "buttonEvery"), entries(h, "buttonCall"), "_event_01sec")
    rules: dict[str, list[dict[str, Json]]] = {
        "Bandit_Bob": [_check([h["bobAt"]], [h["bobTo"], h["bobBack"]], False, 0)],
        "Mr_Pigibank": [_check([h["pigAt"]], [h["pigTo"], h["pigBack"]], False, npc)],
        "Goldric": [_check([h["goldAt"]], [h["goldTo"], h["goldBack"]], True, npc)],
        "Promotheus": [_check([h["proAt"]], [h["proTo"]], False, npc),
                       _check([], [h["proBranch"], h["proBack"]], True, h["proWait"])],
        "Postboy_Pablob": [_check([h["postAt"]], [h["postTo"], h["postOther"], h["postStay"]], False, npc),
                           _check([h["postEnd"]], [h["postBack"]], False, npc)],
        "Picnic_Stowaway": [_check([h["picRest"]], [h["picRest"]], True, npc),
                            _check([h["picAt"], h["picAt2"]], [h["picTo"], h["picBack"]], False, npc)],
        "Anvil": [_check([h["anvilAt"]], [h["anvilBack"]], True, scenery)],
        "AutoArm": [_check([h["armAt"], h["armAt2"]], [h["armTo"], h["armOther"]], True, scenery)],
        "Chest": [_check([h["chestAt"]], [h["chestStay"], h["chestOn"]], False, scenery),
                  _check([h["chestEnd"]], [h["chestBack"]], True, scenery)],
        "SpikeTrap": [_check([h["spikeAt"]], [h["spikeStay"]], True, scenery)],
        "ButtonG": [_check([h["buttonRest"], h["buttonEnd"]], [h["buttonBack"]], False, button),
                    _check([h["buttonRest"]], [h["buttonPress"]], True, None)],
    }
    tenth = _clock(entries(h, "s2Every"), entries(h, "s2Call"), "_event_01sec")
    second_clock = _clock(entries(h, "s2Every"), entries(h, "s2Call"), "_event_1sec")
    rules |= {
        "GrassShopKeep": [_check([h["gkAt"]], [h["gkTo"], h["gkTo2"], h["gkTo3"], h["gkTo4"]], False, 0),
                          _check([h["gkEnd"]], [h["gkBack"]], False, 0),
                          _check([h["gkEnd2"]], [h["gkBack2"]], False, 0)],
        "Shop4": [_check([h["s4At"]], [h["s4To"], h["s4Back"]], False, 0)],
        "DesShop": [_check([h["dsAt"]], [h["dsTo"], h["dsTo2"], h["dsTo3"], h["dsRest"]], False, 0),
                    _check([], [h["dsBack2"]], True, h["dsWait2"]),
                    _check([], [h["dsBack3"]], True, h["dsWait3"])],
        "Shop": [_check([h["shopAt"]], [h["shopTo"], h["shopTo2"], h["shopTo3"], h["shopTo4"]], False, 0),
                 *(_check([], [h[f"shopBack{n}"]], True, h[f"shopWait{n}"]) for n in (2, 3, 4))],
        "Shoppy7": [_check([h["s7At"]], [h["s7To"], h["s7To2"], h["s7To3"], h["s7To4"], h["s7Back"]], False, 0),
                    _check([h["s7End"]], [h["s7Back2"]], False, 0),
                    _check([h["s7End2"]], [h["s7Back3"]], False, 0),
                    _check([h["s7End3"]], [h["s7Back4"]], False, 0),
                    _check([h["s7Wait"]], [h["s7Woken"]], True, 0)],
        "W6shop": [_check([h["w6At"]], [h["w6To"]], True, tenth),
                   _check([h["w6At2"]], [h["w6To2"], h["w6To3"]], True, tenth)],
        "Skull": [_check([h["skullRest"], h["skullRest2"], h["skullRest3"], h["skullRest4"]],
                         [h["skullTo"], h["skullTo2"], h["skullTo3"]], True, second_clock),
                  _check([h["skullLast"]], [h["skullFirst"]], False, second_clock),
                  _check([h["skullEnd"]], [h["skullLoop"]], False, tenth),
                  _check([], entries(h, "skullSet"), True, None)],
    }
    for coral in _each(h, "coralSecond", "coralSecond2", "coralSecond3", "coralSecond4",
                       "coralFirst", "coralFirst2", "coralEnd", "coralEnd2"):
        second = _same(coral, "coralSecond", "coralSecond2", "coralSecond3", "coralSecond4")
        first = _same(coral, "coralFirst", "coralFirst2")
        rules["CoralBoi"] = [_check(list(range(second)), [second], True, 0),
                             _check([coral["coralEnd"]], [first], False, 0),
                             _check([coral["coralEnd2"]], [second], False, 0)]
    if h["buttonHeld"] == h["buttonRest"]:
        raise FactNotFound("The Button's click is refused on its resting frame, which would leave it never pressed")
    return {
        "rules": [{"animation": name, "checks": list(checks)} for name, checks in rules.items()],
        "bobs": [{"animation": "Whattso", "amplitude": h["whattsoBob"], "step": h["sineStep"],
                  "everyMs": _clock(entries(h, "sineEvery"), entries(h, "sineCall"), "_event_SineTimes")}],
        "squashes": [{
            "animation": "JellyCube", "rest": [h["jellyBackX"], h["jellyBackY"]],
            "out": [h["jellyOutX"], h["jellyOutY"]], "outMs": h["jellyOutMs"],
            "back": [h["jellyBackX"], h["jellyBackY"]], "backMs": round(1000 * number(h, "jellyBack")),
            "everyMs": h["jellyEvery"],
        }],
    }


def _read(node: Node, source: bytes) -> Record:
    """Every reader's holes, each read in its own anchor's scopes, as one record."""
    holes: dict[str, Json] = {}
    for reader in READERS:
        holes.update(table(reader(node, source)))
    return _record(holes)


FRAME_RULES = Fact(
    name="frame_rules",
    at=WHOLE_FILE,
    about="the frames the code picks for NPC and scenery animations",
    read=_read,
    gives=FrameRules,
    place=Place("NPCs"),
)
