"""Tests for reading the bundle out of the Steam install.

Everything here builds a synthetic asar and Steam layout in a temp directory, so
the suite does not require the game to be installed.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

import pytest

from idleonwikibot.core.extract.source import (
    APP_ID,
    BUNDLE_PATH,
    AsarArchive,
    GameNotFound,
    _library_paths,
    _parse_manifest,
    load_bundle,
)

BUNDLE_BYTES = b'la.JadeUpg=function(){return["A 1".split(" ")]};'


def write_asar(path: Path, files: dict[str, bytes]) -> None:
    """Build a minimal asar archive holding files under distBuild/static/game."""
    payload = b""
    entries: dict[str, dict[str, object]] = {}
    for name, content in files.items():
        entries[name] = {"size": len(content), "offset": str(len(payload))}
        payload += content

    header = {
        "files": {
            "package.json": {"size": 2, "offset": str(len(payload))},
            "distBuild": {
                "files": {"static": {"files": {"game": {"files": entries}}}}
            },
        }
    }
    payload += b"{}"

    blob = json.dumps(header).encode("utf-8")
    padding = (4 - len(blob) % 4) % 4
    header_size = len(blob) + 8 + padding
    path.write_bytes(
        struct.pack("<4I", 4, header_size, header_size - 4, len(blob))
        + blob
        + b"\0" * padding
        + payload
    )


@pytest.fixture
def steam(tmp_path: Path) -> Path:
    """A Steam root whose library folder holds the game in a second library."""
    root = tmp_path / "Steam"
    library = tmp_path / "SteamLibrary"
    (root / "steamapps").mkdir(parents=True)
    (library / "steamapps" / "common" / "Legends of Idleon" / "resources").mkdir(
        parents=True
    )

    (root / "steamapps" / "libraryfolders.vdf").write_text(
        '"libraryfolders"\n{\n\t"0"\n\t{\n\t\t"path"\t\t"'
        + str(root).replace("\\", "\\\\")
        + '"\n\t}\n\t"1"\n\t{\n\t\t"path"\t\t"'
        + str(library).replace("\\", "\\\\")
        + '"\n\t}\n}\n',
        encoding="utf-8",
    )
    (library / "steamapps" / f"appmanifest_{APP_ID}.acf").write_text(
        '"AppState"\n{\n\t"appid"\t\t"' + APP_ID + '"\n'
        '\t"name"\t\t"Legends of Idleon MMO"\n'
        '\t"installdir"\t\t"Legends of Idleon"\n'
        '\t"buildid"\t\t"23860451"\n'
        '\t"LastUpdated"\t\t"1787475956"\n}\n',
        encoding="utf-8",
    )
    write_asar(
        library
        / "steamapps"
        / "common"
        / "Legends of Idleon"
        / "resources"
        / "app.asar",
        {"N.js": BUNDLE_BYTES, "game.css": b"body{}"},
    )
    return library / "steamapps" / "common" / "Legends of Idleon"


class TestAsar:
    def test_reads_a_file_from_the_archive(self, steam: Path) -> None:
        archive = AsarArchive(steam / "resources" / "app.asar")
        assert archive.read(*BUNDLE_PATH) == BUNDLE_BYTES

    def test_lists_a_directory(self, steam: Path) -> None:
        archive = AsarArchive(steam / "resources" / "app.asar")
        assert archive.listdir(*BUNDLE_PATH[:-1]) == ["N.js", "game.css"]

    def test_a_missing_path_names_what_was_looked_for(self, steam: Path) -> None:
        archive = AsarArchive(steam / "resources" / "app.asar")
        with pytest.raises(KeyError, match="distBuild/static/game/Nope.js"):
            archive.read("distBuild", "static", "game", "Nope.js")


class TestValveFormats:
    def test_library_paths_includes_every_library(self, steam: Path, tmp_path: Path) -> None:
        paths = _library_paths(tmp_path / "Steam")
        assert (tmp_path / "SteamLibrary") in paths

    def test_manifest_values_are_read(self, steam: Path) -> None:
        manifest = steam.parent.parent / f"appmanifest_{APP_ID}.acf"
        values = _parse_manifest(manifest)
        assert values["buildid"] == "23860451"
        assert values["installdir"] == "Legends of Idleon"


class TestLoadBundle:
    def test_reads_from_an_explicit_game_directory(self, steam: Path) -> None:
        source = load_bundle(game_dir=steam)
        assert source.data == BUNDLE_BYTES
        assert "app.asar" in source.origin

    def test_an_explicit_file_takes_priority(self, steam: Path, tmp_path: Path) -> None:
        loose = tmp_path / "N.js"
        loose.write_bytes(b"la.Other=function(){return[]};")
        assert load_bundle(bundle=loose).data != BUNDLE_BYTES

    def test_hash_identifies_the_bundle(self, steam: Path) -> None:
        source = load_bundle(game_dir=steam)
        assert len(source.sha256) == 64
        assert source.short_hash == source.sha256[:12]

    def test_an_asar_given_as_the_bundle_is_opened_rather_than_hashed(
        self, steam: Path
    ) -> None:
        # `extract <path>/app.asar` is the natural thing to type when the build
        # is a depot download rather than an install, and it used to hash the
        # container. The sha256 is the archive's identity, so that files a real
        # build under a name nothing else agrees with: two recovered builds were
        # extracted this way on 2026-08-28 and one was reported as an unknown
        # build when it was already in the version table.
        asar = steam / "resources" / "app.asar"
        assert load_bundle(bundle=asar).data == BUNDLE_BYTES
        assert load_bundle(bundle=asar).sha256 == load_bundle(game_dir=steam).sha256

    def test_the_origin_says_it_went_inside(self, steam: Path) -> None:
        # The one field that distinguished the two readings after the fact.
        origin = load_bundle(bundle=steam / "resources" / "app.asar").origin
        assert origin.endswith("N.js")

    def test_a_bundle_is_still_read_as_a_bundle(self, tmp_path: Path) -> None:
        # Recognised by shape, not by suffix, and the shape check has to not
        # fire on a minified bundle -- whose first sixteen bytes are real code.
        loose = tmp_path / "N.js"
        loose.write_bytes(b"la.Other=function(){return[]};" * 40)
        assert load_bundle(bundle=loose).data == loose.read_bytes()

    def test_something_that_is_neither_is_read_as_a_bundle_not_guessed_at(
        self, tmp_path: Path
    ) -> None:
        # A short or truncated file has no asar header to find. Reading it as
        # given lets the parser downstream say what is wrong with it.
        odd = tmp_path / "N.js"
        odd.write_bytes(b"tiny")
        assert load_bundle(bundle=odd).data == b"tiny"

    def test_a_directory_without_the_archive_fails_clearly(
        self, tmp_path: Path
    ) -> None:
        with pytest.raises(GameNotFound, match="app.asar"):
            load_bundle(game_dir=tmp_path)


class TestEndToEnd:
    def test_a_bundle_read_from_an_archive_extracts(
        self, steam: Path, tmp_path: Path
    ) -> None:
        from idleonwikibot.core.extract.runner import extract_bundle, load_section

        root = tmp_path / "sections"
        # An empty server archive: the server pass writes its histories for every
        # bundle, and this test is about the bundle's own sections.
        report = extract_bundle(load_bundle(game_dir=steam), "1.19", root, server_root=tmp_path / "server")

        # The passes write sections of their own (underscored: the code facts, the
        # server's histories); the bundle's data sections are the rest.
        assert [one.name for one in report.sections if one.status == "extracted" and not one.name.startswith("_")] == [
            "JadeUpg"
        ]
        assert report.sha256 is not None
        assert load_section("JadeUpg", "1.19", root) == [["A", "1"]]
