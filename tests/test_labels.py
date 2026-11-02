"""Tests for what a capture may be called.

The scheme: a release is `<major>.<minor>`, the first build of it carries no
letter, and every build after takes the next -- `a`, `b`, `c`.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.store.labels import (
    InvalidLabel,
    before_renumbering_series,
    check,
    next_label,
    parse,
    stated_form,
    suffixes,
)


class TestTheShape:
    @pytest.mark.parametrize(
        "label",
        [
            "1.20",
            "1.20a",
            "1.20z",
            "2.35",
            "10.4c",
            "O1.91",
            "O2.41b",
            "2021-04-02",
            "2021-04-02a",
            "0.1.13",
            "0.1.57b",
            "0.1.561a",
        ],
    )
    def test_a_release_or_a_lettered_build_is_a_label(self, label: str) -> None:
        assert check(label) == label

    @pytest.mark.parametrize(
        "label",
        [
            "1.20A",  # a capital reads as a different build than the one meant
            "1.20a1",  # a letter and a number is two schemes at once
            "1.20ab",  # two letters is not this scheme
            "1.21-hotfix",  # the shape this replaced
            "1",  # no minor
            "o1.91",  # the series prefix is a capital
            "2021-4-2",  # a date is written in full
            "O2021-04-02",  # a date is not in either series
            "O0.1.57",  # an early-access name carries no series prefix
            "0.1.57B",  # nor a capital letter
            "",
        ],
    )
    def test_anything_else_is_refused(self, label: str) -> None:
        with pytest.raises(InvalidLabel):
            check(label)

    def test_a_refusal_is_never_a_correction(self) -> None:
        # `1.20A` is not silently lower-cased. A label is a person's word for a
        # build, and fixing it quietly decides something they may not have meant.
        with pytest.raises(InvalidLabel, match="not a capture label"):
            check("1.20A")

    def test_everything_before_the_trailing_letter_is_the_release(self) -> None:
        # `1.201a` is release 1.201's second build, not release 1.20's. The
        # scheme reads it one way, which is the point of having a scheme.
        assert parse("1.201a") == ("1.201", "a")

    def test_a_label_splits_into_its_release_and_its_letter(self) -> None:
        assert parse("1.20a") == ("1.20", "a")
        assert parse("O1.91b") == ("O1.91", "b")
        assert parse("2021-04-02a") == ("2021-04-02", "a")
        assert parse("1.20") == ("1.20", "")
        assert parse("0.1.57b") == ("0.1.57", "b")
        assert parse("nonsense") is None

    def test_an_early_access_name_states_the_version_after_its_zero(self) -> None:
        assert stated_form("0.1.57") == "1.57"
        assert stated_form("O1.91") == "1.91"
        assert stated_form("1.20") == "1.20"

    def test_early_access_and_dated_releases_come_before_the_renumbering(self) -> None:
        assert before_renumbering_series("0.1.57")
        assert before_renumbering_series("O1.91")
        assert before_renumbering_series("2021-04-02")
        assert not before_renumbering_series("1.20")


class TestWhatComesNext:
    def test_the_first_build_of_a_release_has_no_letter(self) -> None:
        assert next_label([], "1.21") == "1.21"

    def test_the_second_takes_a(self) -> None:
        assert next_label(["1.21"], "1.21") == "1.21a"

    def test_the_third_takes_b(self) -> None:
        assert next_label(["1.21", "1.21a"], "1.21") == "1.21b"

    def test_other_releases_do_not_count(self) -> None:
        assert next_label(["1.20", "1.20a", "1.20b"], "1.21") == "1.21"

    def test_a_gap_is_not_filled(self) -> None:
        # A missing letter is a capture that was lost or forgotten -- the archive
        # lost six of seven on 2026-08-28. Reusing its letter would give one name
        # to two builds.
        assert next_label(["1.21", "1.21b"], "1.21") == "1.21c"

    def test_an_old_series_release_counts_apart_from_the_new(self) -> None:
        assert next_label(["1.91"], "O1.91") == "O1.91"
        assert next_label(["O1.91"], "O1.91") == "O1.91a"

    def test_a_second_build_on_one_date_takes_a(self) -> None:
        assert next_label(["2021-04-02"], "2021-04-02") == "2021-04-02a"

    def test_the_release_must_be_a_release(self) -> None:
        with pytest.raises(InvalidLabel, match="not a release"):
            next_label([], "1.21a")

    def test_running_out_of_letters_is_a_decision_not_a_wrap(self) -> None:
        every = ["1.21"] + [f"1.21{chr(ord('a') + n)}" for n in range(26)]
        with pytest.raises(InvalidLabel, match="nobody has taken"):
            next_label(every, "1.21")

    def test_the_suffixes_of_one_release_are_reported_in_order(self) -> None:
        assert suffixes(["1.20a", "1.20", "1.19", "1.20b"], "1.20") == ["", "a", "b"]


class TestTheTableEnforcesIt:
    def test_every_label_already_recorded_fits(self) -> None:
        # The scheme was written down after the fact, so this is the check that
        # it describes the archive rather than changing it.
        from idleonwikibot.core.store.versions import VersionTable

        for row in VersionTable().rows():
            assert check(row.label) == row.label

    def test_a_release_in_the_table_is_lettered_without_gaps(self) -> None:
        # The property, not a pinned list. It used to read `== ["", "a"]` and
        # went red the day a third 1.20 build was recovered from Steam -- the
        # scheme was working exactly as intended and the test said otherwise.
        from string import ascii_lowercase

        from idleonwikibot.core.store.labels import LABEL
        from idleonwikibot.core.store.versions import VersionTable

        labels = [row.label for row in VersionTable().rows()]
        releases = {match.group(1) for one in labels if (match := LABEL.match(one))}
        assert releases, "the table holds no labels to check"
        for release in releases:
            found = suffixes(labels, release)
            assert found == ["", *ascii_lowercase[: len(found) - 1]]
