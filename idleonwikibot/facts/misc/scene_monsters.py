"""Which monsters a map's own code spawns, beyond the ones its file places.

Two places spawn a monster by its id:

- **A map's own behaviour**, ``scripts.SceneEvents_<scene id>``: its handlers set
  ``dummyMonsterTYPE = "babayaga"`` and create the actor, or call
  ``CreateMonster("mini6a", node, x)``. A call is placed in a scene by which
  scene's prototype it sits inside (:func:`extract.scene_code._scene_bodies`),
  not by which is nearest -- every scene behaviour shares the same handlers'
  shape.
- **An item's drop handler**, outside any scene: a quest item dropped on one map
  calls up a monster, ``52 == CurrentMap && ... && (... CreateMonster("babaHour", 0, 225))``.

The record: ``{"scenes": {"<scene id>": [ids]}, "drops": {"<map index>": [ids]}}``,
each list in the order the code first names the monster. It holds everything
the code spawns -- nodes, critters, boss parts, tutorial monsters too; which of
them a table shows is the reader's choice.

Each scene's body is walked on the syntax tree. A drop is the first call
after a ``N == CurrentMap &&`` test, within :data:`REACH` bytes and before the
code reads ``CurrentMap`` again.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections.abc import Callable

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    matches,
    strings_equal_to,
    text_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.misc.scene_portals import (
    acts_in_order,
    called,
    property_of,
    scene_nodes,
)
from idleonwikibot.models._core.base import Model

#: Every call of the block that makes a monster.
CREATED = (
    "((call_expression function: (member_expression property: (property_identifier) @p)"
    ' arguments: (arguments . (string) @id)) @call (#eq? @p "_customBlock_CreateMonster"))'
)


def _ordered(ids: list[str]) -> list[str]:
    return list(dict.fromkeys(ids))


def _word(value: object) -> str | None:
    """A literal that is one word, as the game names a monster or a picture."""
    return value if isinstance(value, str) and value and value.replace("_", "").isalnum() else None


def _assigned(node: Node, source: bytes, name: str) -> str | None:
    """``<x>.<name> = "<word>"``: the word."""
    if node.type != "assignment_expression":
        return None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or right is None or right.type != "string" or property_of(left, source) != name:
        return None
    return _word(literal(right, source))


def _first_word(node: Node, source: bytes, method: str) -> str | None:
    """``<x>.<method>("<word>", ...)``: the word."""
    name, arguments = called(node, source)
    if name != method or not arguments or arguments[0].type != "string":
        return None
    return _word(literal(arguments[0], source))


def _spawned(node: Node, source: bytes) -> str | None:
    return _assigned(node, source, "dummyMonsterTYPE") or _first_word(node, source, "_customBlock_CreateMonster")


def _pictured(node: Node, source: bytes) -> str | None:
    return _first_word(node, source, "setAnimation") or _assigned(node, source, "DummyText3")


def _per_scene(root: Node, source: bytes, named: Callable[[Node, bytes], str | None]) -> dict[str, list[str]]:
    scenes: dict[str, list[str]] = {}
    for scene, body in scene_nodes(root):
        found = _ordered([one for node in acts_in_order(body) if (one := named(node, source)) is not None])
        if found:
            scenes[str(scene)] = found
    return scenes


#: How far past a map test its drop is looked for.
REACH = 1500

#: ``N == a.engine.getGameAttribute("CurrentMap")``: a map test.
MAP_TEST = '(binary_expression left: (number) @map operator: "==" right: (_) @read) @test'


def _then(test: Node) -> bool:
    """Whether ``&&`` follows ``test``: it ends the left side of an ``&&``."""
    node = test
    while node.parent is not None and node.parent.type == "binary_expression" and node.parent.child_by_field_name("right") == node:
        node = node.parent
    parent = node.parent
    operator = parent.child_by_field_name("operator") if parent is not None and parent.type == "binary_expression" else None
    return operator is not None and operator.type == "&&" and parent is not None and parent.child_by_field_name("left") == node


def _map_test(test: Node, source: bytes) -> int | None:
    """``N == a.engine.getGameAttribute("CurrentMap")``: ``N``."""
    if test.type != "binary_expression" or text_of(test.child_by_field_name("operator") or test, source) != "==":
        return None
    left, right = test.child_by_field_name("left"), test.child_by_field_name("right")
    if left is None or right is None or left.type != "number" or not strings_equal_to(right, "CurrentMap"):
        return None
    return int(literal(left, source))


def read_scene_monsters(root: Node, source: bytes) -> Record:
    """``{"scenes": {scene: [ids]}, "drops": {map: [ids]}}``.

    Raises:
        FactNotFound: If no scene behaviour spawns a monster.
    """
    scenes = _per_scene(root, source, _spawned)
    if not scenes:
        raise FactNotFound("no scene behaviour spawns a monster in the known shape")
    inside = [(body.start_byte, body.end_byte) for _scene, body in scene_nodes(root)]
    calls = sorted((one["call"].start_byte, _word(literal(one["id"], source))) for one in matches(root, CREATED))
    reads = sorted(one.start_byte for one in strings_equal_to(root, "CurrentMap"))
    drops: dict[str, list[str]] = {}
    tests = {(one["test"].start_byte, one["test"].end_byte): one for one in matches(root, MAP_TEST)}
    for (start, end), one in sorted(tests.items()):
        if any(low <= start < high for low, high in inside) or not strings_equal_to(one["read"], "CurrentMap") \
                or not _then(one["test"]):
            continue
        after = bisect_right(reads, end)
        stop = min(end + REACH, reads[after] if after < len(reads) else end + REACH)
        found = next((monster for at, monster in calls[bisect_left(calls, (end, "")):] if at < stop), None)             if calls else None
        first = calls[bisect_left(calls, (end, ""))][0] if bisect_left(calls, (end, "")) < len(calls) else None
        if found is None or first is None or first >= stop:
            continue
        drops.setdefault(str(int(literal(one["map"], source))), []).append(found)
    return {"scenes": scenes, "drops": {key: _ordered(ids) for key, ids in drops.items()}}


def read_scene_pictures(root: Node, source: bytes) -> Record:
    """``{"scenes": {scene: [pictures]}}``.

    A placed actor's picture is set with ``getActor(n).setAnimation("Woodsman")``;
    an actor the scene makes takes the picture written to ``DummyText3`` before
    ``createRecycledActor`` (``Doggy``, ``Raft``). The same variable carries a
    popup's text elsewhere (``KillDialogueEarly``), so a reader keeps only the
    pictures it can name.

    Raises:
        FactNotFound: If no scene behaviour names a picture.
    """
    scenes = _per_scene(root, source, _pictured)
    if not scenes:
        raise FactNotFound("no scene behaviour names a picture in the known shape")
    return {"scenes": scenes}


class ScenePicturesRecord(Model):
    """The ``scene_pictures`` record."""

    scenes: dict[str, list[str]]


SCENE_PICTURES = Fact(
    name="scene_pictures",
    at=WHOLE_FILE,
    about="every picture each map's own code gives an actor it placed or makes",
    read=read_scene_pictures,
    gives=ScenePicturesRecord,
)


class SceneMonstersRecord(Model):
    """The ``scene_monsters`` record."""

    scenes: dict[str, list[str]]
    drops: dict[str, list[str]]


SCENE_MONSTERS = Fact(
    name="scene_monsters",
    at=WHOLE_FILE,
    about="which monsters each map's own code spawns, and which a quest item's drop calls up on a map",
    read=read_scene_monsters,
    gives=SceneMonstersRecord,
)
