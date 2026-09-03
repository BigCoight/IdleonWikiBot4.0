"""Stencyl's resource table: the real names behind the numbered assets.

Most of the game's art is named after the thing it depicts, but a thousand files
are not: ``sprite-673-54.png``, ``background-104-0.png``, ``sound-363.mp3``. Those
numbers are Stencyl resource ids, and the table mapping them to names ships with
the game as ``assets/data/resources.mbs`` -- packed into ``lib/default.pak``
rather than into ``app.asar``, at the offset the asset manifest records. See
:mod:`extract.pak`.

The file is an ordinary ``.mbs`` container (:mod:`extract.mbs`) whose root is a
list of records, so nothing here is an offset anybody measured: the layout comes
from the type declarations the bundle carries beside the data
(:mod:`extract.mbs_types`).

**An animation states its own id, and the id is the number in the filename.**
``sprite-84-37.png`` is animation 37, not the thirty-eighth animation. The rule
is provable off the data rather than inferred, because a record also states the
size of the picture it is drawn on: on 1.20d the declared size is the shipped
PNG's size for **855 of 855** animations. Matching the *k*th animation to the
*k*th file that ships is the tempting wrong answer and it is wrong today -- the
list is not always in id order and a sprite can ship spare art with no animation
behind it, so an ordinal drifts and puts a real monster's name on another
monster's picture.

Two of the 63 sprites ship more files than they have animations -- sprite 2 has
238 files to 233 animations, sprite 673 has 57 to 56. Those six files have no
animation and are named by nothing rather than by their neighbour.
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
    #: The **sheet's** size in pixels, not one frame's -- one frame is
    #: ``width // across`` by ``height // down``. It is the shipped picture's own
    #: size, which is what makes :attr:`id` checkable against the file it names.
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
class Entry:
    """One row of the table, whatever kind of thing it describes.

    Every record has an id and a name; the rest of what it holds depends on its
    type and is reached through the shaped views beside this. This is what the
    extracted section is written from, so a font and a custom block are listed
    as plainly as a sprite.
    """

    id: int
    #: The typecode the table names this record's type by -- 17 for a sprite on
    #: every build captured so far. **It is a position in the build's own type
    #: list, not a fixed number**: a build that adds a type before this one
    #: renumbers it, which is why :attr:`type` is carried beside it and is what
    #: a reader should match on.
    code: int
    #: The declared type -- ``MbsSprite``, ``MbsMusic``, ``MbsActorType``.
    type: str
    name: str


@dataclass(frozen=True, slots=True)
class Catalogue:
    """The parts of the resource table anything drawing a picture needs."""

    sprites: dict[int, Sprite]
    actor_types: dict[int, ActorType]
    #: ``id -> name`` for the backgrounds a scene's image layers name.
    backgrounds: dict[int, str]
    #: Every record, in the order the table lists them. The three mappings above
    #: are the kinds with something worth reaching past a name; this is all of
    #: them, so a reader can account for the table without knowing its types.
    entries: tuple[Entry, ...] = ()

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
    codes = {one.name: code for code, one in enumerate(typedefs.types)}
    sprites: dict[int, Sprite] = {}
    actor_types: dict[int, ActorType] = {}
    backgrounds: dict[int, str] = {}
    entries: list[Entry] = []
    for one in root:
        if not isinstance(one, dict):
            raise MbsError(f"The resource table holds a {type(one).__name__}.")
        kind = str(one.get(TYPE_KEY) or "")
        if kind not in codes:
            raise MbsError(
                f"Record {one.get('id')} says it is a {kind!r}, which this build "
                "does not declare."
            )
        entries.append(
            Entry(id=one["id"], code=codes[kind], type=kind, name=one["name"])
        )
        if kind == SPRITE:
            sprites[one["id"]] = _sprite(one)
        elif kind == ACTOR_TYPE:
            actor_types[one["id"]] = ActorType(
                id=one["id"], name=one["name"], sprite_id=one["sprite"]
            )
        elif kind == BACKGROUND:
            backgrounds[one["id"]] = one["name"]
    return Catalogue(
        sprites=sprites,
        actor_types=actor_types,
        backgrounds=backgrounds,
        entries=tuple(entries),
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
