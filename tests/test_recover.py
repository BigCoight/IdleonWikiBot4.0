"""Tests for finding a lost build's manifest id, and for never fetching it.

The brief said the local depot cache was empty. Measured, Steam's own cache held
667 manifests and two of them were this depot's -- so the ids for a lost build
can be on the disk already, and the first thing this had to do was look properly.
"""

from __future__ import annotations

import struct
from pathlib import Path

from idleonwikibot.store.recover import (
    APP,
    DEPOT,
    DOWNLOAD_PATH,
    METADATA_MAGIC,
    cached_manifests,
    console_command,
)


def varint(value: int) -> bytes:
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        out.append(byte | (0x80 if value else 0))
        if not value:
            return bytes(out)


def manifest_file(
    path: Path,
    depot: int = 1476971,
    gid: int = 1658369253347520411,
    created: int = 1787677815,
    size: int = 321593008,
    chunks: int = 462,
) -> Path:
    """A file shaped like Steam's, carrying only the chunk this module reads."""
    body = b"".join(
        varint(number << 3) + varint(value)
        for number, value in (
            (1, depot), (2, gid), (3, created), (4, 0), (5, size), (6, 1), (7, chunks)
        )
    )
    payload = b"\x99\x88\x77\x66" + struct.pack("<I", 4) + b"junk"
    path.write_bytes(payload + struct.pack("<II", METADATA_MAGIC, len(body)) + body)
    return path


class TestFindingWhatSteamAlreadyHas:
    def test_a_cached_manifest_is_read_for_what_it_says_about_itself(
        self, tmp_path: Path
    ) -> None:
        manifest_file(tmp_path / "1476971_1658369253347520411.manifest")
        found = cached_manifests("1476971", tmp_path)
        assert len(found) == 1
        assert found[0].gid == "1658369253347520411"
        assert found[0].size == 321593008
        assert found[0].chunks == 462
        assert found[0].when.startswith("2026-08-25")

    def test_manifests_come_back_oldest_first(self, tmp_path: Path) -> None:
        # The order that matters: the oldest cached manifest is the one most
        # likely to be a build this machine no longer has.
        manifest_file(tmp_path / "1476971_222.manifest", gid=222, created=200)
        manifest_file(tmp_path / "1476971_111.manifest", gid=111, created=100)
        assert [m.gid for m in cached_manifests("1476971", tmp_path)] == ["111", "222"]

    def test_another_depot_is_not_this_depot(self, tmp_path: Path) -> None:
        manifest_file(tmp_path / "105601_999.manifest", depot=105601, gid=999)
        assert cached_manifests("1476971", tmp_path) == []

    def test_no_cache_at_all_is_a_fact_not_an_error(self, tmp_path: Path) -> None:
        # A fresh Steam install has downloaded nothing, which is worth saying
        # rather than raising over.
        assert cached_manifests("1476971", tmp_path / "absent") == []

    def test_a_file_shaped_differently_is_skipped_not_guessed_at(
        self, tmp_path: Path
    ) -> None:
        # Five integers read by position out of a message that is not the one
        # expected would be five plausible wrong numbers.
        (tmp_path / "1476971_bad.manifest").write_bytes(b"not a manifest at all")
        assert cached_manifests("1476971", tmp_path) == []


class TestTheCommandIsStatedAndNotRun:
    def test_the_console_command_names_the_app_depot_and_manifest(self) -> None:
        assert console_command("1658369253347520411") == (
            f"download_depot {APP} {DEPOT} 1658369253347520411"
        )

    def test_the_command_is_built_from_the_depot_that_was_searched(self) -> None:
        # The command shown is about the depot the cache was read for, so the
        # two cannot drift apart into a plausible wrong instruction.
        assert DEPOT in console_command("1")

    def test_where_it_lands_is_stated_not_left_to_be_guessed(self) -> None:
        # Not beside the installed game, which is the first place a person looks.
        landing = DOWNLOAD_PATH.format(app=APP, depot=DEPOT)
        assert landing.endswith(f"app_{APP}/depot_{DEPOT}/")
