"""Reading one ``.mbs`` file with the types the bundle declares.

The container is a heap with a 24-byte header at address zero, and every offset
in it is an address into the same buffer:

===========================  =================================================
``version``                  2, and the engine's own reader refuses anything
                             else rather than guessing at the difference
``typeTableHash``            the hash of the type set the file was written
                             against; :mod:`extract.mbs_types` reads the same
                             number out of the bundle
``typeTablePointer``         where the file repeats the type declarations, or
                             zero. Every file the game ships says zero, so the
                             bundle's declarations are the only description
``stringTablePointer``       ``[count][offset]*count``; each offset points at a
                             ``[length][bytes]`` string. Index 0 is the empty
                             string, which is how a field says it has none
``root``                     a dynamic: a typecode and one value
===========================  =================================================

A **record** is its fields laid end to end at the addresses their type declares.
A **list** is ``[length][typecode]`` and then that many elements of that type's
size. A **dynamic** is ``[typecode][value]``, where the value is the thing itself
for a number or a boolean and an address for anything larger. Nothing is aligned
and nothing is tagged: a one-byte boolean in the middle of a record shifts every
field after it by one, which is why the addresses come from the declarations.

**The header is read through the declared ``MbsHeader``, not from constants.**
Writing 0, 4, 8, 12, 16 down here would work today and would be the first thing
to break if the engine ever gains a header field -- and it would break by reading
the string table at the type table's address, which produces a file full of
strings that are real strings from the wrong places.
"""

from __future__ import annotations

import gzip
import struct
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.mbs_types import MbsType, Typedefs

#: The only container version the engine's own reader accepts.
VERSION = 2

#: The key a decoded record carries its type's name under. Chosen not to collide
#: with a field name: the format has records with fields called ``type``,
#: ``name`` and ``id``, so any of those would be overwritten by the value.
TYPE_KEY = "__type__"

#: How deep a file may nest before this stops. The format is a heap and nothing
#: in it forbids a cycle, so a walk that followed one would not return.
MAX_DEPTH = 64

#: No list in the files the game ships is anywhere near this long. A length read
#: out of the wrong place is usually enormous, and the bound turns that into an
#: error rather than an attempt to build it.
MAX_LENGTH = 1_000_000


class MbsError(ExtractionError):
    """An ``.mbs`` file could not be read."""


@dataclass(frozen=True, slots=True)
class Mbs:
    """One decoded file.

    :attr:`root` is whatever the file's root dynamic held -- a record for a
    scene or the game file, a list for the resource, scene and behaviour tables.
    Records are dictionaries of field name to value, carrying their type's name
    under :data:`TYPE_KEY` so a polymorphic list can still be told apart: a
    scene's layers are three different types in one list.
    """

    version: int
    hash: int
    strings: tuple[str, ...]
    root: Any


def read_mbs(blob: bytes, typedefs: Typedefs) -> Mbs:
    """Decode one ``.mbs``.

    Args:
        blob: The file's bytes, gzipped as the game packs it or already plain.
        typedefs: The types this build declares, from the bundle.

    Raises:
        MbsError: If the file is not this container, was written against a
            different type set, or runs out of bytes part way through. Raised
            rather than returning what could be read: the format has no
            separators, so a value taken from the wrong address is not missing,
            it is another value's bytes read as this one's.
    """
    if blob[:2] == b"\x1f\x8b":
        blob = gzip.decompress(blob)
    header = typedefs.named("MbsHeader")
    if len(blob) < header.size:
        raise MbsError(f"{len(blob)} bytes is too short to hold an mbs header.")
    reader = _Reader(blob, typedefs)
    version = reader.integer(header.field("version").address)
    if version != VERSION:
        raise MbsError(
            f"This file says it is mbs version {version}; the engine reads "
            f"version {VERSION} and refuses the rest."
        )
    stated = reader.integer(header.field("typeTableHash").address)
    if stated != typedefs.hash:
        raise MbsError(
            f"The file was written against type set {stated:#010x} and this "
            f"build declares {typedefs.hash:#010x}. Every typecode in it would "
            "name a different type."
        )
    reader.load_strings(reader.integer(header.field("stringTablePointer").address))
    return Mbs(
        version=version,
        hash=stated,
        strings=tuple(reader.strings),
        root=reader.dynamic(header.field("root").address, 0),
    )


class _Reader:
    """One buffer, its string table, and the types to read it with."""

    def __init__(self, blob: bytes, typedefs: Typedefs) -> None:
        self.blob = blob
        self.typedefs = typedefs
        self.strings: list[str] = []

    # -- primitives ----------------------------------------------------

    def integer(self, at: int) -> int:
        self._room(at, 4)
        return int(struct.unpack_from(">i", self.blob, at)[0])

    def real(self, at: int) -> float:
        self._room(at, 4)
        return float(struct.unpack_from(">f", self.blob, at)[0])

    def boolean(self, at: int) -> bool:
        self._room(at, 1)
        return self.blob[at] != 0

    def string(self, at: int) -> str:
        index = self.integer(at)
        if not 0 <= index < len(self.strings):
            raise MbsError(
                f"A string field at byte {at} names entry {index} of a table "
                f"holding {len(self.strings)}."
            )
        return self.strings[index]

    def _room(self, at: int, wanted: int) -> None:
        if at < 0 or at + wanted > len(self.blob):
            raise MbsError(
                f"Byte {at} is outside the {len(self.blob)}-byte file, so the "
                "layout and the file have come apart."
            )

    # -- the string table ----------------------------------------------

    def load_strings(self, at: int) -> None:
        """Read the whole table up front.

        The engine reads a string when a field asks for one and caches it. Doing
        it eagerly here costs one pass over a table of a few thousand entries and
        buys the check below: every offset has to point at a string that fits,
        which catches a table read at the wrong address immediately rather than
        on whichever field first happens to want a name.
        """
        count = self.integer(at)
        if not 0 <= count <= MAX_LENGTH:
            raise MbsError(f"The string table claims {count} entries.")
        for index in range(count):
            start = self.integer(at + 4 + 4 * index)
            length = self.integer(start)
            if not 0 <= length <= MAX_LENGTH:
                raise MbsError(f"String {index} at byte {start} claims {length} bytes.")
            self._room(start + 4, length)
            self.strings.append(
                self.blob[start + 4 : start + 4 + length].decode("latin-1")
            )

    # -- values --------------------------------------------------------

    def value(self, held: MbsType, at: int, depth: int) -> Any:
        """One value of a known type at a known address."""
        if held.primitive == "boolean":
            return self.boolean(at)
        if held.primitive == "integer":
            return self.integer(at)
        if held.primitive == "float":
            return self.real(at)
        if held.primitive == "string":
            return self.string(at)
        if held.primitive == "list":
            return self.list(self.integer(at), depth + 1)
        if held.primitive == "dynamic":
            return self.dynamic(at, depth + 1)
        if held.primitive == "null":
            return None
        return self.record(held, at, depth + 1)

    def dynamic(self, at: int, depth: int) -> Any:
        """A typecode and its value: the one place a file states a type."""
        self._deep(depth)
        held = self.typedefs[self.integer(at)]
        if held.primitive == "null":
            return None
        if held.primitive == "list":
            return self.list(self.integer(at + 4), depth + 1)
        if held.is_record:
            return self.record(held, self.integer(at + 4), depth + 1)
        return self.value(held, at + 4, depth)

    def list(self, at: int, depth: int) -> list[Any] | None:
        """``[length][typecode]`` and that many elements.

        A null list and an empty one are different in the format -- the address
        is zero rather than pointing at a length of zero -- and stay different
        here, because a field the game never set and a field it set to nothing
        are not the same statement about the data.
        """
        self._deep(depth)
        if at == 0:
            return None
        length = self.integer(at)
        held = self.typedefs[self.integer(at + 4)]
        if not 0 <= length <= MAX_LENGTH:
            raise MbsError(f"The list at byte {at} claims {length} elements.")
        if held.size <= 0:
            raise MbsError(
                f"The list at byte {at} holds {held.name}, which is zero bytes "
                "wide, so its elements have no addresses."
            )
        start = at + 8
        return [
            self.value(held, start + index * held.size, depth)
            for index in range(length)
        ]

    def record(self, held: MbsType, at: int, depth: int) -> dict[str, Any] | None:
        """One record's fields, each at the address its type declares."""
        self._deep(depth)
        if at == 0:
            return None
        decoded: dict[str, Any] = {TYPE_KEY: held.name}
        for one in held.fields:
            decoded[one.name] = self.value(one.type, at + one.address, depth)
        return decoded

    def _deep(self, depth: int) -> None:
        if depth > MAX_DEPTH:
            raise MbsError(
                f"The file nests more than {MAX_DEPTH} deep, which no file the "
                "game ships does. It is more likely to hold a cycle."
            )
