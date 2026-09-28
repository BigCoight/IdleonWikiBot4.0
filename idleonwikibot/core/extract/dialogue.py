"""The lines the game's code hands its dialogue box, with who says them.

Most of what a boss or a scene character says is in no data section: it is the
text argument of a call to the dialogue box, ``_customBlock_DialogueETC(speaker,
text, x, y)``, or a line an actor pushes onto its own ``_DeadDialogue`` and later
says at random. This reads both.

**A line is grouped by where the code says it**, as ``<behaviour>.<event>``
(``SceneEvents_136._customEvent_AttackBoss``); a call in a logic function rather
than a behaviour is grouped by the function. The headings a reader would give
these groups ("Attacks", "Defeat") are not the game's and are not invented here.

**A ``_DeadDialogue`` list's speaker is proved by use**: the one dialogue call in
the same behaviour whose text reads ``this._DeadDialogue``. A list no call in its
behaviour speaks is refused.

**A line whose text is computed is counted, not published.** A call whose text
or speaker is anything but literals -- ``"You_have_"+n+"_left"`` -- has no text
to read, so it is recorded by speaker and place in ``computed``, and the lines
the code does write out are published beside it.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    literal,
    matches,
    text_of,
)
from idleonwikibot.core.extract.errors import UnknownIdentifier, UnsupportedConstruct
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record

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
    speakers_of_last_words: dict[str, str] = {}
    for call in calls:
        arguments = call["args"].named_children
        if len(arguments) < 2:
            continue
        place = _place(prototypes, call["args"], source)
        speaker, text = _constant(arguments[0], source), _constant(arguments[1], source)
        if isinstance(speaker, str) and _reads_last_words(arguments[1], source):
            speakers_of_last_words[place.split(".")[0]] = speaker
            continue
        if isinstance(speaker, str) and isinstance(text, str):
            lines.append({"speaker": speaker, "group": place, "text": text})
        else:
            computed.append({"speaker": speaker if isinstance(speaker, str) else None, "group": place})
    lines += _last_words(root, source, prototypes, speakers_of_last_words)
    return {"lines": lines, "computed": computed}


def _last_words(
    root: Node, source: bytes, prototypes: dict[str, Node], speakers: dict[str, str]
) -> list[dict[str, Any]]:
    """Every ``this._DeadDialogue.push(literal)``, spoken by its behaviour's caller."""
    pushes = matches(
        root,
        "((call_expression function: (member_expression object: (member_expression"
        " object: (this) property: (property_identifier) @list) property:"
        " (property_identifier) @push) arguments: (arguments (_) @line))"
        ' (#eq? @list "' + LAST_WORDS + '") (#eq? @push "push"))',
    )
    lines: list[dict[str, Any]] = []
    for push in pushes:
        behaviour = _place(prototypes, push["line"], source).split(".")[0]
        speaker = speakers.get(behaviour)
        if speaker is None:
            raise FactNotFound(f"{behaviour} keeps {LAST_WORDS} and no call of it speaks them")
        text = literal(push["line"], source)
        lines.append({"speaker": speaker, "group": f"{behaviour}.{LAST_WORDS}", "text": text})
    return lines


def _constant(node: Node, source: bytes) -> Any:
    """The value of an argument built from literals alone, or ``None``."""
    try:
        return Evaluator().evaluate(node)
    except (UnsupportedConstruct, UnknownIdentifier, KeyError, IndexError, TypeError):
        return None


def _reads_last_words(node: Node, source: bytes) -> bool:
    """Whether an argument reads ``this._DeadDialogue``."""
    return bool(
        matches(
            node,
            "((member_expression object: (this) property: (property_identifier) @list)"
            ' (#eq? @list "' + LAST_WORDS + '"))',
        )
    )


def _place(prototypes: dict[str, Node], node: Node, source: bytes) -> str:
    """``<behaviour>.<method>`` holding ``node``, or the logic function's name."""
    method: str | None = None
    current = node
    while current.parent is not None:
        parent = current.parent
        if parent.type == "pair" and method is None:
            key = parent.child_by_field_name("key")
            if key is not None:
                method = text_of(key, source)
        if parent.type == "object":
            for name, methods in prototypes.items():
                if methods == parent:
                    return f"{name.removeprefix('scripts.')}.{method}"
        if parent.type == "assignment_expression":
            right = parent.child_by_field_name("right")
            left = parent.child_by_field_name("left")
            if right is not None and right.type == "function_expression" and left is not None:
                target = left.child_by_field_name("property")
                if target is not None:
                    return text_of(target, source)
        current = parent
    return "?"


DIALOGUE_LINES = Fact(
    name="dialogue",
    block=None,
    about="every line the code hands the dialogue box, by speaker and place",
    read=read_dialogue,
)
