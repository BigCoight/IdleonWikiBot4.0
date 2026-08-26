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
decoding the record's layout, which is not understood. The scan is deliberately
conservative: it recovers 231 of sprite 2's animations and skips any whose shape
it does not recognise, so the list is short rather than wrong. What that costs is
stated where it is used -- a filename is matched by *ordinal position among the
sheets that exist*, so a skipped animation shifts everything after it. See
:mod:`repos.misc.asset_repo` and ``context/state/assets.md``.
"""

from __future__ import annotations

import gzip
import re
import struct
from dataclasses import dataclass
from enum import IntEnum

from idleonwikibot.extract.errors import ExtractionError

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
    #: what makes the sheet's grid recoverable.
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
                animations=_animations(record) if kind == Kind.Sprite else (),
            )
        )
    return resources


def _animations(record: bytes) -> tuple[Animation, ...]:
    """A sprite's animations, in the order the record lists them.

    Found by signature rather than by offset, because the sprite record's layout
    is not decoded: three zero bytes, a length, a name, a frame count, a literal
    ``1``, then that many big-endian durations. The literal is what makes the
    signature worth trusting -- four bytes reading exactly 1 immediately after a
    plausible name and a plausible count is rare, and requiring it took a scan
    that found junk down to one that does not.

    **This under-reads on purpose.** An animation whose shape does not match is
    skipped rather than guessed at, so the list is short rather than wrong;
    sprite 2 yields 231. A caller must therefore not treat a position in this
    tuple as an animation id.
    """
    found: list[Animation] = []
    position, end = 0, len(record)
    while position < end - 8:
        if record[position : position + 3] != ZEROS:
            position += 1
            continue
        length = record[position + 3]
        start = position + 4
        name = record[start : start + length]
        after = start + length
        if not (0 < length <= MAX_NAME and after + 8 <= end and _plain(name)):
            position += 1
            continue
        frames, literal = struct.unpack_from(">II", record, after)
        stop = after + 8 + frames * 4
        if literal != 1 or not 0 < frames <= MAX_FRAMES or stop > end:
            position += 1
            continue
        found.append(
            Animation(
                name=name.decode(),
                durations=tuple(struct.unpack_from(f">{frames}I", record, after + 8)),
            )
        )
        position = stop
    return tuple(found)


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


