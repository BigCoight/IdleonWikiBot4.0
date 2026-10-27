"""The seasonal event a build names, and when it ends."""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import _number
from idleonwikibot.core.extract.scene_code.questions import EVENT_STATUS

EVENT_VARIABLE = '"EventActive"'


#: The slot the deadline is compared against -- a timestamp the save may or
#: may not carry, and which is absent from every save read so far.
EVENT_TIMER = b"NONdummies"


@dataclass(frozen=True)
class Event:
    """The seasonal event a build ships, named and dated by the build itself.

    ``_customBlock_eventStatus`` is::

        "CropFun" == getServerVarLoadString("EventActive")
            && (1789974e6 > NONdummies[10] || ...) ? "On" : "NahOff"

    Both halves that matter are literals in the bundle: **which** event this
    build is for and **when** it stops. The server variable only says whether
    that event is the one currently running, which for the build that ships it
    is the same question as whether its deadline has passed -- and the archive
    records when each capture was taken.

    So a picture of a map during an event needs neither a server nor a save:
    **a build that names an event is a build made for it.** Whether the server
    had that event switched on at any given moment is not in the bundle and
    cannot be recovered from it -- and the archive's own date is no help, since
    it records when a build was *captured* rather than when it was live: 1.20a
    and 1.20d are both taken on the same afternoon, minutes apart, and 1.20a
    names an event whose deadline is two months earlier.

    So the event a build names is treated as the event that build shows, which
    is a stated assumption rather than a measurement, and the page says which
    event it was.
    """

    name: str
    #: When it stops, in milliseconds since the epoch, as the bundle writes it.
    #: Recorded because the build states it, and **not used to decide whether
    #: the event is on**: a build ships before its event ends, so a deadline
    #: says when it would stop and not whether it had started.
    until: float


def find_event(tree: Tree) -> Event | None:
    """The event this build ships, or ``None`` where it ships none.

    Returns:
        ``None`` when the block is missing or does not name both an event and a
        deadline -- a build with no event, said as one rather than as an event
        that has already ended.
    """
    node = _event_block(tree)
    if node is None:
        return None
    name, until = "", 0.0
    stack: list[Node] = [node]
    while stack:
        one = stack.pop()
        if one.type == "binary_expression":
            left = one.child_by_field_name("left")
            right = one.child_by_field_name("right")
            operator = one.child_by_field_name("operator")
            if left is not None and right is not None and operator is not None:
                spelt = nodes.own_text(operator)
                if (
                    spelt in ("==", "===")
                    and left.type == "string"
                    and EVENT_VARIABLE in nodes.own_text(right)
                ):
                    name = nodes.own_text(left)[1:-1]
                if spelt == ">" and not until:
                    number = _number(left)
                    if number is not None and EVENT_TIMER in (right.text or b""):
                        until = number
        stack.extend(one.children)
    return Event(name=name, until=until) if name and until else None


def _event_block(tree: Tree) -> Node | None:
    """The body of ``_customBlock_eventStatus``."""
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            if left is not None and nodes.own_text(left).endswith(EVENT_STATUS):
                return node.child_by_field_name("right")
        stack.extend(node.children)
    return None
