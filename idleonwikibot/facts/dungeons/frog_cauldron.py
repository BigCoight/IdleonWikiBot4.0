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

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    holds_token,
    literal,
    matches,
    text_of,
    tokens,
    unwrapped,
)
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The dungeon's behaviour, which sets the stages.
DUNGEON = "scripts.ActorEvents_498"

#: The parts' item ids share this prefix; the number after it is the part.
PART = "DungeonA"

#: The cauldron's summon triggers share this prefix.
SPAWN = "MobSpawn"

#: The two shapes of an arm: a ternary's consequence, and the right of ``&&``.
ARMS = (
    ("ternary_expression", "condition", "consequence"),
    ("binary_expression", "left", "right"),
)


def read_frog_cauldron(root: Node, source: bytes) -> Record:
    """``{"parts": [...], "stages": [...], "chops": [...]}``.

    ``chops`` holds each stage the ChopTree chain names, then its fallback arm,
    for every other stage, with ``stage`` None.

    Raises:
        FactNotFound: If a place is not in the shape above, or a stage's slot
            is spent by more than one part.
    """
    drops = _drops(root, source)
    spawns = _spawns(root, source)
    parts = [
        {
            "part": n,
            "item": f"{PART}{n}",
            **drops.get(n, {}),
            "summons": spawns[n]["monster"] if n in spawns else None,
        }
        for n in sorted(set(drops) | set(spawns))
    ]
    chops = _chops(root, source)
    return {
        "parts": parts,
        "stages": _stages(root, source, spawns),
        "chops": [{"stage": stage, **chop} for stage, chop in chops.items()],
    }


#: What a ChopTree arm sets: its threshold, hatchet key and monster.
CHOP_FIELDS = ("DungActDN", "DungActDN2", "DungActDN3")


def _numbered(node: Node, source: bytes, prefix: str) -> bool:
    """Whether a string reads ``prefix`` then a number: ``MobSpawn3``."""
    said = text_of(node, source)
    return said.startswith(prefix) and said[len(prefix) :].isdigit()


def _spends(node: Node, source: bytes) -> bool:
    """Whether a value ends ``- 1``, or ``- 1)``: a slot spent by one."""
    written = tokens(node, source)
    return written[-2:] == ["-", "1"] or written[-3:] == ["-", "1", ")"]


def _reads_stage(node: Node, source: bytes) -> bool:
    """Whether ``node`` ends reading ``_DungINFO[0]``, the stage."""
    return tokens(node, source)[-4:] == ["_DungINFO", "[", "0", "]"]


def _drops(root: Node, source: bytes) -> dict[int, dict[str, Any]]:
    """Part number -> the monster that drops it and the percent before the drop rate."""
    found: dict[int, dict[str, Any]] = {}
    for one in matches(
        root,
        "((call_expression function: (member_expression property: (property_identifier) @name)"
        " arguments: (arguments . (string (string_fragment) @item))) @call"
        ' (#eq? @name "_customBlock_DropSomething"))',
    ):
        if not _numbered(one["item"], source, PART):
            continue
        part = int(text_of(one["item"], source)[len(PART) :])
        test = _enclosing_if(one["call"])
        chance = _enclosing_and(one["call"], source)
        if test is None or chance is None:
            continue
        monster = _compared_string(test.child_by_field_name("condition"), source)
        percent = _percent(chance.child_by_field_name("left"), source)
        if monster is None or percent is None:
            raise FactNotFound(f"the drop of {PART}{part} is not `monster == ... && chance`")
        if part in found:
            raise FactNotFound(f"{PART}{part} drops in two places")
        found[part] = {"source": monster, "percent": percent}
    if not found:
        raise FactNotFound(f"no monster drops a {PART} part")
    return found


def _enclosing_if(node: Node) -> Node | None:
    while node.parent is not None:
        node = node.parent
        if node.type == "if_statement":
            return node
    return None


def _enclosing_and(node: Node, source: bytes) -> Node | None:
    parent = node.parent
    while parent is not None and parent.type == "parenthesized_expression":
        parent = parent.parent
    if parent is not None and parent.type == "binary_expression" and _operator(parent, source) == "&&":
        return parent
    return None


def _operator(node: Node, source: bytes) -> str:
    operator = node.child_by_field_name("operator")
    return text_of(operator, source) if operator is not None else ""


def _compared_string(condition: Node | None, source: bytes) -> str | None:
    """The string of ``"x" == ...``."""
    if condition is None:
        return None
    condition = unwrapped(condition)
    left = condition.child_by_field_name("left") if condition.type == "binary_expression" else None
    if left is None or unwrapped(left).type != "string":
        return None
    return str(literal(unwrapped(left), source))


def _percent(comparison: Node | None, source: bytes) -> float | None:
    """The ``N`` of ``100*random() < N*...``."""
    if comparison is None or comparison.type != "binary_expression":
        return None
    right = comparison.child_by_field_name("right")
    while right is not None and right.type == "binary_expression":
        right = right.child_by_field_name("left")
    if right is None or right.type != "number":
        return None
    return float(parse_number(text_of(right, source)))


def _spawns(root: Node, source: bytes) -> dict[int, dict[str, Any]]:
    """Per ``MobSpawn<n>``: the monster it creates, and the slots it spends.

    ``slots`` maps a slot to the stage a guard limits the spend to, or
    ``None`` where it is spent at every stage.
    """
    found: dict[int, dict[str, Any]] = {}
    for kind, test, then in ARMS:
        for one in matches(
            root,
            f"(({kind} {test}: (binary_expression left: (string (string_fragment) @key))"
            f" {then}: (_) @then))",
        ):
            if not _numbered(one["key"], source, SPAWN):
                continue
            part = int(text_of(one["key"], source)[len(SPAWN) :])
            monsters = [
                text_of(hit["monster"], source)
                for hit in matches(
                    one["then"],
                    "((call_expression function: (member_expression property: (property_identifier) @name)"
                    " arguments: (arguments . (string (string_fragment) @monster)))"
                    ' (#eq? @name "_customBlock_CreateMonster"))',
                )
            ]
            found[part] = {
                "monster": monsters[0] if len(monsters) == 1 else None,
                "slots": _spent(one["then"], source),
            }
    if not found:
        raise FactNotFound(f"no {SPAWN} trigger")
    return found


def _spent(node: Node, source: bytes) -> dict[int, int | None]:
    """Every ``this._DungINFO[k] = ... + -1`` under ``node``, with its stage guard."""
    spent: dict[int, int | None] = {}
    for one in matches(
        node,
        "((assignment_expression left: (subscript_expression object: (member_expression"
        " property: (property_identifier) @list) index: (number) @slot) right: (_) @value) @set"
        ' (#eq? @list "_DungINFO"))',
    ):
        if not _spends(one["value"], source):
            continue
        spent[int(parse_number(text_of(one["slot"], source)))] = _guard(one["set"], node, source)
    return spent


def _guard(node: Node, top: Node, source: bytes) -> int | None:
    """The ``k`` of a ``k == _DungINFO[0] && (...)`` between ``node`` and ``top``."""
    while node.parent is not None and node != top:
        parent = node.parent
        if parent.type == "binary_expression" and parent.child_by_field_name("right") == node:
            stage = _stage_test(parent.child_by_field_name("left"), source)
            if stage is not None:
                return stage
        node = parent
    return None


def _stage_test(node: Node | None, source: bytes) -> int | None:
    """The ``k`` of ``k == x._DungINFO[0]``, or None."""
    if node is None or node.type != "binary_expression":
        return None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or right is None or left.type != "number":
        return None
    if not text_of(right, source).endswith("_DungINFO[0]"):
        return None
    return int(parse_number(text_of(left, source)))


def _stages(root: Node, source: bytes, spawns: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    """Each stage's ingredient counts, by part."""
    prototype = behaviour_prototype(root, source, DUNGEON)
    first = [
        one["then"]
        for one in matches(
            prototype,
            "((binary_expression left: (_) @test right: (_) @then))",
        )
        if holds_token(one["test"], source, "_customBlock_Dungon")
        and tokens(one["then"], source)[:4] == ["(", "this", ".", "_DungINFO"]
    ]
    if len(first) != 1:
        raise FactNotFound(f"the dungeon's first stage is set {len(first)} times, not once")
    arms: dict[int, list[Node]] = {0: [first[0]]}
    for kind, test, then in ARMS:
        for one in matches(
            prototype,
            f"(({kind} {test}: (binary_expression left: (number) @stage right: (_) @reads)"
            f" {then}: (_) @then))",
        ):
            if not _reads_stage(one["reads"], source):
                continue
            arms.setdefault(int(parse_number(text_of(one["stage"], source))), []).append(one["then"])
    stages = []
    for stage, nodes in sorted(arms.items()):
        found = [counts for counts in (_counts(one, source, stage, spawns) for one in nodes) if counts]
        if len(found) > 1 and any(one != found[0] for one in found):
            raise FactNotFound(f"stage {stage} is set to different ingredients in {len(found)} places")
        counts = found[0] if found else {}
        if counts:
            stages.append({
                "stage": stage,
                "ingredients": [
                    {"part": part, "count": count} for part, count in sorted(counts.items())
                ],
            })
    return stages


def _counts(
    node: Node, source: bytes, stage: int, spawns: dict[int, dict[str, Any]]
) -> dict[int, int]:
    """``_DungINFO[k] = n`` in ``node``'s sequence, by the part that spends slot ``k`` at ``stage``.

    Raises:
        FactNotFound: If two parts spend one slot at the stage, or one part's
            slots are set to different counts.
    """
    node = unwrapped(node)
    items = node.named_children if node.type == "sequence_expression" else [node]
    # A comma sequence nests to the right: (a, (b, (c, d))).
    while len(items) == 2 and items[-1].type == "sequence_expression":
        items = [items[0], *items[-1].named_children]
    set_to: dict[int, int] = {}
    for item in items:
        item = unwrapped(item)
        left, right = item.child_by_field_name("left"), item.child_by_field_name("right")
        if item.type != "assignment_expression" or left is None or right is None:
            continue
        index = left.child_by_field_name("index") if left.type == "subscript_expression" else None
        if index is not None and index.type == "number" and right.type == "number":
            set_to[int(parse_number(text_of(index, source)))] = int(parse_number(text_of(right, source)))
    counts: dict[int, int] = {}
    for slot, count in set_to.items():
        # A spend guarded to this stage outranks one made at every stage.
        spenders = [part for part, spawn in spawns.items() if spawn["slots"].get(slot, -1) == stage]
        spenders = spenders or [
            part for part, spawn in spawns.items() if slot in spawn["slots"] and spawn["slots"][slot] is None
        ]
        if not spenders:
            continue
        if len(spenders) > 1:
            raise FactNotFound(f"stage {stage}: slot {slot} is spent by parts {spenders}")
        if counts.get(spenders[0], count) != count:
            raise FactNotFound(f"stage {stage}: part {spenders[0]}'s slots hold different counts")
        counts[spenders[0]] = count
    return counts


def _chops(root: Node, source: bytes) -> dict[int | None, dict[str, Any]]:
    """Per stage, and for any other (``None``): the ChopTree threshold, hatchet key and monster."""
    chains = [
        one["chain"]
        for one in matches(
            root,
            "((ternary_expression condition: (binary_expression left: (number) right: (_) @reads)) @chain"
            ")",
        )
        if _reads_stage(one["reads"], source) and holds_token(one["chain"], source, "DungActDN3")
    ]
    outer = [
        one
        for one in chains
        if not any(other != one and other.start_byte <= one.start_byte < other.end_byte for other in chains)
    ]
    if len(outer) != 1:
        raise FactNotFound(f"ChopTree's stage chain is found {len(outer)} times, not once")
    found: dict[int | None, dict[str, Any]] = {}
    node = outer[0]
    while node.type == "ternary_expression":
        stage = _stage_test(node.child_by_field_name("condition"), source)
        then, rest = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
        if stage is None or then is None or rest is None:
            raise FactNotFound("a ChopTree arm is not `stage == ... ? (...) : ...`")
        found[stage] = _chop(then, source)
        node = unwrapped(rest)
    found[None] = _chop(node, source)
    return found


def _chop(node: Node, source: bytes) -> dict[str, Any]:
    values = {
        text_of(one["field"], source): literal(one["value"], source)
        for one in matches(
            node,
            "((assignment_expression left: (member_expression property: (property_identifier) @field)"
            " right: [(number) (string)] @value))",
        )
        if text_of(one["field"], source) in CHOP_FIELDS
    }
    if set(values) != {"DungActDN", "DungActDN2", "DungActDN3"}:
        raise FactNotFound(f"a ChopTree arm sets {sorted(values)}")
    return {"threshold": values["DungActDN"], "hatchet": values["DungActDN2"], "summons": values["DungActDN3"]}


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
    read=read_frog_cauldron,
    gives=FrogCauldronRecord,
)
