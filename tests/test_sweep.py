"""Tests for sweeping the depot history and naming what comes back.

The thing worth testing here is not the fetching, which is somebody else's
session and a network. It is that a label is a fact about the whole run: the
same build gets a different name depending on what came before it, so every
test here is about order.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from idleonwikibot.core.store.sweep import (
    Published,
    SweepReport,
    Swept,
    assign_labels,
    parse_list,
    plan,
    plan_renames,
)

NOW = datetime(2026, 8, 28, tzinfo=UTC)


def at(year: int, month: int, day: int, gid: str, beta: bool = False) -> Published:
    return Published(datetime(year, month, day, tzinfo=UTC), gid, beta)


class TestReadingTheList:
    def test_a_row_is_read_into_a_date_and_an_id(self) -> None:
        rows = parse_list("25 August 2026 - 23:31:46 UTC\t7476548045608738099")
        assert rows[0].gid == "7476548045608738099"
        assert rows[0].when == datetime(2026, 8, 25, 23, 31, 46, tzinfo=UTC)

    def test_the_prose_around_the_list_is_not_a_row(self) -> None:
        # It is a document, not a data file: a title, an explanation of where
        # the dates come from, and a fenced block.
        text = "# Steam depot manifests\n\nApp `1476970`.\n\n```\n"
        assert parse_list(text) == []

    def test_a_beta_row_says_so(self) -> None:
        rows = parse_list("2 April 2021 - 01:00:00 UTC\t123 beta")
        assert rows[0].beta is True

    def test_rows_come_back_oldest_first_whatever_order_they_were_written(self) -> None:
        # The list is newest-first on the page, and the sweep needs the reverse.
        text = "25 August 2026 - 23:31:46 UTC\t2\n22 June 2026 - 18:59:45 UTC\t1"
        assert [row.gid for row in parse_list(text)] == ["1", "2"]

    def test_the_real_list_reads_as_the_whole_of_itself(self) -> None:
        # A regression guard on the transcription: the file is hand-pasted and
        # a row that stopped parsing would silently shorten the sweep.
        path = Path("docs/steam-manifests.md")
        if not path.is_file():  # pragma: no cover - the doc is committed
            return
        text = path.read_text(encoding="utf-8")
        dates = sum(
            1
            for line in text.splitlines()
            if line[:1].isdigit() and "UTC" in line
        )
        assert len(parse_list(text)) == dates


class TestWhatARunFetches:
    def test_it_goes_newest_first_so_it_can_find_the_edge(self) -> None:
        # Not the naming order. Naming is a separate pass that sorts by
        # publication date, and that is what frees the fetch to run backwards --
        # which it has to, because where the sweep should stop is a fact about
        # the oldest build that still states a version.
        rows = [at(2026, 8, 25, "c"), at(2025, 1, 1, "a"), at(2026, 1, 1, "b")]
        assert [one.gid for one in plan(rows, now=NOW)] == ["c", "b", "a"]

    def test_nothing_is_ruled_out_by_date_unless_asked(self) -> None:
        # The maintainer, 2026-08-28: go as far back as RANDOlist versions. A
        # date is a guess about where the banner starts; the banner is not.
        old, recent = at(2021, 4, 2, "old"), at(2026, 6, 22, "recent")
        assert len(plan([old, recent], now=NOW)) == 2

    def test_a_year_bound_can_still_be_asked_for(self) -> None:
        old, recent = at(2021, 4, 2, "old"), at(2026, 6, 22, "recent")
        assert [one.gid for one in plan([old, recent], years=2, now=NOW)] == ["recent"]

    def test_what_the_archive_already_holds_is_not_fetched_again(self) -> None:
        # Hours and gigabytes. The archive records the manifest each capture
        # came from so a run that stops halfway can be started again.
        rows = [at(2026, 1, 1, "a"), at(2026, 2, 1, "b")]
        planned = plan(rows, now=NOW, already=frozenset({"b"}))
        assert [one.gid for one in planned] == ["a"]

    def test_a_beta_build_is_left_out_by_default(self) -> None:
        # It is not part of the release sequence the letters count through, so
        # sweeping one would shift every later letter by one.
        rows = [at(2026, 1, 1, "a"), at(2026, 2, 1, "b", beta=True)]
        assert [one.gid for one in plan(rows, now=NOW)] == ["a"]

    def test_a_beta_build_can_be_asked_for(self) -> None:
        rows = [at(2026, 2, 1, "b", beta=True)]
        assert [one.gid for one in plan(rows, now=NOW, betas=True)] == ["b"]


class TestNamingHappensOnTheWholeRun:
    def test_the_first_build_stating_a_release_is_that_release(self) -> None:
        named = assign_labels([Swept("g1", "aa" * 32, "1.20")])
        assert [one.label for one in named] == ["1.20"]

    def test_the_next_one_stating_it_is_the_hotfix(self) -> None:
        named = assign_labels(
            [
                Swept("g1", "aa" * 32, "1.20"),
                Swept("g2", "bb" * 32, "1.20"),
                Swept("g3", "cc" * 32, "1.20"),
            ]
        )
        assert [one.label for one in named] == ["1.20", "1.20a", "1.20b"]

    def test_this_is_the_25_august_cluster_as_the_sweep_reads_it(self) -> None:
        # The real one, and the reason naming waits for the whole run. Fetched
        # one at a time these are indistinguishable -- all three state `1.20`.
        named = assign_labels(
            [
                Swept("7317111908606784190", "399de2ced67d" + "0" * 52, "1.20"),
                Swept("1658369253347520411", "25daf0ee63c5" + "0" * 52, "1.20"),
                Swept("7476548045608738099", "f189f5ea7665" + "0" * 52, "1.20"),
            ]
        )
        assert [(one.build.short, one.label) for one in named] == [
            ("399de2ced67d", "1.20"),
            ("25daf0ee63c5", "1.20a"),
            ("f189f5ea7665", "1.20b"),
        ]

    def test_each_release_counts_on_its_own(self) -> None:
        named = assign_labels(
            [
                Swept("g1", "aa" * 32, "1.19"),
                Swept("g2", "bb" * 32, "1.20"),
                Swept("g3", "cc" * 32, "1.19"),
            ]
        )
        assert [one.label for one in named] == ["1.19", "1.20", "1.19a"]

    def test_a_build_that_states_nothing_gets_no_name(self) -> None:
        named = assign_labels([Swept("g1", "aa" * 32, None)])
        assert named[0].label is None

    def test_an_unnamed_build_does_not_consume_a_letter(self) -> None:
        # It is not known to belong to the release, so counting it would give
        # the next real build the wrong letter.
        named = assign_labels(
            [
                Swept("g1", "aa" * 32, "1.20"),
                Swept("g2", "bb" * 32, None),
                Swept("g3", "cc" * 32, "1.20"),
            ]
        )
        assert [one.label for one in named] == ["1.20", None, "1.20a"]

    def test_a_gap_marks_every_name_as_worth_checking(self) -> None:
        # The maintainer's call, 2026-08-28: label anyway and record the gap.
        # A missing manifest shifts letters after it and the run cannot know
        # which release it fell in, so the doubt is on all of them.
        named = assign_labels([Swept("g1", "aa" * 32, "1.20")], gaps=1)
        assert named[0].after_gap is True

    def test_no_gap_leaves_the_names_unqualified(self) -> None:
        assert assign_labels([Swept("g1", "aa" * 32, "1.20")])[0].after_gap is False


class TestTheEdgeOfTheBanner:
    def test_the_edge_is_reported_as_a_finding_not_a_failure(self) -> None:
        # It is what the backwards walk was looking for. The run did not break;
        # it reached the era before the game stated its own version.
        report = SweepReport(edge="9126688935474949980")
        assert "9126688935474949980" in report.render()
        assert "states no version" in report.render()

    def test_the_edge_build_is_not_among_the_fetched(self) -> None:
        # The maintainer, 2026-08-28: if RANDOlist carries nothing, ignore it.
        # A build that cannot say what it is has nothing to be named by.
        report = SweepReport(edge="g9")
        assert report.fetched == []

    def test_a_run_that_never_reached_an_edge_says_nothing_about_one(self) -> None:
        report = SweepReport(fetched=[Swept("g", "aa" * 32, "1.20")])
        assert "states no version" not in report.render()


class TestTheReport:
    def test_a_pruned_manifest_is_named_and_explained(self) -> None:
        report = SweepReport(gaps=["7317111908606784190"])
        assert "7317111908606784190" in report.render()
        assert "shifts every letter" in report.render()

    def test_a_clean_run_says_nothing_about_gaps(self) -> None:
        report = SweepReport(fetched=[Swept("g", "aa" * 32, "1.20")])
        assert "pruned" not in report.render()


class TestOneBadBuildDoesNotEndTheRun:
    def test_a_capture_short_of_its_repositories_is_still_reported(self) -> None:
        # The bundle and the pak cannot be derived again; the repositories can,
        # once whatever choked on an old build is fixed. So the run keeps the
        # build and says what it is missing.
        report = SweepReport(
            fetched=[Swept("g1", "aa" * 32, "1.04")], incomplete=["g1"]
        )
        assert "kept incomplete  : 1" in report.render()
        assert "rebuilt without fetching anything again" in report.render()

    def test_a_clean_run_says_nothing_about_incomplete_captures(self) -> None:
        report = SweepReport(fetched=[Swept("g", "aa" * 32, "1.20")])
        assert "kept incomplete  : 0" in report.render()
        assert "rebuilt without fetching" not in report.render()

    def test_the_counts_are_all_shown_even_at_zero(self) -> None:
        # Same reason the extraction run prints its empty categories: a closed
        # category has to be visibly closed rather than merely absent.
        rendered = SweepReport().render()
        for line in ("fetched", "already held", "could not fetch", "could not keep"):
            assert line in rendered


class TestNamingTheGeneratedTree:
    def test_a_directory_named_for_a_hash_takes_the_label(self) -> None:
        plan = plan_renames({"399de2ced67d": "39" * 32}, {"39" * 32: "1.20"})
        assert plan.moves == (("399de2ced67d", "1.20"),)

    def test_one_already_named_is_left_alone(self) -> None:
        assert plan_renames({"1.20": "39" * 32}, {"39" * 32: "1.20"}).moves == ()

    def test_the_build_is_read_from_the_directory_not_its_name(self) -> None:
        # The one that matters. `generated/sections/1.20a` held the build that
        # the sweep renamed to 1.20b, while the real 1.20a sat under its hash.
        # Going by the name would have renamed one build over another.
        plan = plan_renames(
            {"1.20a": "f1" * 32, "25daf0ee63c5": "25" * 32},
            {"f1" * 32: "1.20b", "25" * 32: "1.20a"},
        )
        assert sorted(plan.moves) == [
            ("1.20a", "1.20b"),
            ("25daf0ee63c5", "1.20a"),
        ]

    def test_two_directories_for_one_build_leave_one_named(self) -> None:
        # Extracted under its hash and again under an old label. Only one can
        # have the name, and the bytes are regenerable either way.
        plan = plan_renames(
            {"1.20": "39" * 32, "399de2ced67d": "39" * 32}, {"39" * 32: "1.20"}
        )
        assert plan.duplicates == ("399de2ced67d",)
        assert plan.moves == ()

    def test_a_build_the_archive_does_not_know_is_left_alone(self) -> None:
        # Somebody's working directory. This has no business guessing at it.
        plan = plan_renames({"scratch": "ab" * 32}, {"39" * 32: "1.20"})
        assert plan.unknown == ("scratch",)
        assert plan.moves == ()
