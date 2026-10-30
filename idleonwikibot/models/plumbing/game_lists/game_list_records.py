"""The game-list passes' tables as the extractor writes them: Stencyl's behaviours and game attributes.

A key a record was written without reads as the editor's own blank, as the repositories always read it.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import Plain


class BehaviourAttributeRecord(Model):
    """One setting of a behaviour, as the editor saved it."""

    id: int
    full_name: str = ""
    name: str = ""
    type: str = ""
    order: int = 0
    hidden: bool = False
    description: str = ""
    dropdown: str = ""
    default: Plain = None


class BehaviourEventRecord(Model):
    """One event of a behaviour, as the editor saved it."""

    id: int
    name: str = ""
    display_name: str = ""
    order: int = 0
    enabled: bool = True
    repeats: bool = False


class BehaviourBlockRecord(Model):
    """One block of a behaviour, as the editor saved it."""

    id: int
    block_id: int = 0
    type: str = ""


class BehaviourRecord(Model):
    """One behaviour script (``_behaviours``), as the editor saved it."""

    id: int
    name: str
    classname: str = ""
    package: str = ""
    type: str = ""
    actor_id: int = 0
    scene_id: int = 0
    description: str = ""
    draw_order: int = 0
    attached_event: bool | None = None
    design: bool | None = None
    attributes: list[BehaviourAttributeRecord] = []
    events: list[BehaviourEventRecord] = []
    blocks: list[BehaviourBlockRecord] = []


class MapElementRecord(Model):
    """One element of a map-valued game attribute: a key and its text."""

    element: str = Field(alias="__type__")
    key: str
    value: str


class GameAttributeRecord(Model):
    """One game attribute (``_gameattributes``): its key and what it starts as -- a number, a text, or a
    list of plain values or map elements."""

    key: str
    starting_length: int | None = None
    starts: float | str | list[MapElementRecord | float | str] | None = None
