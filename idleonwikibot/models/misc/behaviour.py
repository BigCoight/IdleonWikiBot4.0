"""The game's behaviour scripts, as the editor described them."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class BehaviourSetting(Model):
    """One setting a behaviour can be configured with.

    **The id is unique within its own behaviour and nowhere else.** Ids start
    again at 1 for the next script, so ``id 1`` of two behaviours are unrelated
    -- which is what makes a map's configured values readable and what makes
    these names useless as names for anything the game stores. A setting called
    ``MonsterAlive`` is a script that reads that attribute, not a name for any
    slot of it.
    """

    id: Count
    #: What the editor showed -- ``MonsterAlive``.
    full_name: str
    #: What the compiled script calls it -- ``_MonsterAlive``.
    name: str
    #: The editor's own type names: ``list``, ``number``, ``text``, ``map``.
    type: str = ""
    order: Count = 0
    hidden: bool = False
    description: str = ""
    #: The named set of choices the editor offers, where it offers any.
    dropdown: str = ""

    def render(self) -> str:
        return f"{self.full_name} ({self.type})"

    class Meta:
        hide = ("id", "order")


class BehaviourEvent(Model):
    """One event a behaviour answers."""

    id: Count
    #: The engine's own name -- ``init``, ``event-mouse-enter-exit-region``.
    name: str
    #: What the editor showed the developer -- ``Created``, ``Portal 0``.
    display_name: str = ""
    order: Count = 0
    enabled: bool = True
    repeats: bool = False

    class Meta:
        match_on = "id"
        hide = ("id", "order")

    def render(self) -> str:
        return f"{self.display_name or self.name}"


class BehaviourBlock(Model):
    """One block the behaviour was drawn out of."""

    id: Count
    block_id: Count
    type: str = ""

    class Meta:
        match_on = "id"
        hide = ("block_id", "id")

    def render(self) -> str:
        return f"{self.type} {self.block_id}"


class Behaviour(Model):
    """One behaviour script, and everything the editor recorded about it."""

    id: Count
    #: ``ActorEvents_29``, and the class the bundle compiles it to.
    name: str
    classname: str = ""
    package: str = ""
    #: ``actor``, ``scene`` or ``arbitrary``.
    type: str = ""
    #: The actor type this is attached to, for an actor behaviour. Zero
    #: otherwise, which is the file's way of saying not attached.
    actor_id: Count = 0
    scene_id: Count = 0
    description: str = ""
    draw_order: Count = 0
    #: Keyed by the name the editor showed, which is unique within a script.
    settings: dict[str, BehaviourSetting] = {}
    #: **A list, because a script's event names repeat.** Four handlers called
    #: ``Created`` on one behaviour is ordinary, so keying them would drop three
    #: of them.
    events: list[BehaviourEvent] = []
    blocks: list[BehaviourBlock] = []

    class Meta:
        match_on = "id"
        hide = ("actor_id", "draw_order", "id", "scene_id")

    def render(self) -> str:
        return f"{self.name} ({len(self.settings)} settings, {len(self.events)} events)"
