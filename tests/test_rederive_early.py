"""The previous build's rebuild starts beside the new build only when the comparison will need it."""

from __future__ import annotations

from concurrent.futures import Future
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from idleonwikibot.core.store import rederive_early
from idleonwikibot.core.store.rederive_early import EarlyPredecessor


class FakePool:
    submitted: list[tuple[Any, ...]] = []

    def __init__(self, max_workers: int) -> None:
        pass

    def submit(self, function: Any, *args: Any) -> Future[None]:
        FakePool.submitted.append(args)
        done: Future[None] = Future()
        done.set_result(None)
        return done

    def shutdown(self) -> None:
        pass


def archive(bundle: bool = True, entries: int = 1) -> Any:
    previous = SimpleNamespace(label="1.22", sha256="abc", short_hash="abc")
    return SimpleNamespace(
        root=Path("archive"),
        in_build_order=lambda: [previous] * entries,
        has_bundle=lambda _sha: bundle,
    )


@pytest.fixture(autouse=True)
def pool(monkeypatch: pytest.MonkeyPatch) -> None:
    FakePool.submitted = []
    monkeypatch.setattr(rederive_early, "ProcessPoolExecutor", FakePool)
    monkeypatch.setattr(rederive_early, "served", lambda work: False)


def test_a_predecessor_behind_today_s_code_is_rebuilt_beside_the_new_build() -> None:
    early = EarlyPredecessor(archive(), at_the_time=False, workers=0)
    assert early.label == "1.22"
    assert FakePool.submitted == [(Path("archive"), "abc")]
    early.finish()


def test_nothing_starts_when_the_cache_already_holds_todays_rebuild(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(rederive_early, "served", lambda work: True)
    assert EarlyPredecessor(archive(), False, 0).label is None
    assert FakePool.submitted == []


@pytest.mark.parametrize(
    ("at_the_time", "workers", "held", "entries"),
    [(True, 0, True, 1), (False, 1, True, 1), (False, 0, False, 1), (False, 0, True, 0)],
)
def test_nothing_starts_when_it_was_not_asked_or_cannot_be_done(
    at_the_time: bool, workers: int, held: bool, entries: int
) -> None:
    assert EarlyPredecessor(archive(held, entries), at_the_time, workers).label is None
    assert FakePool.submitted == []
