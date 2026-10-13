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
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

BOOK = "TalentBook1"
PHRASE = re.compile(r'"(\w+)"\s*==\s*this\._ChatBubbleText(?:\.toUpperCase\(\))?')
UNLOCKS = re.compile(r'^-1\s*==\s*a\.engine\.getGameAttribute\("SkillLevelsMAX"\)\[(\d+)\]$')
MONSTER = re.compile(r'"(\w+)"\s*==\s*this\._MonsterType')
MERIT = re.compile(r'^0\s*<\s*\w+\.asNumber\(a\.engine\.getGameAttribute\("Tasks"\)\[2\]\[(\d+)\]\[(\d+)\]\)$')
CHANCE = re.compile(r'^([\d.]+)\s*\*\s*\(1\s*\+\s*(\d+)\s*\*\s*\w+\.asNumber\(a\.engine\.getGameAttribute\("Tasks"\)'
                    r'\[2\]\[\d+\]\[\d+\]\)\s*/\s*100\)\s*>\s*\w+\.randomFloat\(\)$')
PACKED = re.compile(r'^\w+\.asNumber\("(\d+)"\s*\+')
ISLAND = re.compile(r"^(\d+)\s*==\s*this\._GenINFO\[1\]$")
GUARD = re.compile(r"^([\d.]+)\s*>\s*\w+\.randomFloat\(\)$")


def read_talent_book_conditions(root: Node, source: bytes) -> Record:
    """The chat phrases, the kill drops and the island shops, each by its book.

    Raises:
        FactNotFound: If none of the three is found.
    """
    chat: list[Record] = []
    kills: list[Record] = []
    islands: list[Record] = []
    for node in _all(root, ("if_statement", "call_expression")):
        if node.type == "if_statement":
            found = _chat(node, source)
            if found is not None and found not in chat:
                chat.append(found)
            continue
        if not text_of(_field(node, "function"), source).endswith("_customBlock_DropSomething"):
            continue
        arguments = _field(node, "arguments").named_children
        if len(arguments) < 2 or arguments[0].type != "string" or literal(arguments[0], source) != BOOK:
            continue
        code = unwrapped(arguments[1])
        if code.type == "number":
            island = _island(node, source)
            if island is not None:
                islands.append({"code": text_of(code, source), **island})
        elif (packed := PACKED.match(text_of(code, source))) is not None:
            _kill(node, packed.group(1), source, kills)
    if not chat and not kills and not islands:
        raise FactNotFound("no chat phrase, kill or island hands a talent book over")
    return {"chat": chat, "kills": kills, "islands": islands}


def _all(root: Node, kinds: tuple[str, ...]) -> Iterator[Node]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type in kinds:
            yield node
        stack.extend(reversed(node.children))


def _chat(node: Node, source: bytes) -> Record | None:
    phrases = PHRASE.findall(text_of(_field(node, "condition"), source))
    if not phrases:
        return None
    body = _field(node, "consequence")
    inner = body.named_children[0] if body.type == "statement_block" and body.named_children else body
    if inner.type != "if_statement":
        return None
    talent = UNLOCKS.match(text_of(unwrapped(_field(inner, "condition")), source))
    if talent is None:
        return None
    mixed = next((one for one in phrases if one != one.upper()), phrases[0])
    return {"talent": int(talent.group(1)), "phrase": mixed}


def _kill(call: Node, code: str, source: bytes, kills: list[Record]) -> None:
    """Add the book to its kill drop: the ``&&`` chain the even split ends."""
    top: Node = call
    while top.parent is not None and (top.parent.type in ("parenthesized_expression", "ternary_expression") or (
            top.parent.type == "binary_expression" and _operator(top.parent, source) == "&&")):
        top = top.parent
    parts = _conjoined(unwrapped(top), source)
    monsters = [m for part in parts for m in MONSTER.findall(part)]
    if not monsters:
        monsters = _unless(top, source)
    merit = next((m for part in parts if (m := MERIT.match(part))), None)
    chance = next((m for part in parts if (m := CHANCE.match(part))), None)
    if not monsters or merit is None or chance is None:
        return
    drop = {"monsters": monsters, "shop": int(merit.group(1)), "row": int(merit.group(2)),
            "chance": float(chance.group(1)), "per_purchase": int(chance.group(2))}
    for one in kills:
        if {k: v for k, v in one.items() if k != "codes"} == drop:
            if code not in one["codes"]:
                one["codes"].append(code)
            return
    kills.append({"codes": [code]} | drop)


def _unless(node: Node, source: bytes) -> list[str]:
    """The monsters of ``"m1" != this._MonsterType && "m2" != this._MonsterType || (..., <node>)``:
    the right of the ``||`` runs for those monsters only."""
    child, parent = node, node.parent
    while parent is not None and parent.type in ("parenthesized_expression", "sequence_expression"):
        child, parent = parent, parent.parent
    if (parent is None or parent.type != "binary_expression" or _operator(parent, source) != "||"
            or parent.child_by_field_name("right") != child):
        return []
    parts = _conjoined(unwrapped(_field(parent, "left")), source)
    found = [re.match(r'^"(\w+)"\s*!=\s*this\._MonsterType$', part) for part in parts]
    return [one.group(1) for one in found if one] if all(found) else []


def _island(call: Node, source: bytes) -> Record | None:
    """The island whose branch holds the call, and the chance guarding it."""
    chance: float | None = None
    parent = call.parent
    if parent is not None and parent.type == "binary_expression" and _operator(parent, source) == "&&":
        guard = GUARD.match(text_of(unwrapped(_field(parent, "left")), source))
        chance = float(guard.group(1)) if guard else None
    child, node = call, call.parent
    while node is not None:
        if node.type == "if_statement" and node.child_by_field_name("consequence") == child:
            for part in _conjoined(unwrapped(_field(node, "condition")), source):
                if (island := ISLAND.match(part)) is not None:
                    return {"island": int(island.group(1)), "chance": chance}
        child, node = node, node.parent
    return None


def _conjoined(node: Node, source: bytes) -> list[str]:
    if node.type == "binary_expression" and _operator(node, source) == "&&":
        return _conjoined(unwrapped(_field(node, "left")), source) + _conjoined(unwrapped(_field(node, "right")), source)
    return [text_of(node, source)]


def _operator(node: Node, source: bytes) -> str:
    return text_of(_field(node, "operator"), source)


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
