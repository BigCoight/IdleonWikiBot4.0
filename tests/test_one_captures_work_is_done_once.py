"""A second run over one capture follows the first rather than repeating it.

Re-deriving a capture is 145 seconds and 124 MB. The app's run lock is the app's
alone, so a ``changelog`` typed in a terminal and the app opened to watch it are
two processes doing the same 145 seconds at once -- **198 s alone against 253 s
side by side on 1.20d**, with the second copy renamed over and thrown away.

What is tested here is that following is *weaker* than a lock in exactly the
ways it has to be. It never refuses, it never waits on a run that has stopped,
and it never waits on itself. Each of those is the failure a lock would have
had, and each is why Task A99 rejected one.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import pytest

from idleonwikibot.core.store import rederived_follow as module
from idleonwikibot.core.store.rederived_build import BUILDING, beside
from idleonwikibot.core.store.rederived_follow import (
    GONE_AFTER,
    HEARTBEAT,
    LOOK_EVERY,
    STALE_AFTER,
    Heartbeat,
    follow,
    in_flight,
    live,
)


def building(work: Path, said: str = "extracting", age: float = 0.0) -> Path:
    """A directory another run is building into, with a beat that old."""
    where = beside(work, BUILDING)
    where.mkdir(parents=True)
    beat = where / HEARTBEAT
    beat.write_text(json.dumps({"said": said, "pid": 1}), encoding="utf-8")
    if age:
        was = time.time() - age
        import os

        os.utime(beat, (was, was))
    return where


class TestABuildInFlightIsFound:
    def test_a_directory_a_run_is_building_into_is_in_flight(
        self, tmp_path: Path
    ) -> None:
        work = tmp_path / "abcdef123456"
        made = building(work)
        assert in_flight(work) == [made]

    def test_the_entry_itself_is_not_a_build(self, tmp_path: Path) -> None:
        work = tmp_path / "abcdef123456"
        work.mkdir(parents=True)
        assert in_flight(work) == []

    def test_a_displaced_entry_is_not_a_build(self, tmp_path: Path) -> None:
        # `beside` also names the directory a finished build displaced. That one
        # is on its way out, and following it would be waiting for a rename.
        work = tmp_path / "abcdef123456"
        work.mkdir(parents=True)
        beside(work, "replaced").mkdir()
        assert in_flight(work) == []

    def test_a_build_that_vanishes_while_being_listed_is_dropped(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Finishing *is* a rename of the build directory onto the entry's name,
        # so the moment a build disappears is the moment a follower is watching
        # hardest. Raising there would kill the run that was waiting politely.
        work = tmp_path / "abcdef123456"
        made = building(work)
        real = Path.stat

        def gone(self: Path, **kwargs: object) -> object:
            if self == made:
                raise FileNotFoundError(2, "renamed into place")
            return real(self, **kwargs)  # type: ignore[arg-type]

        monkeypatch.setattr(Path, "stat", gone)
        assert in_flight(work) == []

    def test_another_captures_build_is_not_this_captures(self, tmp_path: Path) -> None:
        work = tmp_path / "abcdef123456"
        work.mkdir(parents=True)
        building(tmp_path / "ffffff000000")
        assert in_flight(work) == []


class TestALeaderThatHasStoppedIsNotWaitedFor:
    """The whole cost of following, bounded. A follower whose leader died has
    spent one stale window and no more, which is what makes waiting never
    meaningfully worse than the duplicate run it replaces."""

    def test_a_fresh_beat_is_live(self, tmp_path: Path) -> None:
        work = tmp_path / "abcdef123456"
        building(work, said="deciphering")
        beat = live(work)
        assert beat is not None and beat.said == "deciphering"

    def test_a_beat_older_than_the_window_is_not(self, tmp_path: Path) -> None:
        work = tmp_path / "abcdef123456"
        building(work, age=STALE_AFTER + 5)
        assert live(work) is None

    def test_a_build_that_never_beat_is_not(self, tmp_path: Path) -> None:
        # A directory from a run that died before it wrote anything, which
        # `part_builds` reports and never clears -- so one can sit there for
        # weeks and must not stop anybody building.
        work = tmp_path / "abcdef123456"
        beside(work, BUILDING).mkdir(parents=True)
        assert live(work) is None

    def test_this_runs_own_build_is_never_followed(self, tmp_path: Path) -> None:
        # A run waiting for itself is the deadlock a lock would have introduced.
        work = tmp_path / "abcdef123456"
        mine = building(work)
        assert live(work, mine=mine) is None


class TestFollowing:
    def test_with_nothing_in_flight_the_caller_builds(self, tmp_path: Path) -> None:
        work = tmp_path / "abcdef123456"
        work.parent.mkdir(parents=True, exist_ok=True)
        said: list[str] = []
        assert follow(work, "1.20d", said.append) is False
        assert said == []

    def test_a_leader_that_stops_beating_hands_the_work_back(
        self, tmp_path: Path
    ) -> None:
        # Not a refusal and not a wait to the end of a build that is not
        # happening: the caller does exactly what it would have done without
        # any of this.
        work = tmp_path / "abcdef123456"
        made = building(work)
        said: list[str] = []
        (made / HEARTBEAT).unlink()
        assert follow(work, "1.20d", said.append) is False

    def test_a_follower_reports_the_leaders_own_step(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The app must show progress rather than a spinner, which is what it was
        # getting out of doing the work again. The window is shortened here so
        # the beat this writes once goes stale and the wait ends; what is being
        # read is what a follower says, not how long it is willing to wait.
        monkeypatch.setattr(module, "STALE_AFTER", 0.5)
        monkeypatch.setattr(module, "GONE_AFTER", 0.5)
        work = tmp_path / "abcdef123456"
        made = building(work)
        said: list[str] = []
        follow(work, "1.20d", said.append)
        assert any("waits for it" in one for one in said)
        assert any("extracting" in one for one in said)
        assert made.is_dir()


class TestTheWindowIsWideEnoughForTheWorkItWatches:
    """The number that decides this is a measurement, and the fault it fixes was
    found by running it: at five seconds a follower arriving while the leader
    was parsing read a live build as a dead one and built its own."""

    def test_it_outlasts_a_parse_of_the_bundle(self) -> None:
        # `tree_sitter.Parser.parse` over the 25 MB bundle is one C call holding
        # the GIL for 6.5 s, in which the beat thread ticks once. The pipeline
        # parses twice, to extract and to decipher.
        assert STALE_AFTER > 6.5 * 2

    def test_waiting_that_long_still_beats_duplicating_the_work(self) -> None:
        # The bound that makes following safe: a follower whose leader really
        # died waits this out and then builds, and is still ahead of the two
        # runs side by side that it replaces.
        alone, side_by_side = 198.0, 253.0
        assert alone + STALE_AFTER + GONE_AFTER < side_by_side

    def test_one_unreadable_beat_is_not_an_answer(self, tmp_path: Path) -> None:
        # The asymmetry that decides it: looking again costs a quarter of a
        # second and being wrong costs 145. Two measured runs gave up at 1.3 s
        # on a single failed read, with a live leader beating beside them.
        assert GONE_AFTER > LOOK_EVERY * 4


class TestTheHeartbeat:
    def test_it_beats_while_the_build_runs(self, tmp_path: Path) -> None:
        into = tmp_path / "work"
        with Heartbeat(into) as beat:
            assert (into / HEARTBEAT).is_file()
            beat.say("exporting")
            payload = json.loads((into / HEARTBEAT).read_text(encoding="utf-8"))
            assert payload["said"] == "exporting"

    def test_it_leaves_nothing_in_the_directory_that_becomes_the_entry(
        self, tmp_path: Path
    ) -> None:
        # The build directory is renamed onto the entry's name, and an entry
        # holds four artefacts and a stamp. A heartbeat left in one would be
        # served to every reader of that capture from then on.
        into = tmp_path / "work"
        with Heartbeat(into):
            pass
        assert not (into / HEARTBEAT).exists()
