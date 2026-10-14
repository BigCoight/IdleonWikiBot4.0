"""The Pet Mart's statistics: gaps only across recorded days."""

from __future__ import annotations

from idleonwikibot.subjects.pet_mart import recorded_gaps


def test_a_gap_counts_only_where_every_day_between_was_recorded() -> None:
    recorded = [1, 2, 3, 4, 5, 8, 9, 10]
    # 1 -> 4 is wholly recorded; 4 -> 9 spans days 6 and 7, nobody read them.
    assert recorded_gaps([1, 4, 9, 10], recorded) == [3, 1]


def test_one_appearance_has_no_gap() -> None:
    assert recorded_gaps([238], [238]) == []
