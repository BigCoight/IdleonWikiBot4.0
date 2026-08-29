"""Stencyl's resource table: the real names behind the numbered assets.

Most of the game's art is named after the thing it depicts, but a thousand files
are not: ``sprite-673-54.png``, ``background-104-0.png``, ``sound-363.mp3``. Those
numbers are Stencyl resource IDs, and the table mapping them to names ships with
the game as ``assets/data/resources.mbs``.

That file is not in ``app.asar``. It is in the packed blob beside it --
``lib/default.pak`` -- at the offset the asset manifest records, gzipped. See
:mod:`extract.pak`.

Format, once decompressed:

===========================  =================================================
bytes 0-35                   header; the last word is the resource count
then 8 bytes per resource    ``(kind, offset)``, big-endian uint32s
then, at those offsets       one record each
===========================  =================================================

A record opens with eight zero bytes and then its resource ID. The rest varies by
kind and is not decoded here -- only the name, which is the first length-prefixed
ASCII string in the record, and for actor types the sprite ID at byte 61.

Only the kinds that correspond to a filename are interpreted. Each was confirmed
by checking every ID in the table against the files the manifest actually lists,
and each matched exactly: 226/226 sounds, 9/9 backgrounds, 63/63 sprites.

**A sprite record also carries its animations, and those are worth having.**
Each is a length-prefixed name, a frame count, a literal 1, and that many frame
durations in milliseconds. Sprite 2 is the actor every monster is drawn as, and
**its animation names are the monsters' own registration keys** -- ``mushG``,
``mushR``, ``pincermin``. That is the only link the game gives between a monster
and its sprite sheet; the tool that cut these before this landed hardcoded 135
of them by hand, and all 135 come back out of this parse.

The animations are found by **scanning for that signature** rather than by
decoding the record's layout, which is not understood. That is safe only while
the scan keeps count, because a filename is matched by *ordinal position among
the sheets that exist* -- so an animation the scan walks past does not cost one
name, it costs every name after it. See :func:`_animations`.
"""

from __future__ import annotations

import gzip
import re
import struct
from dataclasses import dataclass
from enum import IntEnum
from typing import Any

from idleonwikibot.core.extract.errors import ExtractionError

#: The three zero bytes that open a length-prefixed string in this format.
ZEROS = b"\x00\x00\x00"

#: Where the ``(kind, offset)`` directory starts.
TABLE_START = 36

#: The resource count sits in the last word of the header.
COUNT_AT = 28

#: An actor type records the sprite it draws itself with here. Fixed offset
#: rather than a parsed field: the bytes between are floats and flags that would
#: have to be decoded to reach it, and this was checked against every actor.
SPRITE_ID_AT = 61

#: ``\0\0\0<len><text>``. Names are short and plain ASCII.
NAME = re.compile(rb"\x00\x00\x00([\x01-\x40])([\x20-\x7e]+)")

#: Longest name the animation scan will accept, the same 0x40 :data:`NAME` uses.
#: The longest real animation name on 1.20a is 18 characters.
MAX_NAME = 0x40

#: Most frames one animation may claim. Sprite 2's longest is 45. The cap is what
#: stops four stray bytes reading as a 60,000-frame animation and swallowing the
#: rest of the record.
MAX_FRAMES = 300


class Kind(IntEnum):
    """The resource kinds this cares about.

    Stencyl numbers every resource type; these are the ones whose IDs turn up in
    a filename. The others (behaviours, fonts, scenes) are left alone.
    """

    Background = 11
    Sound = 15
    ActorType = 16
    Sprite = 17


class ResourceTableError(ExtractionError):
    """The resource table could not be read."""


@dataclass(frozen=True, slots=True)
class Animation:
    """One animation of a sprite: a name, and how long each frame lasts."""

    name: str
    #: Frame durations in milliseconds. Its length is the frame count, which is
    #: what makes the sheet's grid recoverable. **Empty where the count could
    #: not be read** -- two records on 1.20a hold a second name where the count
    #: belongs, and a name with no count is worth more than no name at all,
    #: because the name is what keeps the list's positions honest.
    durations: tuple[int, ...]

    @property
    def frames(self) -> int:
        return len(self.durations)


@dataclass(frozen=True, slots=True)
class Resource:
    """One entry of the resource table."""

    id: int
    kind: int
    name: str
    #: For an actor type, the sprite it draws itself with.
    sprite_id: int | None = None
    #: For a sprite, its animations in the order the record lists them. That
    #: order is what ties an animation to a filename, so it is a tuple rather
    #: than a mapping by name.
    animations: tuple[Animation, ...] = ()
    #: How many of :attr:`animations` the scan can still vouch for **by
    #: position**. Past this it kept reading -- the names and counts are still
    #: the record's own -- but it can no longer say which sheet each one is
    #: against, and a caller that numbers sheets off this list must stop here.
    #: See :func:`_animations`.
    aligned: int = 0


def read_resources(blob: bytes) -> list[Resource]:
    """Decode ``resources.mbs``.

    Args:
        blob: The file's bytes, gzipped as the game ships it or already plain.

    Raises:
        ResourceTableError: If the table is not the shape this understands.
    """
    if blob[:2] == b"\x1f\x8b":
        blob = gzip.decompress(blob)
    if len(blob) < TABLE_START:
        raise ResourceTableError("The resource table is too short to hold a header.")

    (count,) = struct.unpack_from(">I", blob, COUNT_AT)
    table_end = TABLE_START + count * 8
    if not 0 < count < 100_000 or table_end > len(blob):
        raise ResourceTableError(
            f"The resource table claims {count} resources, which does not fit in "
            f"{len(blob)} bytes. The format may have changed."
        )

    directory = [
        struct.unpack_from(">II", blob, TABLE_START + index * 8) for index in range(count)
    ]
    # Records are not stored in table order, so a record runs until whichever
    # record starts next -- which is the next offset in sorted order, not the
    # next entry in the directory.
    starts = sorted({offset for _kind, offset in directory})
    if starts and starts[0] < table_end:
        raise ResourceTableError(
            f"A record starts at {starts[0]}, inside the directory that ends at "
            f"{table_end}. The header layout is not what this expects."
        )
    following = {
        offset: (starts[index + 1] if index + 1 < len(starts) else len(blob))
        for index, offset in enumerate(starts)
    }

    resources: list[Resource] = []
    for kind, offset in directory:
        record = blob[offset : following[offset]]
        if len(record) < 12:
            raise ResourceTableError(f"The record at {offset} is only {len(record)} bytes.")
        (identifier,) = struct.unpack_from(">I", record, 8)
        sprite = None
        if kind == Kind.ActorType and len(record) >= SPRITE_ID_AT + 4:
            (sprite,) = struct.unpack_from(">I", record, SPRITE_ID_AT)
        resources.append(
            Resource(
                id=identifier,
                kind=kind,
                name=_name(record) or "",
                sprite_id=sprite,
                **(_read_animations(record) if kind == Kind.Sprite else {}),
            )
        )
    return resources


def _read_animations(record: bytes) -> dict[str, Any]:
    """The animation fields of one sprite record, for the constructor."""
    animations, aligned = _animations(record)
    return {"animations": animations, "aligned": aligned}


def _animations(record: bytes) -> tuple[tuple[Animation, ...], int]:
    """A sprite's animations in record order, and how many of them are placed.

    Found by signature rather than by offset, because the sprite record's layout
    is not decoded: three zero bytes, a length, a name, a frame count, a literal
    ``1``, then that many big-endian durations. The literal is what makes the
    signature worth trusting -- four bytes reading exactly 1 immediately after a
    plausible name and a plausible count is rare, and requiring it took a scan
    that found junk down to one that does not.

    **The order is the whole value of this list**, because the caller matches
    the *k*th animation to the *k*th sheet that ships. So an animation walked
    past is not one name missing. It is every name after it moved along by one,
    and each of those is a real monster's name on another monster's picture --
    decision 22's failure with a plausible answer in front of it.

    That is not a worry, it is what happened. Some records carry **two names in
    a row** and the signature cannot hold them::

        00 00 00 04 "w7b2"  00 00 00 05 "w7b12"  00 00 00 1d  00 00 00 01 ...

    The scan read past ``w7b2`` -- Boomy Mine -- and past ``MotherlodeFISH``,
    Trench Fish, and from there sprite 2's list ran seven short of its 238
    sheets. On 1.20a that put **58 monsters' names on other monsters' sheets**,
    from ``sprite-2-180`` to the end: ``sprite-2-239`` is the Gold Champion
    Troll and was filed, animated and shipped as Armadillo. Nothing failed. The
    names simply stopped being true, and only the pictures said so.

    So the scan **stops counting where it loses its place**: a plausible name
    whose record it cannot read, with another name hard against it, is exactly
    that -- an entry of a shape this does not know. It keeps reading, because
    the names and counts after it are still the record's own and a caller may
    want them by name; what it will not do is go on claiming it knows which
    sheet they are against. :attr:`Resource.aligned` says how far the
    positions can be trusted, and everything past it has to be named some
    other way -- ``overrides/sprite_sheets.toml`` is where the answers worked
    out by hand live.

    Stopping is deliberately narrow. Binary that happens to read as a name
    turns up often; binary that reads as a name *followed by another name* did
    not once on 1.20a. The five sprites this stops on all stop on a real name
    -- ``MotherlodeFISH``, ``Laefi``, ``w6d``, ``Shop2``, ``WeeklyDead`` --
    and it costs the positions of 130 of 663 animations across the catalogue,
    60 of them sprite 2's.

    Reading those records properly is the way to get them back, and it is worth
    doing: the layout has a per-animation trailer in two shapes, an eight-byte
    one and an eighty-five-byte one carrying what looks like collision data.
    Until then this is short rather than wrong.
    """
    found: list[Animation] = []
    aligned: int | None = None
    position, end = 0, len(record)
    while position < end - 8:
        text = _string(record, position)
        if text is None:
            position += 1
            continue
        name, after = text
        if after + 8 > end:
            # The name runs up against the end of the record, so there is no
            # count to read. Not a lost place -- just the last few bytes.
            break
        frames, literal = struct.unpack_from(">II", record, after)
        stop = after + 8 + frames * 4
        if literal == 1 and 0 < frames <= MAX_FRAMES and stop <= end:
            found.append(
                Animation(
                    name=name.decode(),
                    durations=tuple(struct.unpack_from(f">{frames}I", record, after + 8)),
                )
            )
            position = stop
            continue
        if _string(record, after) is not None:
            # Two names hard against each other. The first one's count is not
            # where this can read it, so it is kept without one -- dropping it
            # would take its place in the order with it, which is the whole
            # mistake -- and the positions stop being vouched for here.
            if aligned is None:
                aligned = len(found)
            found.append(Animation(name=name.decode(), durations=()))
            position = after
            continue
        position += 1
    return tuple(found), len(found) if aligned is None else aligned


def _string(record: bytes, position: int) -> tuple[bytes, int] | None:
    """The length-prefixed name at ``position``, and where it ends.

    ``None`` where there is not one, which is most positions -- this is used to
    walk a record whose layout is not decoded, so it is asked at every byte.
    """
    if position + 8 > len(record) or record[position : position + 3] != ZEROS:
        return None
    length = record[position + 3]
    start = position + 4
    name = record[start : start + length]
    if not (0 < length <= MAX_NAME and len(name) == length and _plain(name)):
        return None
    return name, start + length


def _plain(name: bytes) -> bool:
    """Whether these bytes look like an identifier somebody would have typed.

    Tighter than the printable range :data:`NAME` accepts, because this is used
    to *find* records rather than to read one already located: an animation name
    is an identifier, and admitting spaces and punctuation turned fragments of
    the surrounding binary into plausible-looking names.
    """
    return all(
        0x30 <= byte <= 0x39
        or 0x41 <= byte <= 0x5A
        or 0x61 <= byte <= 0x7A
        or byte == 0x5F
        for byte in name
    )


def _name(record: bytes) -> str | None:
    """The record's name: its first length-prefixed ASCII string."""
    for match in NAME.finditer(record):
        length = match.group(1)[0]
        if len(match.group(2)) >= length:
            return match.group(2)[:length].decode()
    return None


