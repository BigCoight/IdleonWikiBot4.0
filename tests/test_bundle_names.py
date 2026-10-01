"""Tests for finding the game bundle inside an asar under either of its names.

Builds up to 2023 ship `Z.js`, later ones `N.js`. An asar holding neither is
refused rather than hashed as if it were the bundle.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

import pytest

from idleonwikibot.core.extract.source import GameNotFound, load_bundle


def asar(path: Path, name: str, content: bytes) -> Path:
    """The smallest asar `AsarArchive` reads: one file under distBuild/static/game."""
    header = {
        "files": {
            "distBuild": {
                "files": {
                    "static": {
                        "files": {
                            "game": {
                                "files": {name: {"size": len(content), "offset": "0"}}
                            }
                        }
                    }
                }
            }
        }
    }
    text = json.dumps(header).encode("utf-8")
    padded = text + b"\0" * (-len(text) % 4)
    path.write_bytes(
        struct.pack("<4I", 4, 8 + len(padded), 4 + len(padded), len(text))
        + padded
        + content
    )
    return path


class TestEitherName:
    def test_an_n_js_is_read(self, tmp_path: Path) -> None:
        source = load_bundle(asar(tmp_path / "app.asar", "N.js", b"var n=1;"))
        assert source.data == b"var n=1;"
        assert source.origin.endswith("game/N.js")

    def test_a_z_js_is_read(self, tmp_path: Path) -> None:
        # January 2023's asar holds `Z.js` and nothing else under game/.
        source = load_bundle(asar(tmp_path / "app.asar", "Z.js", b"var z=1;"))
        assert source.data == b"var z=1;"
        assert source.origin.endswith("game/Z.js")

    def test_an_asar_with_neither_is_refused(self, tmp_path: Path) -> None:
        # Hashing the container instead files an asar's hash as a build.
        with pytest.raises(GameNotFound, match="N.js or Z.js"):
            load_bundle(asar(tmp_path / "app.asar", "Q.js", b"var q=1;"))
