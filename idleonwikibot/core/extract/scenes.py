"""Stencyl's scene table: the map names behind ``scene-15.mbs``.

318 packaged files are named after nothing but a number -- 159 maps, each shipped
as a ``scene-<id>.mbs`` and a ``scene-<id>.scn``. The table saying which map each
number is ships beside them as ``assets/data/scenes.mbs``, packed into
``lib/default.pak`` like the resource table. See :mod:`extract.pak`.

Format, once decompressed:

===========================  =================================================
bytes 0-35                   header; word 1 is the ``.mbs`` magic, word 7 is the
                             scene count, word 3 is where the string pool ends
then 12 bytes per scene       ``(id, ordinal, 0)``, big-endian uint32s
then, one per scene           a length-prefixed ASCII name, in directory order
then                          ``(capacity, stride)`` and one uint32 offset per
                             name, pointing back into the pool
===========================  =================================================

The directory entry is 12 bytes where the resource table's is 8, which is why
this is a separate reader rather than a parameter on that one: the two files
share a container header and nothing else.

Only the id is taken from the directory. The second word is the entry's own
1-based position and the third is always zero, so neither says anything the
order does not already say.

**Why the names can be trusted.** The mapping was confirmed against the game
rather than assumed, three ways. The pool parse ends exactly on the offset the
header names, with no bytes left over; the trailing table's 159 offsets match
the 159 positions the parse walked, one for one; and every ``scene-<id>.mbs``
carries its own name as the first string in its own pool, which agreed with this
table 159 times out of 159. That last check overturned the first reading -- the
game sends banned players to ``scenes[15]``, which looks like it ought to be
``PlayerSelect`` and is really ``SewerB``.
"""

from __future__ import annotations

import gzip
import struct
from dataclasses import dataclass

from idleonwikibot.core.extract.errors import ExtractionError

#: Identifies a Stencyl ``.mbs`` container. Checked because every other offset
#: here is a bare constant: a file that is not one of these would be read as a
#: count of nonsense and a directory of garbage, and would raise somewhere much
#: further along with nothing useful to say.
MAGIC = 0xAF9290C0
MAGIC_AT = 4

#: The scene count. Header word 5 holds this same 28 in every ``.mbs`` inspected,
#: which reads as the format saying where it keeps its count -- so it is
#: validated rather than trusted, since a format that moved the count would
#: otherwise be read as a count of whatever happened to be at byte 28.
COUNT_AT = 28
COUNT_SAYS_AT = 20

#: Where the ``(id, ordinal, 0)`` directory starts, and how wide an entry is.
TABLE_START = 36
ENTRY_SIZE = 12

#: Header word holding the offset of the trailing name-offset table, which is
#: also exactly where the string pool ends.
POOL_END_AT = 12

#: ``(capacity, stride)`` precede the offsets themselves.
OFFSETS_START = 8

#: No scene name is anywhere near this long. A stray length prefix read out of
#: the wrong place is usually enormous, so the bound catches it before the slice
#: silently returns a short string.
MAX_NAME = 128


class SceneTableError(ExtractionError):
    """The scene table could not be read."""


@dataclass(frozen=True, slots=True)
class Scene:
    """One map, as the scene table records it."""

    #: The number in ``scene-15.mbs``. Not contiguous -- 1.19 ships 0..159 with
    #: 2 missing, and the packaged files have exactly the same gap.
    id: int
    #: The name the game's own code compares against, typos and all:
    #: ``GrasslandaTown``, ``Junglej``, ``zDesertaTown``.
    name: str


def read_scenes(blob: bytes) -> list[Scene]:
    """Decode ``scenes.mbs``.

    Args:
        blob: The file's bytes, gzipped as the game ships it or already plain.

    Raises:
        SceneTableError: If the table is not the shape this understands. Raised
            rather than returning what could be parsed: a half-read directory
            would name some maps correctly and the rest confidently wrong.
    """
    if blob[:2] == b"\x1f\x8b":
        blob = gzip.decompress(blob)
    if len(blob) < TABLE_START:
        raise SceneTableError("The scene table is too short to hold a header.")

    (magic,) = struct.unpack_from(">I", blob, MAGIC_AT)
    if magic != MAGIC:
        raise SceneTableError(
            f"The scene table starts {magic:#010x}, not the {MAGIC:#010x} that "
            "marks a Stencyl container. This is not the file it used to be."
        )
    (count_at,) = struct.unpack_from(">I", blob, COUNT_SAYS_AT)
    if count_at != COUNT_AT:
        raise SceneTableError(
            f"The header says its count is at byte {count_at}, not {COUNT_AT}. "
            "The layout has changed and every offset below is now a guess."
        )

    (count,) = struct.unpack_from(">I", blob, COUNT_AT)
    pool_start = TABLE_START + count * ENTRY_SIZE
    (pool_end,) = struct.unpack_from(">I", blob, POOL_END_AT)
    if not 0 < count < 100_000 or not pool_start < pool_end <= len(blob):
        raise SceneTableError(
            f"The scene table claims {count} scenes with a string pool running "
            f"to {pool_end}, which does not fit in {len(blob)} bytes."
        )

    ids = [
        struct.unpack_from(">I", blob, TABLE_START + index * ENTRY_SIZE)[0]
        for index in range(count)
    ]
    if len(set(ids)) != count:
        raise SceneTableError(
            f"The scene table lists {count} scenes but only {len(set(ids))} "
            "distinct ids, so its entries cannot each name one map."
        )

    names, positions = _pool(blob, pool_start, pool_end, count)
    _check_offsets(blob, pool_end, positions)
    return [
        Scene(id=identifier, name=name)
        for identifier, name in zip(ids, names, strict=True)
    ]


def _pool(
    blob: bytes, start: int, end: int, count: int
) -> tuple[list[str], list[int]]:
    """The length-prefixed names, with the offset each one was found at.

    Landing exactly on ``end`` is the check that matters: the pool carries no
    separators, so a name read one byte short would shift every name after it and
    still produce plausible words.
    """
    names: list[str] = []
    positions: list[int] = []
    at = start
    for index in range(count):
        if at + 4 > end:
            raise SceneTableError(
                f"The string pool ran out after {index} of {count} names."
            )
        positions.append(at)
        (length,) = struct.unpack_from(">I", blob, at)
        if not 0 < length <= MAX_NAME or at + 4 + length > end:
            raise SceneTableError(
                f"The name at byte {at} claims {length} characters, which does "
                f"not fit in the pool ending at {end}."
            )
        raw = blob[at + 4 : at + 4 + length]
        if not all(0x20 <= byte <= 0x7E for byte in raw):
            raise SceneTableError(
                f"The name at byte {at} is not plain text: {raw!r}."
            )
        names.append(raw.decode("ascii"))
        at += 4 + length
    if at != end:
        raise SceneTableError(
            f"{count} names ended at byte {at}, but the header puts the end of "
            f"the string pool at {end}. The names are out of step with the table."
        )
    return names, positions


def _check_offsets(blob: bytes, table_at: int, positions: list[int]) -> None:
    """Confirm the file's own name-offset table agrees with the parse.

    The file states where each name is, so the walk above can be checked against
    it rather than believed. Nothing needs the table otherwise -- it is kept only
    for this, because it turns "the names looked reasonable" into "the file says
    so".
    """
    listed = [
        struct.unpack_from(">I", blob, table_at + OFFSETS_START + 4 * index)[0]
        for index in range(len(positions))
        if table_at + OFFSETS_START + 4 * index + 4 <= len(blob)
    ]
    if listed != positions:
        # Not `strict=True`: a truncated table is one of the ways this fails, and
        # the shorter of the two is where the disagreement starts.
        pairs = zip(listed, positions, strict=False)
        first = next(
            (index for index, (a, b) in enumerate(pairs) if a != b),
            min(len(listed), len(positions)),
        )
        raise SceneTableError(
            f"The file's own offset table disagrees with the names read out of "
            f"it, first at name {first}. The scene names cannot be trusted."
        )


def names_by_id(scenes: list[Scene]) -> dict[int, str]:
    """Map scene ids onto names, for matching ``scene-15`` filenames."""
    return {scene.id: scene.name for scene in scenes if scene.name}
