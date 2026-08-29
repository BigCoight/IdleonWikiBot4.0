"""Tests for finding a lost build's manifest id, and for never fetching it.

The brief said the local depot cache was empty. Measured, Steam's own cache held
667 manifests and two of them were this depot's -- so the ids for a lost build
can be on the disk already, and the first thing this had to do was look properly.
"""

from __future__ import annotations

import struct
from pathlib import Path

import pytest

from idleonwikibot.core.store.recover import (
    APP,
    DEPOT,
    DOWNLOAD_PATH,
    METADATA_MAGIC,
    STEAM_USER_VAR,
    STEAMCMD_PATHS,
    cached_manifests,
    console_command,
    find_steamcmd,
    steam_username,
    steamcmd_argv,
    sweep_label,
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


class TestTheSweepOrderIsWhatNamesThings:
    def test_only_the_last_year_is_swept(self) -> None:
        from datetime import UTC, datetime, timedelta

        from idleonwikibot.core.store.recover import CachedManifest, within_sweep

        now = datetime(2026, 8, 28, tzinfo=UTC)
        def at(days: int) -> CachedManifest:
            return CachedManifest(DEPOT, str(days), now - timedelta(days=days), 1, 1)

        found = within_sweep([at(400), at(10), at(200)], days=365, now=now)
        # Oldest first within the window, and the 400-day-old one left out:
        # older builds are a different game, renumbered after 2.52.
        assert [m.gid for m in found] == ["200", "10"]

    def test_the_first_build_of_a_release_is_that_release(self) -> None:
        assert sweep_label("1.20", []) == "1.20"

    def test_the_next_one_stating_it_is_the_hotfix(self) -> None:
        # The whole reason the sweep runs oldest to newest. A build states its
        # release and not its hotfix, so order supplies what the data cannot.
        assert sweep_label("1.20", ["1.20"]) == "1.20a"
        assert sweep_label("1.20", ["1.20", "1.20a"]) == "1.20b"

    def test_a_build_that_states_nothing_gets_no_name(self) -> None:
        # There is no release to count within, so the hash is the only honest
        # name and the capture keeps it.
        assert sweep_label(None, ["1.20"]) is None

    def test_a_different_release_starts_its_own_count(self) -> None:
        assert sweep_label("1.19", ["1.20", "1.20a"]) == "1.19"


class TestSteamcmdIsInvokedNotAuthenticated:
    def test_the_argv_logs_in_and_asks_for_one_depot(self) -> None:
        argv = steamcmd_argv("1658369253347520411", "someone")
        assert argv == [
            "steamcmd",
            "+login", "someone",
            "+download_depot", APP, DEPOT, "1658369253347520411",
            "+quit",
        ]

    def test_no_password_ever_reaches_the_command_line(self) -> None:
        # steamcmd caches the session from the maintainer's own first login.
        # There is no password argument here and there is not meant to be: one
        # on a command line is one in the shell history.
        argv = steamcmd_argv("1", "someone")
        assert not any("pass" in part.lower() for part in argv)

    def test_the_binary_is_found_rather_than_assumed(self) -> None:
        # `steamcmd` bare would be run through the shell's PATH at call time;
        # resolving it first is what lets --run refuse clearly when it is absent
        # instead of failing inside the subprocess.
        argv = steamcmd_argv("1", "someone", steamcmd="C:/steamcmd/steamcmd.exe")
        assert argv[0] == "C:/steamcmd/steamcmd.exe"


class TestFindingSteamcmd:
    def test_an_explicit_path_wins(self, tmp_path: Path) -> None:
        # A convention is not a rule: somebody who unzipped it elsewhere should
        # not have to move it.
        exe = tmp_path / "steamcmd.exe"
        exe.write_text("", encoding="utf-8")
        assert find_steamcmd(str(exe)) == str(exe)

    def test_an_explicit_path_that_is_not_there_is_not_found(
        self, tmp_path: Path
    ) -> None:
        # Refused rather than falling back to a guess: somebody who named a path
        # meant that path, and searching on would run a different binary.
        assert find_steamcmd(str(tmp_path / "absent.exe")) is None

    def test_the_conventional_locations_are_searched(self) -> None:
        # steamcmd ships as a zip with no installer, so it puts nothing on PATH
        # and `--run` reported it missing while it sat in C:\steamcmd.
        assert any("steamcmd" in path for path in STEAMCMD_PATHS)
        assert all(path.endswith("steamcmd.exe") for path in STEAMCMD_PATHS)


class TestTheAccountNameStaysOutOfTheTree:
    def test_the_command_line_wins(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv(STEAM_USER_VAR, "from-the-environment")
        assert steam_username("explicit") == "explicit"

    def test_the_environment_supplies_it_when_nobody_typed_one(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The maintainer, 2026-08-28: the username is not to be in the package
        # anywhere. It is not a secret the way a password is, but it is theirs
        # and not the project's, and a value baked into a file is one somebody
        # else picks up by cloning. An environment variable is the machine's.
        monkeypatch.setenv(STEAM_USER_VAR, "someone")
        assert steam_username(None) == "someone"

    def test_nobody_saying_is_none_rather_than_a_default(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Never a fallback account. One that is wrong fails at Steam; one that
        # belongs to somebody else should not be reachable by cloning.
        monkeypatch.delenv(STEAM_USER_VAR, raising=False)
        assert steam_username(None) is None

    def test_an_empty_variable_is_nobody_saying(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # `set IDLEON_STEAM_USER=` leaves an empty string, and passing that to
        # steamcmd asks it to log in as nobody.
        monkeypatch.setenv(STEAM_USER_VAR, "")
        assert steam_username(None) is None

    def test_there_is_no_default_account_to_bake_one_into(self) -> None:
        # The guard on the rule rather than on one spelling of it. `argv` takes
        # the username as a required argument and `steam_username` has no
        # fallback, so there is nowhere for a real account name to sit.
        import inspect

        assert inspect.signature(steamcmd_argv).parameters["username"].default is (
            inspect.Parameter.empty
        )
        assert inspect.signature(steam_username).parameters["explicit"].default is None
