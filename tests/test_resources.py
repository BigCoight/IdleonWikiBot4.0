"""Stencyl's resource table, and the one thing about it that can go quietly wrong.

The names come out of this file in *order*, and the caller matches the kth
animation to the kth sheet that ships. So the subject here is not whether a name
is read correctly -- it is whether the scan can still say how many it has read.
An animation walked past is not one name missing. It is every name after it on
the wrong picture.
"""

from __future__ import annotations

import struct

import pytest

from idleonwikibot.core.extract.resources import (
    Kind,
    Resource,
    ResourceTableError,
    read_resources,
)

HEADER = 36
DIRECTORY = 8


def entry(name: str, frames: int, duration: int = 100) -> bytes:
    """One animation the scan understands: name, count, the literal 1, durations."""
    body = name.encode()
    return (
        struct.pack(">I", len(body))
        + body
        + struct.pack(">II", frames, 1)
        + struct.pack(f">{frames}I", *([duration] * frames))
    )


def named(name: str) -> bytes:
    """A length-prefixed name with nothing the scan recognises behind it."""
    body = name.encode()
    return struct.pack(">I", len(body)) + body


def table(records: list[tuple[int, bytes]]) -> bytes:
    """A resource table holding these ``(kind, body)`` records.

    The eight bytes before a record's id are padding in the real file and are
    never read, so they are zeros here.
    """
    header = bytearray(HEADER)
    struct.pack_into(">I", header, 28, len(records))
    directory = bytearray()
    bodies = bytearray()
    start = HEADER + len(records) * DIRECTORY
    for index, (kind, body) in enumerate(records):
        full = bytes(8) + struct.pack(">I", index + 1) + body
        directory += struct.pack(">II", kind, start + len(bodies))
        bodies += full
    return bytes(header) + bytes(directory) + bytes(bodies)


def sprite(body: bytes) -> list[Resource]:
    return read_resources(table([(Kind.Sprite, body)]))


class TestTheAnimationsOfASprite:
    def test_they_come_out_in_the_order_the_record_lists_them(self) -> None:
        found = sprite(entry("mushG", 16) + entry("mushR", 19))[0]
        assert [(a.name, a.frames) for a in found.animations] == [
            ("mushG", 16),
            ("mushR", 19),
        ]

    def test_the_durations_are_kept_because_their_length_is_the_frame_count(self) -> None:
        found = sprite(entry("poop", 3, duration=140))[0]
        assert found.animations[0].durations == (140, 140, 140)

    def test_only_a_sprite_is_read_for_animations(self) -> None:
        # An actor type's record has a sprite id at a fixed offset and no
        # animation list; reading one as a sprite would invent entries.
        found = read_resources(table([(Kind.ActorType, entry("mushG", 4) + bytes(80))]))
        assert found[0].animations == ()


class TestWhereTheScanLosesCount:
    def test_two_names_in_a_row_stop_the_positions(self) -> None:
        # This is the shape that broke it: `w7b2` carries no count the scan can
        # read, and `w7b12`'s count sits where `w7b2`'s would be. Reading past
        # `w7b2` moved every later sheet along by one.
        found = sprite(entry("mushG", 4) + named("w7b2") + entry("w7b12", 6))[0]
        assert [a.name for a in found.animations] == ["mushG", "w7b2", "w7b12"]
        assert found.aligned == 1

    def test_the_name_is_kept_even_though_its_count_cannot_be_read(self) -> None:
        # Dropping it would take its place in the order with it, which is the
        # whole mistake. A name with no count still holds the queue.
        found = sprite(entry("mushG", 4) + named("w7b2") + entry("w7b12", 6))[0]
        assert found.animations[1].durations == ()
        assert found.animations[1].frames == 0

    def test_everything_after_the_stop_stays_readable_but_unplaced(self) -> None:
        body = entry("first", 2) + named("w7b2") + entry("w7b12", 6) + entry("later", 3)
        found = sprite(body)[0]
        assert [a.name for a in found.animations] == ["first", "w7b2", "w7b12", "later"]
        assert found.aligned == 1

    def test_a_clean_record_vouches_for_every_position(self) -> None:
        found = sprite(entry("mushG", 4) + entry("mushR", 6))[0]
        assert found.aligned == len(found.animations) == 2

    def test_bytes_that_read_as_a_name_but_stand_alone_do_not_stop_it(self) -> None:
        # A plausible name turns up in binary constantly. Only a name *followed
        # by another name* is evidence of an entry shape this cannot hold, and
        # stopping on anything looser would cost names for no reason.
        noise = named("zz") + struct.pack(">II", 9, 77)
        found = sprite(entry("first", 2) + noise + entry("second", 3))[0]
        assert [a.name for a in found.animations] == ["first", "second"]
        assert found.aligned == 2

    def test_a_name_against_the_end_of_the_record_is_not_a_crash(self) -> None:
        assert sprite(entry("first", 2) + named("tail"))[0].animations[0].name == "first"


class TestARecordThatIsNotWhatThisExpects:
    def test_a_count_that_does_not_fit_the_file_is_refused(self) -> None:
        blob = bytearray(table([(Kind.Sprite, entry("mushG", 2))]))
        struct.pack_into(">I", blob, 28, 50_000)
        with pytest.raises(ResourceTableError, match="does not fit"):
            read_resources(bytes(blob))

    def test_a_record_inside_the_directory_is_refused(self) -> None:
        blob = bytearray(table([(Kind.Sprite, entry("mushG", 2))]))
        struct.pack_into(">I", blob, HEADER + 4, 8)
        with pytest.raises(ResourceTableError, match="inside the directory"):
            read_resources(bytes(blob))
