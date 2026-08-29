"""Reading Stencyl's scene table out of ``scenes.mbs``."""

from __future__ import annotations

import gzip
import struct

import pytest

from idleonwikibot.core.extract.scenes import (
    COUNT_AT,
    MAGIC,
    TABLE_START,
    SceneTableError,
    names_by_id,
    read_scenes,
)

#: A handful of real 1.19 scenes, including the gap at id 2 that the game ships.
SCENES = [(0, "GrasslandsA"), (1, "Junglej"), (3, "GrasslandaTown"), (15, "SewerB")]


def build(
    scenes: list[tuple[int, str]],
    *,
    magic: int = MAGIC,
    count_at: int = COUNT_AT,
    count: int | None = None,
    pool_end: int | None = None,
    offsets: list[int] | None = None,
) -> bytes:
    """A ``scenes.mbs`` of the shape the reader expects, or a broken one.

    Every keyword breaks exactly one of the reader's checks, so a test can say
    which one it is pinning.
    """
    directory = b"".join(
        struct.pack(">III", identifier, position + 1, 0)
        for position, (identifier, _name) in enumerate(scenes)
    )
    at = TABLE_START + len(directory)
    pool, real_offsets = b"", []
    for _identifier, name in scenes:
        real_offsets.append(at)
        pool += struct.pack(">I", len(name)) + name.encode("ascii")
        at += 4 + len(name)
    header = struct.pack(
        ">9I",
        2,
        magic,
        0,
        at if pool_end is None else pool_end,
        4,
        count_at,
        0,
        len(scenes) if count is None else count,
        25,
    )
    listed = real_offsets if offsets is None else offsets
    table = struct.pack(">II", len(scenes) + 1, 24) + b"".join(
        struct.pack(">I", offset) for offset in listed
    )
    return header + directory + pool + table


def test_ids_and_names_come_back_paired() -> None:
    # The pairing is by directory position, not by id: ids are not contiguous,
    # so anything that indexed the pool by id would be wrong from the gap on.
    scenes = read_scenes(build(SCENES))
    assert [(s.id, s.name) for s in scenes] == SCENES


def test_the_table_is_read_gzipped_as_the_game_ships_it() -> None:
    assert read_scenes(gzip.compress(build(SCENES))) == read_scenes(build(SCENES))


def test_a_file_that_is_not_a_stencyl_container_is_refused() -> None:
    # Every offset below the header is a bare constant, so the magic is the only
    # thing standing between a wrong file and a directory full of garbage.
    with pytest.raises(SceneTableError, match="Stencyl container"):
        read_scenes(build(SCENES, magic=0xDEADBEEF))


def test_a_header_that_moved_its_count_is_refused() -> None:
    with pytest.raises(SceneTableError, match="count is at byte"):
        read_scenes(build(SCENES, count_at=40))


def test_a_count_that_does_not_fit_is_refused() -> None:
    with pytest.raises(SceneTableError, match="does not fit"):
        read_scenes(build(SCENES, count=9000))


def test_repeated_ids_are_refused() -> None:
    # Two entries claiming one id means the directory is being read at the wrong
    # stride, and half the names would land on the wrong map.
    with pytest.raises(SceneTableError, match="distinct ids"):
        read_scenes(build([(4, "MininggA"), (4, "MininggB")]))


def test_names_that_do_not_end_where_the_header_says_are_refused() -> None:
    # The pool has no separators. A name read one byte short shifts every name
    # after it and still produces pronounceable words, so the only way to catch
    # it is to insist the walk lands exactly where the header says.
    end = TABLE_START + len(SCENES) * 12 + sum(4 + len(n) for _i, n in SCENES)
    with pytest.raises(SceneTableError, match="out of step"):
        read_scenes(build(SCENES, pool_end=end + 4))


def test_a_name_that_is_not_plain_text_is_refused() -> None:
    blob = bytearray(build(SCENES))
    blob[TABLE_START + len(SCENES) * 12 + 4] = 0x00
    with pytest.raises(SceneTableError, match="not plain text"):
        read_scenes(bytes(blob))


def test_the_files_own_offset_table_is_checked_against_the_parse() -> None:
    # The file states where each name is. Checking the walk against that turns
    # "the names looked reasonable" into "the file agrees", which is the whole
    # reason the trailing table is read at all.
    wrong = [TABLE_START + len(SCENES) * 12] * len(SCENES)
    with pytest.raises(SceneTableError, match="offset table disagrees"):
        read_scenes(build(SCENES, offsets=wrong))


def test_names_by_id_keys_on_the_scene_number() -> None:
    assert names_by_id(read_scenes(build(SCENES)))[15] == "SewerB"
