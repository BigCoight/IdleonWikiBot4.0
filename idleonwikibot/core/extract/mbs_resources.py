"""The resource table as the format declares it: sprites, their sheets, their grids.

:mod:`extract.resources` reads the same file and is what names the numbered
assets in every export. This reads it through the type declarations instead, and
the two are kept apart on purpose rather than one replacing the other -- the
older reader's names are what the archive already holds, and changing them is a
change to shipped data rather than a bug fix.

**Where they disagree, this one is what the file says.** The older reader finds a
record's name by scanning for the first plain-text run in it, which is right for
a sound and wrong for a sprite: a sprite record's first text is its first
animation's name, so sprite 2 comes back as ``mushG`` instead of ``Monster`` and
sprite 54 as ``h@``. It finds animations by scanning for a signature, which
stops where two names sit together. Measured on 1.20d: **names agree on 551 of
691 records and differ on all 63 sprites**, and the scan finds 675 animations
where the declarations hold 855.

What only this reader can give is the part that matters to anything drawing a
sheet: **an animation states its own id, its frame count and its grid.** The id
is what the shipped filename carries -- ``sprite-84-37.png`` is animation 37, not
the 37th animation -- which is the difference between a name on the right picture
and a name on the next one along. On 1.20d the declared ids are exactly the
shipped file numbers for **61 of 63 sprites**; the other two ship more files than
they have animations, which is spare art rather than a mismatch.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.extract.mbs import TYPE_KEY, MbsError, read_mbs
from idleonwikibot.core.extract.mbs_types import Typedefs

#: The record types this reads. Everything else in the table is left alone.
SPRITE = "MbsSprite"
ACTOR_TYPE = "MbsActorType"
BACKGROUND = "MbsBackground"


@dataclass(frozen=True, slots=True)
class Animation:
    """One animation of a sprite, and the sheet it is drawn on.

    :attr:`id` is the number in the shipped filename. :attr:`across` and
    :attr:`down` are the sheet's grid as the editor saved it, so a sheet is cut
    by what the file says rather than by searching for a division that fits.
    """

    id: int
    name: str
    frames: int
    across: int
    down: int
    #: One frame's size, not the sheet's.
    width: int
    height: int
    #: Milliseconds per frame, one per frame.
    durations: tuple[int, ...]
    loop: bool
    origin_x: int
    origin_y: int

    @property
    def single(self) -> bool:
        """Whether this is one picture rather than an animation."""
        return self.frames <= 1


@dataclass(frozen=True, slots=True)
class Sprite:
    """One sprite: a name, its animations, and which it starts on."""

    id: int
    name: str
    #: The animation an actor drawn with this sprite starts on. Nothing in a
    #: scene overrides it, so it is the only appearance a map file implies.
    default_animation: int
    animations: tuple[Animation, ...]

    def animation(self, identifier: int) -> Animation | None:
        """One animation by its id, which is the number in its filename."""
        for one in self.animations:
            if one.id == identifier:
                return one
        return None


@dataclass(frozen=True, slots=True)
class ActorType:
    """One actor type: what it is called, and the sprite it draws itself with."""

    id: int
    name: str
    sprite_id: int


@dataclass(frozen=True, slots=True)
class Art:
    """What one actor type draws itself with."""

    #: The actor type's own name -- ``Scenery``, ``NPCs``.
    name: str
    sprite_id: int
    sprite_name: str


@dataclass(frozen=True, slots=True)
class Catalogue:
    """The parts of the resource table anything drawing a picture needs."""

    sprites: dict[int, Sprite]
    actor_types: dict[int, ActorType]
    #: ``id -> name`` for the backgrounds a scene's image layers name.
    backgrounds: dict[int, str]

    def art(self) -> dict[int, Art]:
        """``actor type id -> the sprite it draws itself with``.

        An actor type whose sprite is not in the table is left out, so a caller
        sees an actor with no art rather than one pointing at a sprite that does
        not exist.
        """
        found: dict[int, Art] = {}
        for one in self.actor_types.values():
            sprite = self.sprites.get(one.sprite_id)
            if sprite is None:
                continue
            found[one.id] = Art(
                name=one.name, sprite_id=sprite.id, sprite_name=sprite.name
            )
        return found


def read_catalogue(blob: bytes, typedefs: Typedefs) -> Catalogue:
    """Decode ``resources.mbs`` through the declared types.

    Args:
        blob: The file's bytes, gzipped as the game packs it or already plain.
        typedefs: The types this build declares.

    Raises:
        MbsError: If the table is not a list of resources.
    """
    root = read_mbs(blob, typedefs).root
    if not isinstance(root, list):
        raise MbsError("The resource table's root is not a list.")
    sprites: dict[int, Sprite] = {}
    actor_types: dict[int, ActorType] = {}
    backgrounds: dict[int, str] = {}
    for one in root:
        if not isinstance(one, dict):
            raise MbsError(f"The resource table holds a {type(one).__name__}.")
        kind = one.get(TYPE_KEY)
        if kind == SPRITE:
            sprites[one["id"]] = _sprite(one)
        elif kind == ACTOR_TYPE:
            actor_types[one["id"]] = ActorType(
                id=one["id"], name=one["name"], sprite_id=one["sprite"]
            )
        elif kind == BACKGROUND:
            backgrounds[one["id"]] = one["name"]
    return Catalogue(
        sprites=sprites, actor_types=actor_types, backgrounds=backgrounds
    )


def _sprite(one: dict[str, Any]) -> Sprite:
    return Sprite(
        id=one["id"],
        name=one["name"],
        default_animation=one["defaultAnimation"],
        animations=tuple(_animation(held) for held in one["animations"] or []),
    )


def _animation(one: dict[str, Any]) -> Animation:
    return Animation(
        id=one["id"],
        name=one["name"],
        frames=one["numFrames"],
        across=one["across"],
        down=one["down"],
        width=one["width"],
        height=one["height"],
        durations=tuple(one["durations"] or []),
        loop=one["loop"],
        origin_x=one["originX"],
        origin_y=one["originY"],
    )
