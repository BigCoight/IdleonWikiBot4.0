"""What a scene's arrangement waits on: the gate an edit sits behind and the question it asks of a save or of the event."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import (
    GET_ATTRIBUTE,
    _number,
    _only_argument,
    _unwrapped,
)

#: The block that says whether the game's seasonal event is running, and
#: the server variable it asks about. **The build names its own event**:
#: which one it is and when it ends are literals compiled into it, so a
#: capture carries the answer and nothing has to be asked of a server.
EVENT_STATUS = "_customBlock_eventStatus"


#: How a gate spells the question "is the event running". Not a container
#: any save holds -- the event is the calendar rather than the account -- so
#: it is named apart and answered from the build and its capture date.
EVENT = "<the event>"


#: What the block returns while the event runs.
EVENT_ON = "On"


@dataclass(frozen=True)
class Question:
    """One thing a map's ``init`` asks of the player's own save.

    ``3 > asNumber(getGameAttribute("NPCdialogue").h.Town_Marble)`` is a test
    that the player has not yet talked past the third line of that NPC's
    dialogue. Both sides are kept as they are written -- the container and the
    path into it on one side, a number and how it is compared on the other --
    so evaluating it is reading one value out of a save and comparing it, and
    nothing here has to know what any of the containers mean.
    """

    container: str
    #: Into the container: ``(249,)`` for a list, ``("Town_Marble",)`` for a
    #: map, ``(0, 0)`` for a list of lists.
    path: tuple[int | str, ...]
    #: How the **number** compares to the value: ``3 > value`` is stored as
    #: ``(3, ">")``, the way the bundle writes it.
    number: float
    operator: str

    def holds(self, value: Any) -> bool | None:
        """Whether this test passes for one save's value, or ``None``.

        ``None`` where the save does not carry the value or carries something
        that will not compare -- a missing answer, said as one, rather than a
        default that decides a picture.
        """
        if value is None:
            return None
        try:
            against = float(value)
        except (TypeError, ValueError):
            return None
        if self.operator in ("==", "==="):
            return self.number == against
        if self.operator in ("!=", "!=="):
            return self.number != against
        if self.operator == ">":
            return self.number > against
        if self.operator == "<":
            return self.number < against
        if self.operator == ">=":
            return self.number >= against
        if self.operator == "<=":
            return self.number <= against
        return None

    def render(self) -> str:
        if self.container == EVENT:
            return (
                "the event is running"
                if self.operator in ("==", "===")
                else "the event is not running"
            )
        into = "".join(
            f"[{one}]" if isinstance(one, int) else f".{one}" for one in self.path
        )
        return f"{self.number:g} {self.operator} {self.container}{into}"


@dataclass(frozen=True)
class Gate:
    """What a map's ``init`` asks before it does something to an actor.

    Kept as the tests it makes **and** as the text it was written in, because
    the two answer different questions: the tests decide what a picture shows
    for a given player, and the text is what a reader compares against their own
    game when the picture surprises them.
    """

    #: As the bundle writes it, for a page to quote.
    text: str
    tests: tuple[Question, ...] = ()
    #: ``and`` where every test must pass, ``or`` where any may.
    joiner: str = "and"

    @property
    def readable(self) -> bool:
        """Whether this can be settled from a save at all.

        False for a guard that calls one of the game's own blocks --
        ``0 == _customBlock_Windwalker("CompassTempest", 0, 0)`` -- which is
        one of the 32 distinct guards and cannot be answered by reading values.
        """
        return bool(self.tests)

    def holds(self, reader: Callable[[str, tuple[int | str, ...]], Any]) -> bool | None:
        """Whether the whole guard passes, or ``None`` if any part is unknown."""
        if not self.tests:
            return None
        answers = [one.holds(reader(one.container, one.path)) for one in self.tests]
        if any(one is None for one in answers):
            return None
        return all(answers) if self.joiner == "and" else any(answers)


def _guard_of(node: Node) -> Gate | None:
    """The test this call hangs off, where it hangs off one.

    The nearest branch on the way out to the handler, which is where the
    minifier puts a guard. A condition it packed a run of statements into is
    read as its **last** expression: the rest are side effects that always
    happen, and the last one is the question.
    """
    up: Node | None = node
    while up is not None and up.type != "pair":
        parent = up.parent
        if parent is None:
            break
        if parent.type in ("if_statement", "ternary_expression"):
            condition = parent.child_by_field_name("condition")
            if condition is not None and condition.id != up.id:
                return _gate_from(_last_of(condition))
        if parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            left = parent.child_by_field_name("left")
            if (
                operator is not None
                and nodes.own_text(operator) in ("&&", "||")
                and left is not None
                and left.id != up.id
            ):
                return _gate_from(left)
        up = parent
    return None


def _last_of(node: Node) -> Node:
    """Past brackets, and to the last expression of a sequence."""
    node = _unwrapped(node)
    if node.type == "sequence_expression":
        children = list(node.named_children)
        if children:
            return _last_of(children[-1])
    return node


def _gate_from(node: Node) -> Gate:
    """One guard, as the tests it makes on the player's own save."""
    text = nodes.own_text(node)
    joiner = "and"
    parts = [node]
    if node.type == "binary_expression":
        operator = node.child_by_field_name("operator")
        spelt = nodes.own_text(operator) if operator is not None else ""
        if spelt in ("&&", "||"):
            joiner = "and" if spelt == "&&" else "or"
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            parts = [one for one in (left, right) if one is not None]
    tests = []
    for one in parts:
        made = _question_from(_unwrapped(one))
        if made is None:
            # One part nobody can read makes the whole guard unreadable: a
            # picture must not be decided by half a question.
            return Gate(text=text)
        tests.append(made)
    return Gate(text=text, tests=tuple(tests), joiner=joiner)


def _question_from(node: Node) -> Question | None:
    """``<number> <op> getGameAttribute("X")[i]``, or ``None``."""
    if node.type != "binary_expression":
        return None
    operator = node.child_by_field_name("operator")
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    spelt = nodes.own_text(operator)
    if spelt not in ("==", "===", "!=", "!==", ">", "<", ">=", "<="):
        return None
    asked = _event_question(left, right, spelt)
    if asked is not None:
        return asked
    number = _number(left)
    reads = _save_read(right)
    if number is None or reads is None:
        # The other way round, and the comparison turns with it.
        number, reads = _number(right), _save_read(left)
        spelt = {">": "<", "<": ">", ">=": "<=", "<=": ">="}.get(spelt, spelt)
    if number is None or reads is None:
        return None
    container, path = reads
    return Question(container=container, path=path, number=number, operator=spelt)


def _event_question(left: Node, right: Node, spelt: str) -> Question | None:
    """``"On" == eventStatus()``, as a question about the calendar.

    Not a save read: **the event is the calendar rather than the account**, and
    no save carries it. It is answered from the build, which names its own
    event and its deadline, and from the date the build was captured -- so it is
    given its own container name and left for whoever has both to settle.
    """
    for one, other in ((left, right), (right, left)):
        if one.type != "string" or nodes.own_text(one)[1:-1] != EVENT_ON:
            continue
        if EVENT_STATUS.encode() not in (other.text or b""):
            continue
        if spelt not in ("==", "===", "!=", "!=="):
            return None
        return Question(container=EVENT, path=(), number=1.0, operator=spelt)
    return None


def _save_read(node: Node) -> tuple[str, tuple[int | str, ...]] | None:
    """What one side reads out of the save, as a container and a path into it.

    ``asNumber(getGameAttribute("TowerInfo")[7])`` is `TowerInfo` at 7;
    ``getGameAttribute("NPCdialogue").h.Town_Marble`` is `NPCdialogue` at
    ``Town_Marble``. The ``h`` is the compiled map's own storage and is not part
    of the path.
    """
    path: list[int | str] = []
    while True:
        node = _unwrapped(node)
        if node.type == "subscript_expression":
            index = node.child_by_field_name("index")
            subject = node.child_by_field_name("object")
            if index is None or subject is None:
                return None
            text = nodes.own_text(index)
            if index.type == "number" and text.lstrip("-").isdigit():
                path.append(int(text))
            elif index.type == "string":
                path.append(text[1:-1])
            else:
                return None
            node = subject
            continue
        if node.type == "member_expression":
            name = node.child_by_field_name("property")
            subject = node.child_by_field_name("object")
            if name is None or subject is None:
                return None
            spelt = nodes.own_text(name)
            if spelt != "h":
                path.append(spelt)
            node = subject
            continue
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            named = (
                function.child_by_field_name("property")
                if function is not None and function.type == "member_expression"
                else None
            )
            if named is not None and named.text == GET_ATTRIBUTE:
                argument = _only_argument(node)
                if argument is None or argument.type != "string":
                    return None
                return nodes.own_text(argument)[1:-1], tuple(reversed(path))
            # `asNumber(...)` and its like wrap the read and change nothing.
            arguments = nodes.call_arguments(node)
            if len(arguments) != 1:
                return None
            node = arguments[0]
            continue
        return None
