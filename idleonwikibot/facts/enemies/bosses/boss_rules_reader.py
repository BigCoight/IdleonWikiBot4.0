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

Each rule is found from a name or string its code holds and read on the syntax
and canonical trees; a scene's span is a byte range between tree nodes.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    branch_value,
    function_body,
    literal,
    unwrapped,
)
from idleonwikibot.core.extract.code_reads import text_or_blank
from idleonwikibot.core.extract.facts import (
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.nodes import operator
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.values import decimal, dug, entries, table, whole


@dataclass(frozen=True, eq=False)
class BossFightRules:
    """The rules above. Compared and hashed as itself.

    Raises:
        FactNotFound: If any rule is missing or not the shape above.
    """

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source)


NUMBER = Number()
COUNT = Int()
DIGIT = Int()
#: How far past a scene's ``init`` its map and damage row are looked for.
SCENE = 25000
#: How far into the Emperor's hit, past a minion's test, and before a splice its parts are looked for.
HIT_WITHIN, MINION_WITHIN, SPLICE_BEFORE, SPAWN_WITHIN = 2500, 3000, 260, 3000
#: How close two kill marks are to be one handler's.
MARKS_APART = 600
TIMES: tuple[str, dict[str, HoleType]] = ("BossInfo[$boss][0] == 0", {"boss": DIGIT})
TIMES_HEALTH: tuple[str, dict[str, HoleType]] = ("$times * BossInfo[$boss][1]", {"times": NUMBER, "boss": DIGIT})
FORMULA: tuple[str, dict[str, HoleType]] = ("$base * pow($ratio, OptionsListAccount[$counter])", {"base": NUMBER, "ratio": NUMBER, "counter": COUNT})
RAISE: tuple[str, dict[str, HoleType]] = ("$highest > BossInfo[this._GeneralInfo[4][6]][0]", {"highest": COUNT})
RAISED: tuple[str, dict[str, HoleType]] = ("$boss == this._GeneralInfo[4][6]", {"boss": COUNT})
LOAD: tuple[str, dict[str, HoleType]] = ("CustomLists.h.BossDetails[$row][round(4 + BossInfo[$row][0])]", {"row": DIGIT})
SHARE: tuple[str, dict[str, HoleType]] = ("PlayerHPmax() / $divisor", {"divisor": NUMBER})
CAP: tuple[str, dict[str, HoleType]] = ("$cap < dummyDamageDealt", {"cap": NUMBER})
HEAL: tuple[str, dict[str, HoleType]] = ("BossHP + $heal * Thingies($name, $$$)", {"heal": NUMBER, "name": Text()})
SHARES: tuple[str, dict[str, HoleType]] = (
    "BossInfo[$boss][0] == 0 ? (DummyNumber = $first, $$$) : BossInfo[$_][0] == 1 ? (DummyNumber = $second, $$$)"
    " : (DummyNumber = $third, $$$)",
    {"boss": DIGIT, "first": NUMBER, "second": NUMBER, "third": NUMBER},
)
MERITS: tuple[tuple[str, dict[str, HoleType]], ...] = (
    ("Tasks[2][$world][$index] / $per > random.randomFloat() + $offset",
     {"world": DIGIT, "index": DIGIT, "per": COUNT, "offset": NUMBER}),
    ("Tasks[2][$world][$index] / $per > random.randomFloat()", {"world": DIGIT, "index": DIGIT, "per": COUNT}),
)
BELOW: tuple[str, dict[str, HoleType]] = ("$limit > OptionsListAccount[$counter]", {"limit": COUNT, "counter": COUNT})
SPAWNS: tuple[tuple[str, dict[str, HoleType]], ...] = (
    ("min($cap, floor(pow(OptionsListAccount[$counter] - $offset, $power)))",
     {"cap": COUNT, "counter": COUNT, "offset": COUNT, "power": NUMBER}),
    ("min($cap, max(0, floor(pow(OptionsListAccount[$counter] - $offset, $power))))",
     {"cap": COUNT, "counter": COUNT, "offset": COUNT, "power": NUMBER}),
)



def _arguments(call: Node | None) -> list[Node]:
    arguments = call.child_by_field_name("arguments") if call is not None else None
    return list(arguments.named_children) if arguments is not None else []


def _called(node: Node | None, source: bytes, *names: str) -> bool:
    """Whether ``node`` calls a function written as one of ``names``."""
    return node is not None and node.type == "call_expression" and text_or_blank(node.child_by_field_name("function"), source) in names


def _block_called(node: Node | None, source: bytes, block: str) -> bool:
    """Whether ``node`` calls ``x._customBlock_<block>``, ``x`` a name."""
    function = node.child_by_field_name("function") if node is not None and node.type == "call_expression" else None
    receiver = function.child_by_field_name("object") if function is not None and function.type == "member_expression" else None
    return function is not None and receiver is not None and receiver.type == "identifier" and text_or_blank(
        function.child_by_field_name("property"), source) == f"_customBlock_{block}"


def _attribute(node: Node | None, source: bytes, name: str) -> bool:
    """Whether ``node`` is ``a.engine.getGameAttribute("name")``."""
    given = _arguments(node)
    return _called(node, source, "a.engine.getGameAttribute") and len(given) == 1 and given[0].type == "string" \
        and literal(given[0], source) == name


def _index(node: Node | None, source: bytes) -> tuple[Node, int] | None:
    """``(x, n)`` of ``x[n]``, ``n`` a whole number as written."""
    if node is None or node.type != "subscript_expression":
        return None
    index = node.child_by_field_name("index")
    held = node.child_by_field_name("object")
    said = text_or_blank(index, source)
    return (held, int(said)) if held is not None and index is not None and index.type == "number" and said.isdigit() else None


def _info(node: Node | None, source: bytes, field: int) -> int | None:
    """``b`` of ``BossInfo[b][field]``, ``b`` one digit."""
    outer = _index(node, source)
    if outer is None or outer[1] != field:
        return None
    inner = _index(outer[0], source)
    if inner is None or not _attribute(inner[0], source, "BossInfo") or not 0 <= inner[1] <= 9:
        return None
    return inner[1]


def _sets_health(statement: Node | None, source: bytes) -> bool:
    """Whether ``statement`` is a ``for`` that first sets ``x.gameAttributes.h.BossHP`` to a name."""
    if statement is None or statement.type != "for_statement":
        return False
    first = statement.child_by_field_name("initializer")
    if first is not None and first.type == "expression_statement" and first.named_children:
        first = first.named_children[0]
    if first is not None and first.type == "sequence_expression" and first.named_children:
        first = first.named_children[0]
    if first is None or first.type != "assignment_expression":
        return False
    left, right = first.child_by_field_name("left"), first.child_by_field_name("right")
    said = text_or_blank(left, source)
    head, _, rest = said.partition(".")
    return rest == "gameAttributes.h.BossHP" and head.isidentifier() and right is not None and right.type == "identifier"


def _last_declared(node: Node) -> Node | None:
    """The declaration ``node`` is the value of the last declarator of, or None."""
    declarator = node.parent
    declaration = declarator.parent if declarator is not None else None
    if declarator is None or declaration is None or declarator.type != "variable_declarator" \
            or declarator.child_by_field_name("value") != node or declaration.named_children[-1] != declarator:
        return None
    return declaration


def _own_health(root: Node, source: bytes) -> dict[int, int]:
    """Boss index -> where the scene ``init`` that sets ``BossHP`` to the row's health starts."""
    found: dict[int, int] = {}
    for one in occurrences(root, source, Literal("BossInfo")):
        call = one.parent.parent if one.parent is not None else None
        health = call.parent.parent if call is not None and call.parent is not None else None
        number = health.parent.parent if health is not None and health.parent is not None else None
        if number is None or not _called(number, source, "c.asNumber") or _info(health, source, 1) is None:
            continue
        declaration = _last_declared(number)
        if declaration is not None and _sets_health(declaration.next_named_sibling, source):
            found.setdefault(_info(health, source, 1) or 0, number.start_byte)
    if not found:
        raise FactNotFound("health: no scene sets BossHP from BossInfo")
    return found


def _enclosing_if(one: Node) -> Node | None:
    """The ``if`` whose condition holds ``one``."""
    node: Node | None = one
    while node is not None:
        parent = node.parent
        if parent is not None and parent.type == "if_statement" and parent.child_by_field_name("condition") == node:
            return parent
        node = parent
    return None


def _times_health(root: Node, source: bytes) -> tuple[int, int, list[Json]]:
    """The scene whose health is the row's times a multiplier per difficulty."""
    for one in occurrences(root, source, Literal("BossInfo")):
        statement = _enclosing_if(one)
        condition = statement.child_by_field_name("condition") if statement is not None else None
        tested = read_on(TIMES[0], canonical_of(condition), TIMES[1]) if condition is not None else None
        if statement is None or tested is None or not _sets_health(statement.next_named_sibling, source):
            continue
        times: list[Json] = [
            found["times"] for part in (statement.child_by_field_name("consequence"), statement.child_by_field_name("alternative"))
            if part is not None
            for node in sorted(canonical_of(part).walk(), key=lambda node: node.start)
            if (found := read_on(TIMES_HEALTH[0], node, TIMES_HEALTH[1])) is not None and found["boss"] == tested["boss"]
        ]
        if len(times) == 3:
            return whole(tested["boss"]), statement.start_byte, times
    raise FactNotFound("health: the multiplied scene is not the shape it was")


def _formula_health(root: Node, source: bytes) -> tuple[int, dict[str, Json]]:
    """The scene whose health is a ``Thingies`` formula, and the formula."""
    for one in occurrences(root, source, Name("_customBlock_Thingies")):
        call = one.parent.parent if one.parent is not None else None
        given = _arguments(call)
        if call is None or not _block_called(call, source, "Thingies") or len(given) != 3 or given[0].type != "string":
            continue
        declaration = _last_declared(call)
        if declaration is None or not _sets_health(declaration.next_named_sibling, source):
            continue
        name = str(literal(given[0], source))
        returned = branch_value(function_body(root, source, "Thingies"), source, name)
        formula = read_on(FORMULA[0], canonical_of(returned), FORMULA[1])
        if formula is None:
            raise FactNotFound(f"health: Thingies {name} is not a power of a save counter")
        declarator = call.parent
        return (declarator.start_byte if declarator is not None else call.start_byte), {
            "kind": "showdowns", "thingy": name, "base": formula["base"], "ratio": formula["ratio"],
            "counter": formula["counter"],
        }
    raise FactNotFound("health: no scene sets BossHP from Thingies")


def _raisable(root: Node, source: bytes) -> tuple[list[int], int]:
    """The bosses whose difficulty the door can raise, and the highest difficulty."""
    for one in occurrences(root, source, Literal("BossInfo")):
        test = one
        while test.parent is not None and test.type != "binary_expression":
            test = test.parent
        while test.parent is not None and test.type == "binary_expression" and operator(test) not in ("<", ">"):
            test = test.parent
        highest = read_on(RAISE[0], canonical_of(test), RAISE[1]) if test.type == "binary_expression" else None
        chain = test.parent
        if highest is None or chain is None or chain.type != "binary_expression" or operator(chain) != "&&" \
                or chain.child_by_field_name("right") != test:
            continue
        before = chain.child_by_field_name("left")
        if before is not None and before.type == "binary_expression" and operator(before) == "&&":
            before = before.child_by_field_name("right")
        if before is None or before.type != "parenthesized_expression":
            continue
        bosses = [_or_part(part, source) for part in _ors(unwrapped(before))]
        if bosses and all(boss is not None for boss in bosses):
            return [int(boss or 0) for boss in bosses], whole(highest["highest"])
    raise FactNotFound("difficulties: the door's raise is not the shape it was")


def _ors(node: Node) -> list[Node]:
    if node.type == "binary_expression" and operator(node) == "||":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is not None and right is not None:
            return [*_ors(left), right]
    return [node]


def _or_part(node: Node, source: bytes) -> int | None:
    found = read_on(RAISED[0], canonical_of(node), RAISED[1]) if node.type == "binary_expression" else None
    left = node.child_by_field_name("left")
    return whole(found["boss"]) if found is not None and left is not None and left.type == "number" else None


def _loads(root: Node, source: bytes) -> list[tuple[int, int]]:
    """Where each scene loads a damage row, and the row: ``t = DNSM, i = BossDetails[b][...], t.h.BossDmgValuesZ = i``."""
    loads = []
    for one in occurrences(root, source, Name("BossDmgValuesZ")):
        assigned = one.parent.parent if one.parent is not None else None
        listed = assigned.parent if assigned is not None else None
        if assigned is None or listed is None or listed.type != "sequence_expression" or assigned.type != "assignment_expression":
            continue
        items = list(listed.named_children)
        at = items.index(assigned)
        if at < 2:
            continue
        holder, row = items[at - 2], items[at - 1]
        dnsm = holder.child_by_field_name("right") if holder.type == "assignment_expression" else None
        value = row.child_by_field_name("right") if row.type == "assignment_expression" else None
        found = read_on(LOAD[0], canonical_of(value), LOAD[1]) if value is not None else None
        if found is None or not _attribute(dnsm, source, "DNSM"):
            continue
        function = dnsm.child_by_field_name("function") if dnsm is not None else None
        named = function.child_by_field_name("property") if function is not None else None
        loads.append(((named or dnsm).start_byte if dnsm is not None else assigned.start_byte, whole(found["row"])))
    return sorted(loads)


def _maps(root: Node, source: bytes) -> list[tuple[int, int, int]]:
    """Each ``x.CurrentMap = n``: where it starts and ends, and ``n``."""
    found = []
    for one in occurrences(root, source, Name("CurrentMap")):
        member = one.parent
        assigned = member.parent if member is not None else None
        value = assigned.child_by_field_name("right") if assigned is not None and assigned.type == "assignment_expression" else None
        if value is None or assigned is None or assigned.child_by_field_name("left") != member or value.type != "number" \
                or not text_or_blank(value, source).isdigit():
            continue
        found.append((one.start_byte, value.end_byte, int(text_or_blank(value, source))))
    return found


def _fights(root: Node, source: bytes) -> dict[str, Json]:
    starts: dict[int, int] = dict(_own_health(root, source))
    health: dict[int, dict[str, Json]] = {boss: {"kind": "row"} for boss in starts}
    times_boss, times_at, times = _times_health(root, source)
    starts[times_boss] = times_at
    health[times_boss] = {"kind": "row_times", "times": times}
    formula_at, formula = _formula_health(root, source)
    formula_boss = max(starts) + 1
    starts[formula_boss] = formula_at
    health[formula_boss] = formula
    loads = _loads(root, source)
    maps = _maps(root, source)
    raisable, highest = _raisable(root, source)
    # A scene runs from its `init` to the next boss scene's, and no further than SCENE.
    order = sorted(starts.values())
    fights: list[Json] = []
    for boss in sorted(starts):
        at = starts[boss]
        later = [one for one in order if one > at]
        end = min([at + SCENE, *later[:1]])
        place = next((number for begin, finish, number in maps if at <= begin and finish <= end), None)
        rows = [row for where, row in loads if at < where < end]
        fights.append({
            "boss": boss,
            "map": place,
            "health": health[boss],
            # A scene that loads no list keeps the one the door loaded: the boss's own.
            "damage_row": rows[0] if rows else boss,
            "difficulties": highest + 1 if boss in raisable else 1,
        })
    if [table(one)["boss"] for one in fights] != list(range(len(fights))):
        raise FactNotFound(f"fights: bosses {sorted(starts)} are not one run from 0")
    return {"fights": fights}


def _within(tree: Canon, low: int, high: int) -> list[Canon]:
    return sorted((one for one in tree.walk() if low <= one.start and one.end <= high), key=lambda one: one.start)


def _first(wanted: tuple[str, dict[str, HoleType]], nodes: list[Canon]) -> dict[str, Json] | None:
    return next((found for one in nodes if (found := read_on(wanted[0], one, wanted[1])) is not None), None)


def _emperor_hit(root: Node, source: bytes, thingy: str) -> dict[str, Json]:
    for one in occurrences(root, source, Name("_customEvent_Boss_HIT")):
        pair = one.parent
        value = pair.child_by_field_name("value") if pair is not None and pair.type == "pair" else None
        if value is None or value.type != "function_expression":
            continue
        nodes = _within(canonical_of(value), one.start_byte, one.start_byte + HIT_WITHIN)
        share, cap = _first(SHARE, nodes), _first(CAP, nodes)
        heal = next((found for node in nodes if (found := read_on(HEAL[0], node, HEAL[1])) is not None
                     and found["name"] == thingy), None)
        if share is None or cap is None or heal is None:
            raise FactNotFound("hit: Boss_HIT is not the shape it was")
        return {"max_hp_divisor": share["divisor"], "cap": cap["cap"], "heal": heal["heal"]}
    raise FactNotFound("hit: no Boss_HIT event")


def _map_test(node: Node | None, source: bytes) -> int | None:
    """``n`` of ``n == a.engine.getGameAttribute("CurrentMap")``."""
    if node is None or node.type != "binary_expression" or operator(node) != "==":
        return None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    said = text_or_blank(left, source)
    return int(said) if left is not None and left.type == "number" and said.isdigit() and _attribute(right, source, "CurrentMap") else None


def _minion_heal(root: Node, source: bytes) -> dict[str, Json]:
    for one in occurrences(root, source, Literal("CurrentMap")):
        test = one.parent.parent.parent if one.parent is not None and one.parent.parent is not None else None
        map_at = _map_test(test, source)
        joined = test.parent if test is not None else None
        outer = joined.parent if joined is not None else None
        if map_at is None or joined is None or outer is None or joined.type != "binary_expression" \
                or operator(joined) != "&&" or joined.child_by_field_name("right") != test \
                or outer.type != "binary_expression" or operator(outer) != "&&" or outer.child_by_field_name("left") != joined:
            continue
        monster = _monster_test(joined.child_by_field_name("left"), source)
        body = outer.child_by_field_name("right")
        if monster is None or body is None or body.type != "parenthesized_expression":
            continue
        start = body.start_byte + 1
        delay = _delay(body, source, start + MINION_WITHIN)
        shares = _first(SHARES, _within(canonical_of(body), start, start + MINION_WITHIN))
        if delay is None or shares is None:
            raise FactNotFound("minion: the heal is not the shape it was")
        return {"monster": monster, "map": map_at, "boss": shares["boss"], "delay": delay,
                "percent": [shares["first"], shares["second"], shares["third"]]}
    raise FactNotFound("minion: no monster tied to a boss map")


def _monster_test(node: Node | None, source: bytes) -> str | None:
    """``m`` of ``"m" == this._MonsterType``."""
    if node is None or node.type != "binary_expression" or operator(node) != "==":
        return None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or left.type != "string" or text_or_blank(right, source) != "this._MonsterType":
        return None
    return str(literal(left, source))


def _delay(body: Node, source: bytes, end: int) -> float | None:
    """The delay of the first ``c.runLater(n, function () { if (.5 < c.asNumber(...)) ... })`` in ``body``."""
    stack = [body]
    found: list[tuple[int, float]] = []
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if not _called(node, source, "c.runLater") or node.end_byte > end:
            continue
        given = _arguments(node)
        if len(given) < 2 or given[0].type != "number":
            continue
        function = unwrapped(given[1])
        block = function.child_by_field_name("body") if function.type == "function_expression" else None
        first = block.named_children[0] if block is not None and block.named_children else None
        condition = first.child_by_field_name("condition") if first is not None and first.type == "if_statement" else None
        test = unwrapped(condition) if condition is not None else None
        while test is not None and test.type == "binary_expression" and operator(test) == "&&":
            test = test.child_by_field_name("left")
        if test is None or test.type != "binary_expression" or operator(test) != "<" \
                or text_or_blank(test.child_by_field_name("left"), source) != ".5" \
                or not _called(test.child_by_field_name("right"), source, "c.asNumber"):
            continue
        found.append((node.start_byte, float(text_or_blank(given[0], source))))
    return min(found)[1] if found else None


def _round_ends(root: Node, source: bytes) -> int:
    for one in occurrences(root, source, Literal("_customEvent_Minigame_over")):
        call = one.parent.parent if one.parent is not None else None
        listed = call.parent if call is not None else None
        group = listed.parent if listed is not None else None
        joined = group.parent if group is not None else None
        if not _called(call, source, "c.shoutToScene") or listed is None or listed.type != "sequence_expression" \
                or group is None or group.type != "parenthesized_expression" or joined is None \
                or joined.type != "binary_expression" or operator(joined) != "&&":
            continue
        items = listed.named_children
        stuff = items[0] if len(items) == 2 else None
        target = stuff.child_by_field_name("left") if stuff is not None and stuff.type == "assignment_expression" else None
        value = stuff.child_by_field_name("right") if stuff is not None else None
        if target is None or not text_or_blank(target, source).endswith("._STUFF[6]") or text_or_blank(value, source) != "-1":
            continue
        map_at = _map_test(joined.child_by_field_name("left"), source)
        if map_at is not None:
            return map_at
    raise FactNotFound("round: no hit ends a minigame")


def _splices(root: Node, source: bytes, start: int, end: int) -> list[dict[str, Json]]:
    """Each ``x._DummyList3.push("item"), x._DummyList3.push(n)`` in the handler, with the tests just before it."""
    pushes = [one for one in occurrences(root, source, Name("_DummyList3")) if start <= one.start_byte < end]
    splices = [one.start_byte for one in occurrences(root, source, Name("splice")) if start <= one.start_byte < end]
    out = []
    for one in pushes:
        push = _push(one, source)
        if push is None or push.type != "call_expression":
            continue
        listed = push.parent
        if listed is None or listed.type != "sequence_expression":
            continue
        items = listed.named_children
        at = items.index(push)
        given = _arguments(push)
        following = _push_value(items[at + 1], source) if at + 1 < len(items) else None
        if len(given) != 1 or given[0].type != "string" or following is None:
            continue
        begin = push.start_byte
        low = max(start, begin - SPLICE_BEFORE)
        earlier = [where for where in splices if low <= where < begin]
        low = earlier[-1] + 1 if earlier else low
        tests = _within(canonical_of(_statement_of(push)), low, begin)
        merit = next((found for node in reversed(tests) for wanted in MERITS
                      if (found := read_on(wanted[0], node, wanted[1])) is not None), None)
        below = next((found for node in reversed(tests) if (found := read_on(BELOW[0], node, BELOW[1])) is not None), None)
        record: dict[str, Json] = {"item": str(literal(given[0], source)), "quantity": following}
        if merit is not None:
            record["merit"] = {"world": merit["world"], "index": merit["index"], "per": decimal(merit["per"]),
                               "offset": decimal(merit.get("offset", 0.0))}
        if below is not None:
            record["below"] = {"counter": below["counter"], "limit": decimal(below["limit"])}
        out.append(record)
    return out


def _push(one: Node, source: bytes) -> Node | None:
    """The call ``x._DummyList3.push(...)`` around a ``_DummyList3`` name."""
    member = one.parent
    pushed = member.parent if member is not None else None
    call = pushed.parent if pushed is not None else None
    if pushed is None or call is None or pushed.type != "member_expression" \
            or text_or_blank(pushed.child_by_field_name("property"), source) != "push":
        return None
    receiver = member.child_by_field_name("object") if member is not None else None
    return call if receiver is not None and receiver.type == "identifier" else None


def _push_value(node: Node, source: bytes) -> float | None:
    """``n`` of ``x._DummyList3.push(n)``."""
    function = node.child_by_field_name("function") if node.type == "call_expression" else None
    target = function.child_by_field_name("object") if function is not None and function.type == "member_expression" else None
    given = _arguments(node)
    if target is None or not text_or_blank(target, source).endswith("._DummyList3") or len(given) != 1:
        return None
    return float(text_or_blank(given[0], source)) if given[0].type == "number" else None


def _statement_of(node: Node) -> Node:
    """The statement holding ``node``: the code its tests are read in."""
    while node.parent is not None and node.parent.type not in ("statement_block", "program"):
        node = node.parent
    return node


def _kills(root: Node, source: bytes) -> list[dict[str, Json]]:
    marks = []
    for one in occurrences(root, source, Name("DummyText3")):
        member = one.parent
        assigned = member.parent if member is not None else None
        value = assigned.child_by_field_name("right") if assigned is not None and assigned.type == "assignment_expression" else None
        if value is None or assigned is None or value.type != "string" or assigned.child_by_field_name("left") != member \
                or text_or_blank(member.child_by_field_name("object") if member is not None else None, source) != "a.engine.gameAttributes.h":
            continue
        key = str(literal(value, source))
        if _kill_key(key):
            marks.append((assigned.start_byte, key))
    groups: list[list[tuple[int, str]]] = []
    for mark in marks:
        if groups and mark[0] - groups[-1][-1][0] < MARKS_APART:
            groups[-1].append(mark)
        else:
            groups.append([mark])
    lengths = sorted(one.end_byte for one in occurrences(root, source, Name("_DummyList")) if _counted(one, source))
    kills: list[dict[str, Json]] = []
    for group in groups:
        start = group[0][0]
        end = next((at for at in lengths if at > start), -1)
        rolls = sum(1 for one in occurrences(root, source, Name("_customBlock_GenerateMonsterDrops"))
                    if start <= one.start_byte < end and _rolls_once(one, source))
        splices = _splices(root, source, start, end) if end >= 0 else []
        if end < 0 or not rolls or not splices:
            raise FactNotFound(f"kill: the handler for {group[0][1]} is not the shape it was")
        kills.append({"monsters": [key for _, key in group], "rolls": rolls, "splices": [*splices]})
    if len(kills) < 2:
        raise FactNotFound(f"kill: {len(kills)} boss kill handlers")
    return kills


def _kill_key(key: str) -> bool:
    """``wolf`` or ``Boss`` and a digit, then one capital at most."""
    for head in ("wolf", "Boss"):
        if key.startswith(head):
            rest = key[len(head):]
            if head == "Boss":
                if not rest[:1].isdigit():
                    return False
                rest = rest[1:]
            return rest == "" or (len(rest) == 1 and "A" <= rest <= "Z")
    return False


def _counted(one: Node, source: bytes) -> bool:
    """Whether a ``_DummyList`` name is read as ``x._DummyList.length`` ending a loop's test."""
    member = one.parent
    length = member.parent if member is not None else None
    return length is not None and length.type == "member_expression" \
        and text_or_blank(length.child_by_field_name("property"), source) == "length" \
        and source[length.end_byte : length.end_byte + 1] == b";"


def _rolls_once(one: Node, source: bytes) -> bool:
    """Whether the block named is called with 1 roll: ``GenerateMonsterDrops(1, ...)``."""
    call = one.parent.parent if one.parent is not None else None
    given = _arguments(call)
    return _block_called(call, source, "GenerateMonsterDrops") and bool(given) and text_or_blank(given[0], source) == "1"


def _spawns(root: Node, source: bytes) -> list[dict[str, Json]]:
    spawns: dict[str, dict[str, Json]] = {}
    creates = [one for one in occurrences(root, source, Name("_customBlock_CreateMonster"))
               if _block_called(one.parent.parent if one.parent is not None else None, source, "CreateMonster")]
    for limit in _spawn_limits(root, source):
        call = next((one.parent.parent for one in creates
                     if limit.end_byte <= one.start_byte < limit.end_byte + SPAWN_WITHIN and one.parent is not None
                     and _arguments(one.parent.parent) and _arguments(one.parent.parent)[0].type == "string"), None)
        given = _arguments(call)
        if call is None:
            continue
        read = next((one for wanted in SPAWNS if (one := read_on(wanted[0], canonical_of(limit), wanted[1])) is not None), None)
        if read is None:
            continue
        monster = str(literal(given[0], source))
        one = {"monster": monster, "counter": read["counter"], "offset": decimal(read["offset"]),
               "power": read["power"], "cap": read["cap"]}
        held = spawns.setdefault(monster, one)
        if held != one:
            raise FactNotFound(f"spawns: {monster} has two schedules")
    if not spawns:
        raise FactNotFound("spawns: no world-boss schedule")
    return list(spawns.values())


def _spawn_limits(root: Node, source: bytes) -> list[Node]:
    """Each ``Math.min(cap, [Math.max(0,] Math.floor(Math.pow(c.asNumber(OptionsListAccount[k]) - o, p)))``."""
    found: dict[int, Node] = {}
    for one in occurrences(root, source, Literal("OptionsListAccount")):
        node: Node | None = one.parent.parent if one.parent is not None else None
        read = node.parent if node is not None else None
        number = read.parent.parent if read is not None and read.parent is not None else None
        less = number.parent if number is not None else None
        power = less.parent.parent if less is not None and less.parent is not None else None
        if not _called(number, source, "c.asNumber") or less is None or less.type != "binary_expression" \
                or operator(less) != "-" or not _called(power, source, "Math.pow"):
            continue
        floor = power.parent.parent if power is not None and power.parent is not None else None
        outer = floor.parent.parent if floor is not None and floor.parent is not None else None
        if _called(outer, source, "Math.max"):
            outer = outer.parent.parent if outer is not None and outer.parent is not None else None
        if _called(floor, source, "Math.floor") and _called(outer, source, "Math.min") and outer is not None:
            found[outer.start_byte] = outer
    return [found[at] for at in sorted(found)]


def _read(root: Node, source: bytes) -> Record:
    fights = _fights(root, source)
    formula = next(table(table(one)["health"]) for one in entries(fights, "fights") if table(table(one)["health"])["kind"] == "showdowns")
    return {
        **fights,
        "emperor_hit": _emperor_hit(root, source, dug(formula["thingy"], str)),
        "minion_heal": _minion_heal(root, source),
        "round_ends_on_map": _round_ends(root, source),
        "kills": [*_kills(root, source)],
        "spawns": [*_spawns(root, source)],
    }
