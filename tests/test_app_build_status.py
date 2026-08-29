"""Comparing the installed build against the archive's register."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.app import build_status
from idleonwikibot.core.extract.source import BundleSource, GameNotFound
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry


def test_an_uncaptured_build_is_reported_as_such(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        build_status,
        "load_bundle",
        lambda: BundleSource(data=b"", origin="test", sha256="new-hash"),
    )
    status = build_status.check(Archive(tmp_path / "archive"))
    assert status.found is True
    assert status.captured is None
    assert status.up_to_date is False


def test_an_already_captured_build_is_reported_up_to_date(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    archive = Archive(tmp_path / "archive")
    archive.record(
        VersionEntry(
            sha256="known-hash",
            captured="2026-08-25 00:00:00",
            directory="1.19",
            label="1.19",
        )
    )
    monkeypatch.setattr(
        build_status,
        "load_bundle",
        lambda: BundleSource(data=b"", origin="test", sha256="known-hash"),
    )
    status = build_status.check(archive)
    assert status.up_to_date is True
    assert status.captured is not None
    assert status.captured.label == "1.19"


def test_no_steam_install_is_reported_without_raising(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def _raise() -> BundleSource:
        raise GameNotFound("no install")

    monkeypatch.setattr(build_status, "load_bundle", _raise)
    status = build_status.check(Archive(tmp_path / "archive"))
    assert status.found is False
    assert status.error == "no install"
