"""What the code checks before it hands a talent book over: a chat phrase, a kill, an island.

Three handlers give books whose source the grant alone does not say:

- **Chat**: ``if ("PHRASE" == this._ChatBubbleText) if (-1 == SkillLevelsMAX[t])``:
  typing the phrase unlocks talent ``t``. The phrase is kept as the game
  compares it in mixed case, where it compares an upper-case copy too.
- **Kills**: ``("m1" == this._MonsterType || "m2" == this._MonsterType) && 0 < Tasks[2][s][r]
  && (...) && K * (1 + P * Tasks[2][s][r] / 100) > randomFloat() && (.5 < randomFloat()
  ? DropSomething("TalentBook1", "CODE" + ...) : DropSomething("TalentBook1", "CODE" + ...))``:
  killing one of the monsters with merit row ``r`` of shop ``s`` bought drops a
  book at ``K``, times ``1 + P%`` per purchase, one of the books by an even split.
- **Islands**: ``if (N == this._GenINFO[1]) ... DropSomething("TalentBook1", CODE, ...)``:
  island ``N``'s shop sells the book, at chance ``F`` where ``F > randomFloat()`` guards it.

The handlers are found from the phrase's field and the book's name; each test
is read by a pattern on its canonical tree.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models.base import Model

BOOK = "TalentBook1"
NUMBER = Number(0, 1e12)
COUNT = Int(0, 10**9)
#: A phrase compared, as typed or upper-cased.
PHRASES = (("$phrase == $_._ChatBubbleText", {"phrase": Text()}),
           ("$phrase == $_._ChatBubbleText.toUpperCase()", {"phrase": Text()}))
UNLOCKS = ("-1 == SkillLevelsMAX[$talent]", {"talent": COUNT})
MONSTER = ("$monster == $_._MonsterType", {"monster": Text()})
NOT_MONSTER = ("$monster != $_._MonsterType", {"monster": Text()})
MERIT = ("0 < Tasks[2][$shop][$row]", {"shop": COUNT, "row": COUNT})
CHANCE = ("$chance * (1 + $per * Tasks[2][$_][$_] / 100) > random.randomFloat()", {"chance": NUMBER, "per": COUNT})
PACKED = ("$code + $_", {"code": Text()})
ISLAND = ("$island == $_._GenINFO[1]", {"island": COUNT})
GUARD = ("$chance > random.randomFloat()", {"chance": NUMBER})


def _on(wanted: tuple[str, dict[str, Any]], node: Node | Canon) -> dict[str, Any] | None:
    """The holes of ``wanted`` read on ``node``'s canonical tree, or None."""
    return read_on(wanted[0], node if isinstance(node, Canon) else canonical_of(node), wanted[1])


def _found(wanted: tuple[str, dict[str, Any]], node: Node, hole: str) -> list[Any]:
    """The hole ``hole`` of each part of ``node`` that ``wanted`` matches, in the code's order."""
    return [found[hole] for one in sorted(canonical_of(node).walk(), key=lambda one: one.start)
            if (found := _on(wanted, one)) is not None]


def read_talent_book_conditions(root: Node, source: bytes) -> Record:
    """The chat phrases, the kill drops and the island shops, each by its book.

    Raises:
        FactNotFound: If none of the three is found.
    """
    chat: list[Record] = []
    kills: list[Record] = []
    islands: list[Record] = []
    for node in _enclosing(root, source, Name("_ChatBubbleText"), "if_statement"):
        found = _chat(node)
        if found is not None and found not in chat:
            chat.append(found)
    for node in _enclosing(root, source, Literal(BOOK), "call_expression"):
        function = _field(node, "function")
        named = function.child_by_field_name("property") if function.type == "member_expression" else function
        if named is None or text_of(named, source) != "_customBlock_DropSomething":
            continue
        arguments = _field(node, "arguments").named_children
        if len(arguments) < 2 or arguments[0].type != "string" or literal(arguments[0], source) != BOOK:
            continue
        code = unwrapped(arguments[1])
        if code.type == "number":
            island = _island(node)
            if island is not None:
                islands.append({"code": text_of(code, source), **island})
        elif (packed := _on(PACKED, code)) is not None and str(packed["code"]).isdigit():
            _kill(node, str(packed["code"]), kills)
    if not chat and not kills and not islands:
        raise FactNotFound("no chat phrase, kill or island hands a talent book over")
    return {"chat": chat, "kills": kills, "islands": islands}


def _enclosing(root: Node, source: bytes, anchor: Literal | Name, kind: str) -> list[Node]:
    """The nearest node of ``kind`` around each occurrence of ``anchor``, once each, in the code's order."""
    found: dict[tuple[int, int], Node] = {}
    for one in occurrences(root, source, anchor):
        node: Node | None = one
        while node is not None and node.type != kind:
            node = node.parent
        if node is not None:
            found[(node.start_byte, node.end_byte)] = node
    return [found[key] for key in sorted(found)]


def _chat(node: Node) -> Record | None:
    phrases = sorted(
        (one.start, str(found["phrase"])) for one in canonical_of(_field(node, "condition")).walk()
        for wanted in PHRASES if (found := _on(wanted, one)) is not None
    )
    if not phrases:
        return None
    body = _field(node, "consequence")
    inner = body.named_children[0] if body.type == "statement_block" and body.named_children else body
    if inner.type != "if_statement":
        return None
    talent = _on(UNLOCKS, unwrapped(_field(inner, "condition")))
    if talent is None:
        return None
    said = [phrase for _, phrase in phrases]
    mixed = next((one for one in said if one != one.upper()), said[0])
    return {"talent": talent["talent"], "phrase": mixed}


def _kill(call: Node, code: str, kills: list[Record]) -> None:
    """Add the book to its kill drop: the ``&&`` chain the even split ends."""
    top: Node = call
    while top.parent is not None and (top.parent.type in ("parenthesized_expression", "ternary_expression") or (
            top.parent.type == "binary_expression" and _operator(top.parent) == "&&")):
        top = top.parent
    parts = _conjoined(unwrapped(top))
    monsters = [monster for part in parts for monster in _found(MONSTER, part, "monster")]
    if not monsters:
        monsters = _unless(top)
    merit = next((found for part in parts if (found := _on(MERIT, part)) is not None), None)
    chance = next((found for part in parts if (found := _on(CHANCE, part)) is not None), None)
    if not monsters or merit is None or chance is None:
        return
    drop = {"monsters": monsters, "shop": merit["shop"], "row": merit["row"],
            "chance": chance["chance"], "per_purchase": chance["per"]}
    for one in kills:
        if {k: v for k, v in one.items() if k != "codes"} == drop:
            if code not in one["codes"]:
                one["codes"].append(code)
            return
    kills.append({"codes": [code]} | drop)


def _unless(node: Node) -> list[str]:
    """The monsters of ``"m1" != this._MonsterType && "m2" != this._MonsterType || (..., <node>)``:
    the right of the ``||`` runs for those monsters only."""
    child, parent = node, node.parent
    while parent is not None and parent.type in ("parenthesized_expression", "sequence_expression"):
        child, parent = parent, parent.parent
    if (parent is None or parent.type != "binary_expression" or _operator(parent) != "||"
            or parent.child_by_field_name("right") != child):
        return []
    found = [_on(NOT_MONSTER, part) for part in _conjoined(unwrapped(_field(parent, "left")))]
    return [str(one["monster"]) for one in found if one] if all(found) else []


def _island(call: Node) -> Record | None:
    """The island whose branch holds the call, and the chance guarding it."""
    chance: float | None = None
    parent = call.parent
    if parent is not None and parent.type == "binary_expression" and _operator(parent) == "&&":
        guard = _on(GUARD, unwrapped(_field(parent, "left")))
        chance = guard["chance"] if guard else None
    child, node = call, call.parent
    while node is not None:
        if node.type == "if_statement" and node.child_by_field_name("consequence") == child:
            for part in _conjoined(unwrapped(_field(node, "condition"))):
                if (island := _on(ISLAND, part)) is not None:
                    return {"island": island["island"], "chance": chance}
        child, node = node, node.parent
    return None


def _conjoined(node: Node) -> list[Node]:
    if node.type == "binary_expression" and _operator(node) == "&&":
        return _conjoined(unwrapped(_field(node, "left"))) + _conjoined(unwrapped(_field(node, "right")))
    return [node]


def _operator(node: Node) -> str:
    return _field(node, "operator").type


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class TalentBookConditionsRecord(Model):
    """The ``talent_book_conditions`` record."""

    #: Each phrase and the talent it unlocks.
    chat: list[dict[str, object]]
    #: Each kill drop: its books' codes, the monsters, the merit row, the chance and its growth per purchase.
    kills: list[dict[str, object]]
    #: Each island book: its code, the island's index and the chance guarding it.
    islands: list[dict[str, object]]


#: What the code checks before it hands a talent book over.
TALENT_BOOK_CONDITIONS = Fact(
    name="talent_book_conditions",
    at=WHOLE_FILE,
    about="what the code checks before it hands a talent book over: a chat phrase, a kill, an island",
    read=read_talent_book_conditions,
    gives=TalentBookConditionsRecord,
)
