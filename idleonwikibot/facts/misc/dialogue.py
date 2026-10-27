"""The lines the game's code hands its dialogue box, with who says them.

Most of what a boss or a scene character says is in no data section: it is the
text argument of a call to the dialogue box, ``_customBlock_DialogueETC(speaker,
text, x, y)``, or a line an actor pushes onto a list of its own
(``_DeadDialogue``, King Doot's ``_KingDootSays``) and later says at random.
This reads both.

**A line is grouped by where the code says it**, as ``<behaviour>.<event>``
(``SceneEvents_136._customEvent_AttackBoss``); a call in a logic function rather
than a behaviour is grouped by the function. The headings a reader would give
these groups ("Attacks", "Defeat") are not the game's and are not invented here.

**A list's speaker is proved by use**: the dialogue call in the same behaviour
whose text reads the list (``this._DeadDialogue[...]``, or the same list through
a captured ``this``). A list is one only where every push to it is a literal
string; ``_DeadDialogue`` pushed and never spoken is refused.

**A line whose text is computed is counted, not published.** A call whose text
or speaker is anything but literals has no text to read, so it is recorded by
speaker and place in ``computed``, and the lines the code does write out are
published beside it. A text joined from literals and named terms alone --
``"Yo_"+UserInfo[0]+",_IdleOn_is_now..."`` -- is also kept as its parts, under
``spliced``: each part a literal or ``{"term": <name>}`` (as
:func:`core.logic.run_rule.term_name` names it), for a repository that knows
what a term stands for.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    literal,
    matches,
    place_of,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.run_rule import term_name
from idleonwikibot.models._core.base import Model

#: The call that opens the dialogue box.
DIALOGUE = "_customBlock_DialogueETC"

#: The list an actor keeps its random last words in.
LAST_WORDS = "_DeadDialogue"


def read_dialogue(root: Node, source: bytes) -> Record:
    """Every literal line the code says, and every computed one, by place.

    Raises:
        FactNotFound: If there is no dialogue call at all, or a
            ``_DeadDialogue`` list no call in its behaviour speaks.
    """
    prototypes = behaviour_prototypes(root, source)
    calls = matches(
        root,
        "((call_expression function: (member_expression property: (property_identifier) @f)"
        ' arguments: (arguments) @args) (#eq? @f "' + DIALOGUE + '"))',
    )
    if not calls:
        raise FactNotFound(f"no call to {DIALOGUE}")
    lines: list[dict[str, Any]] = []
    computed: list[dict[str, Any]] = []
    spliced: list[dict[str, Any]] = []
    pushes = _placed_pushes(root, source, prototypes)
    lists = _line_lists(source, pushes)
    speakers_of_lists: dict[tuple[str, str], str] = {}
    for call in calls:
        arguments = call["args"].named_children
        if len(arguments) < 2:
            continue
        place = place_of(prototypes, call["args"], source)
        behaviour = place.split(".")[0]
        speaker, text = _constant(arguments[0], source), _constant(arguments[1], source)
        read = _lists_read(arguments[1], source) & lists.get(behaviour, set())
        if isinstance(speaker, str) and read:
            for name in read:
                speakers_of_lists[(behaviour, name)] = speaker
            continue
        if isinstance(speaker, str) and isinstance(text, str):
            lines.append({"speaker": speaker, "group": place, "text": text})
            continue
        computed.append({"speaker": speaker if isinstance(speaker, str) else None, "group": place})
        parts = _parts(arguments[1], source)
        if isinstance(speaker, str) and parts is not None:
            spliced.append({"speaker": speaker, "group": place, "parts": parts})
    lines += _listed(source, pushes, lists, speakers_of_lists)
    return {"lines": lines, "computed": computed, "spliced": spliced}


def _pushes(root: Node, source: bytes) -> list[dict[str, Node]]:
    """Every ``this._<list>.push(<one argument>)``."""
    return [one for one in matches(
        root,
        "((call_expression function: (member_expression object: (member_expression"
        " object: (this) property: (property_identifier) @list) property:"
        " (property_identifier) @push) arguments: (arguments (_) @line))"
        ' (#eq? @push "push"))',
    ) if text_of(one["list"], source).startswith("_")]


def _placed_pushes(
    root: Node, source: bytes, prototypes: dict[str, Node]
) -> list[tuple[str, dict[str, Node]]]:
    """Every push with the behaviour that makes it, placed once."""
    return [
        (place_of(prototypes, push["line"], source).split(".")[0], push)
        for push in _pushes(root, source)
    ]


def _line_lists(
    source: bytes, pushes: list[tuple[str, dict[str, Node]]]
) -> dict[str, set[str]]:
    """By behaviour, the lists it fills with literal strings and nothing else."""
    pushed: dict[tuple[str, str], bool] = {}
    for behaviour, push in pushes:
        where = (behaviour, text_of(push["list"], source))
        pushed[where] = pushed.get(where, True) and push["line"].type == "string"
    found: dict[str, set[str]] = {}
    for (behaviour, name), only_text in pushed.items():
        if only_text:
            found.setdefault(behaviour, set()).add(name)
    return found


def _listed(
    source: bytes,
    pushes: list[tuple[str, dict[str, Node]]],
    lists: dict[str, set[str]],
    speakers: dict[tuple[str, str], str],
) -> list[dict[str, Any]]:
    """Every line pushed onto a spoken list, said by the call that reads the list."""
    lines: list[dict[str, Any]] = []
    for behaviour, push in pushes:
        name = text_of(push["list"], source)
        if name not in lists.get(behaviour, set()):
            continue
        speaker = speakers.get((behaviour, name))
        if speaker is None:
            if name == LAST_WORDS:
                raise FactNotFound(f"{behaviour} keeps {LAST_WORDS} and no call of it speaks them")
            continue
        text = literal(push["line"], source)
        lines.append({"speaker": speaker, "group": f"{behaviour}.{name}", "text": text})
    return lines


def _lists_read(node: Node, source: bytes) -> set[str]:
    """The ``_<list>`` members an argument reads, through ``this`` or a captured one."""
    return {
        text_of(one["list"], source)
        for one in matches(node, "(member_expression property: (property_identifier) @list)")
        if text_of(one["list"], source).startswith("_")
    }


def _parts(node: Node, source: bytes) -> list[Any] | None:
    """A text joined with ``+`` from literals and named terms, as its parts, or ``None``."""
    parts: list[Any] = []
    for operand in _operands(node, source):
        if operand.type == "string":
            parts.append(literal(operand, source))
            continue
        name = term_name(operand)
        if name is None:
            return None
        parts.append({"term": name})
    texts = sum(1 for part in parts if isinstance(part, str))
    return parts if texts and texts < len(parts) else None


def _operands(node: Node, source: bytes) -> list[Node]:
    """The operands of a chain of ``+``, left to right."""
    node = unwrapped(node)
    operator = node.child_by_field_name("operator") if node.type == "binary_expression" else None
    if operator is not None and text_of(operator, source) == "+":
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is not None and right is not None:
            return _operands(left, source) + _operands(right, source)
    return [node]


def _constant(node: Node, source: bytes) -> Any:
    """The value of an argument built from literals alone, or ``None``."""
    try:
        return Evaluator().evaluate(node)
    except (UnsupportedConstruct, UnknownIdentifier, KeyError, IndexError, TypeError):
        return None


class Line(Model):
    """One of ``DialogueRecord.lines``."""

    speaker: str
    group: str
    text: str


class Computed(Model):
    """One of ``DialogueRecord.computed``."""

    speaker: str | None
    group: str


class Part(Model):
    """One of ``Spliced.parts``."""

    term: str


class Spliced(Model):
    """One of ``DialogueRecord.spliced``."""

    speaker: str
    group: str
    parts: list[str | Part]


class DialogueRecord(Model):
    """The ``dialogue`` record."""

    lines: list[Line]
    computed: list[Computed]
    spliced: list[Spliced] | None = None


DIALOGUE_LINES = Fact(
    name="dialogue",
    at=WHOLE_FILE,
    about="every line the code hands the dialogue box, by speaker and place",
    read=read_dialogue,
    gives=DialogueRecord,
)
