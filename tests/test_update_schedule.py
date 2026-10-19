"""The recording workflow's schedule, as the auto-updated pages state it."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.wiki.schedule import (
    WORKFLOW,
    UnreadSchedule,
    cron,
    hours_and_minute,
    update_values,
)


def test_the_workflow_reads_every_six_hours_at_17_past() -> None:
    values = update_values([], WORKFLOW)
    assert (values["readHours"], values["readMinute"], values["readEvery"]) == ([0, 6, 12, 18], 17, 6)
    assert values["lastReading"] is None


def test_the_newest_reading_is_shown_in_pacific_time(tmp_path: Path) -> None:
    workflow = tmp_path / "w.yml"
    workflow.write_text('on:\n  schedule:\n    - cron: "5 3,15 * * *"\n', encoding="utf-8")
    values = update_values(["2026-10-15T21:23:14Z", "2026-10-18T20:43:20Z"], workflow)
    assert values["readHours"] == [3, 15] and values["readEvery"] == 12
    assert values["lastReading"] == "2026-10-18 13:43"
    assert values["lastReadingAt"] == "2026-10-18T20:43:20Z"


@pytest.mark.parametrize("expression", ["*/5 * * * *", "17 */6 * * 1", "17 1-5 * * *"])
def test_a_cron_this_reader_does_not_know_is_refused(expression: str) -> None:
    with pytest.raises(UnreadSchedule):
        hours_and_minute(expression)


def test_two_cron_lines_are_refused() -> None:
    with pytest.raises(UnreadSchedule):
        cron('- cron: "1 * * * *"\n- cron: "2 * * * *"\n')
