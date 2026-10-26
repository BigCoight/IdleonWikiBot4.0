"""The wiki client paces writes and renders across processes, and skips a save that would change nothing."""

from __future__ import annotations

import time

import pytest

from idleonwikibot.core.wiki import pacing
from idleonwikibot.core.wiki.write_client import _same


@pytest.fixture()
def shared_state(tmp_path, monkeypatch):
    monkeypatch.setattr(pacing, "STATE", tmp_path / "pace.json")
    monkeypatch.setattr(pacing, "LOCK", tmp_path / "pace.lock")


def test_actions_are_paced_by_kind() -> None:
    assert pacing.kind_of("edit") == "write" and pacing.kind_of("purge") == "write"
    assert pacing.kind_of("parse") == "render" and pacing.kind_of("expandtemplates") == "render"
    assert pacing.kind_of("query") is None and pacing.kind_of("cargoquery") is None


def test_a_second_write_waits_for_the_gap(shared_state, monkeypatch) -> None:
    monkeypatch.setenv("IDLEON_WIKI_WRITE_GAP", "0.3")
    assert pacing.wait("edit") == 0
    started = time.time()
    pacing.wait("edit")
    assert time.time() - started >= 0.25
    assert pacing.wait("query") == 0


def test_kinds_do_not_wait_on_each_other(shared_state, monkeypatch) -> None:
    monkeypatch.setenv("IDLEON_WIKI_WRITE_GAP", "5")
    monkeypatch.setenv("IDLEON_WIKI_RENDER_GAP", "5")
    pacing.wait("edit")
    assert pacing.wait("parse") == 0


def test_a_save_that_changes_nothing_is_recognised() -> None:
    assert _same("text\n", "text", "")
    assert not _same("text", "other", "")
    assert not _same(None, "text", "")
    assert _same('{\n\t"a": 1\n}', '{"a": 1.0}', "json")
    assert not _same('{"a": 1}', '{"a": 2}', "json")


def test_a_lock_being_removed_is_waited_for(shared_state, monkeypatch) -> None:
    # Windows answers "access denied" when a directory is created while another
    # thread is removing it: the lock is held for that instant, not broken.
    made = pacing.Path.mkdir
    refusals = [PermissionError(5, "Access is denied")]

    def mkdir(self, *args, **kwargs):
        if self == pacing.LOCK and refusals:
            raise refusals.pop()
        return made(self, *args, **kwargs)

    monkeypatch.setattr(pacing.Path, "mkdir", mkdir)
    with pacing._locked():
        assert pacing.LOCK.is_dir()
    assert not refusals and not pacing.LOCK.exists()
