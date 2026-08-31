"""``behaviors.mbs``: the game's behaviour scripts, as the editor described them.

Stencyl calls a script attached to an actor, a scene or nothing in particular a
*snippet*, and this file is the catalogue of them -- 248 on the build measured,
one per ``scripts.ActorEvents_29`` and ``scripts.SceneEvents_0`` in the bundle.
Each carries the attributes it can be configured with, the events it responds
to, and the blocks the editor drew it out of.

**An attribute here is the behaviour's own, and names nothing outside it.** The
ids are per snippet and start again at 1 for each, so ``id 1`` of
``ActorEvents_29`` and ``id 1`` of ``SceneEvents_0`` are unrelated. A name that
matches a save container is a behaviour that reads it, not a name for anything in
it: the file states which behaviour has an attribute called ``MonsterAlive`` and
never which slot of ``save.MonsterAlive`` anything is. Nothing in it belongs in
the naming pipeline, and "it contains the word" is the mistake it invites.

What it is good for is the join in the other direction. A map's own file lists
the behaviours attached to it with the values each attribute was set to, keyed by
those per-snippet ids -- so this catalogue is the only thing that can put a name
to a value a scene carries. See :mod:`extract.maps`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.extract.mbs import TYPE_KEY, MbsError, read_mbs
from idleonwikibot.core.extract.mbs_types import Typedefs

#: The type every entry of the behaviour catalogue has.
SNIPPET_DEF = "MbsSnippetDef"


@dataclass(frozen=True, slots=True)
class AttributeDef:
    """One setting a behaviour can be configured with.

    :attr:`id` is unique within its own behaviour and nowhere else, which is
    what makes a scene's configured values readable and makes the names here
    useless as names for anything the game stores.
    """

    id: int
    #: What the editor shows -- ``MonsterAlive``.
    full_name: str
    #: What the compiled script calls it -- ``_MonsterAlive``.
    name: str
    #: ``list``, ``number``, ``text``, ``map``, and the rest of the editor's
    #: own type names.
    type: str
    order: int
    hidden: bool
    description: str
    #: The named set of choices the editor offers, where it offers any.
    dropdown: str
    #: Whatever the file states as the default. ``None`` for most lists, which
    #: is the file saying it has none rather than saying it is empty.
    default: Any


@dataclass(frozen=True, slots=True)
class Event:
    """One event a behaviour responds to."""

    id: int
    #: The engine's own name -- ``init``, ``event-mouse-enter-exit-region``.
    name: str
    #: What the editor showed the developer -- ``Created``, ``Portal 0``.
    display_name: str
    order: int
    enabled: bool
    repeats: bool


@dataclass(frozen=True, slots=True)
class Block:
    """One block the behaviour was drawn out of."""

    id: int
    block_id: int
    type: str


@dataclass(frozen=True, slots=True)
class Behaviour:
    """One behaviour script."""

    id: int
    #: ``ActorEvents_29``, and the class the bundle compiles it to.
    name: str
    classname: str
    package: str
    #: ``actor``, ``scene`` or ``arbitrary``.
    type: str
    #: The actor type this is attached to, for an actor behaviour. Zero
    #: otherwise, which is the file's way of saying not attached.
    actor_id: int
    scene_id: int
    description: str
    draw_order: int
    design: bool
    attached_event: bool
    attributes: tuple[AttributeDef, ...]
    events: tuple[Event, ...]
    blocks: tuple[Block, ...]


def read_behaviours(blob: bytes, typedefs: Typedefs) -> list[Behaviour]:
    """Decode ``behaviors.mbs``.

    Args:
        blob: The file's bytes, gzipped as the game packs it or already plain.
        typedefs: The types this build declares.

    Raises:
        MbsError: If the file is not a list of behaviour definitions.
    """
    root = read_mbs(blob, typedefs).root
    if not isinstance(root, list):
        raise MbsError("The behaviour catalogue's root is not a list.")
    found: list[Behaviour] = []
    for one in root:
        if not isinstance(one, dict) or one.get(TYPE_KEY) != SNIPPET_DEF:
            raise MbsError(
                f"The behaviour catalogue holds a {one.get(TYPE_KEY) if isinstance(one, dict) else type(one).__name__}, "
                f"not a {SNIPPET_DEF}."
            )
        found.append(_behaviour(one))
    return found


def _behaviour(one: dict[str, Any]) -> Behaviour:
    return Behaviour(
        id=one["id"],
        name=one["name"],
        classname=one["classname"],
        package=one["packageName"],
        type=one["type"],
        actor_id=one["actorID"],
        scene_id=one["sceneID"],
        description=one["description"],
        draw_order=one["drawOrder"],
        design=one["design"],
        attached_event=one["attachedEvent"],
        attributes=tuple(_attribute(held) for held in one["attributes"] or []),
        events=tuple(_event(held) for held in one["events"] or []),
        blocks=tuple(_block(held) for held in one["blocks"] or []),
    )


def _attribute(one: dict[str, Any]) -> AttributeDef:
    return AttributeDef(
        id=one["id"],
        full_name=one["fullname"],
        name=one["name"],
        type=one["type"],
        order=one["order"],
        hidden=one["hidden"],
        description=one["description"],
        dropdown=one["dropdown"],
        default=one["defaultValue"],
    )


def _event(one: dict[str, Any]) -> Event:
    return Event(
        id=one["id"],
        name=one["name"],
        display_name=one["displayName"],
        order=one["order"],
        enabled=one["enabled"],
        repeats=one["repeats"],
    )


def _block(one: dict[str, Any]) -> Block:
    return Block(id=one["id"], block_id=one["blockID"], type=one["type"])
