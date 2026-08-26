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
"""

from __future__ import annotations

import gzip
import re
import struct
from dataclasses import dataclass
from enum import IntEnum

from idleonwikibot.extract.errors import ExtractionError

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
class Resource:
    """One entry of the resource table."""

    id: int
    kind: int
    name: str
    #: For an actor type, the sprite it draws itself with.
    sprite_id: int | None = None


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
            Resource(id=identifier, kind=kind, name=_name(record) or "", sprite_id=sprite)
        )
    return resources


def _name(record: bytes) -> str | None:
    """The record's name: its first length-prefixed ASCII string."""
    for match in NAME.finditer(record):
        length = match.group(1)[0]
        if len(match.group(2)) >= length:
            return match.group(2)[:length].decode()
    return None


def names_by_asset(resources: list[Resource]) -> dict[str, str]:
    """Map the numbered filenames onto names.

    Three shapes, all keyed on the bare filename without its extension:

    * ``sound-717`` -- the sound's own name;
    * ``background-228-0`` -- the background's name, for any frame;
    * ``sprite-204-7`` -- the name of the *actor* that draws itself with that
      sprite, which is the useful name. The sprite's own record holds animation
      names rather than a name for the thing.

    Returned as prefixes to match against, since the frame number varies.
    """
    names: dict[str, str] = {}
    for resource in resources:
        if not resource.name:
            continue
        if resource.kind == Kind.Sound:
            names[f"sound-{resource.id}"] = resource.name
        elif resource.kind == Kind.Background:
            names[f"background-{resource.id}"] = resource.name
        elif resource.kind == Kind.ActorType and resource.sprite_id is not None:
            names[f"sprite-{resource.sprite_id}"] = resource.name
    return names
