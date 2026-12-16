"""Generating the developer question list, and keeping it free of this project's
own vocabulary -- the one rule the document exists to enforce."""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path

import pytest
from conftest import fake_overrides as build_overrides

from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.tools.reports import question_finders as finders
from idleonwikibot.core.tools.reports import question_renderers as renderers
from idleonwikibot.core.tools.reports import questions
from idleonwikibot.core.tools.reports import unnamed_columns as sweep
from idleonwikibot.core.tools.reports.unnamed_columns import (
    FieldSite,
    UnnamedColumn,
    field_sites,
    nested_placeholders,
    unnamed_columns,
)
from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.overrides import save_verdicts


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    """An isolated project tree: overrides, a version's sections, and its docs."""
    # `written_questions` is copied rather than stubbed, so the vocabulary
    # check below runs against the real hand-written entries -- which are the
    # one part of the document a person types and the likeliest place for a
    # word only this project uses to reach somebody outside it.
    fake_overrides = build_overrides(
        tmp_path,
        copy=("section_indexes", "save_indexes", "save_containers", "places", "written_questions"),
    )
    monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake_overrides)
    # Three roots, not one: `generated/` is a sibling of the documents, not a
    # child of them, so pointing the tool at a fixture tree has to say both.
    monkeypatch.setattr(finders, "REPORTS", tmp_path / "reports")
    monkeypatch.setattr(finders, "SECTIONS", tmp_path / "sections")
    monkeypatch.setattr(finders, "EXPORTED", tmp_path / "exported")
    overrides.forget_everything_read()
    save_verdicts.cache_clear()
    (tmp_path / "docs").mkdir()
    (tmp_path / "reports").mkdir()
    (tmp_path / "sections/1.19").mkdir(parents=True)
    yield tmp_path
    overrides.forget_everything_read()
    save_verdicts.cache_clear()


def write_toml(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_section(project: Path, name: str, rows: object, version: str = "1.19") -> None:
    (project / f"sections/{version}/{name}.json").write_text(
        json.dumps(rows), encoding="utf-8"
    )


# ----------------------------------------------------------------------
# save slots


def test_a_container_with_no_matching_section_is_unshipped(project: Path) -> None:
    rules = {"Fn.Rule": RuleRecord(formula="save.NONdummies[8] + save.NONdummies[9]")}
    containers = finders.save_containers(rules, "1.19")
    assert containers["NONdummies"].shipped is False
    assert set(containers["NONdummies"].slots) == {8, 9}


def test_a_container_sharing_a_section_name_is_flagged_shipped(project: Path) -> None:
    write_section(project, "Research", [["a"], ["b"], ["c"]])
    rules = {"Fn.Rule": RuleRecord(formula="1 + save.Research[1]")}
    containers = finders.save_containers(rules, "1.19")
    research = containers["Research"]
    assert research.shipped is True
    assert research.shipped_rows == 3
    assert research.inside_shipped == 1


def test_a_bare_index_with_no_save_prefix_is_not_counted(project: Path) -> None:
    # `CustomLists.Research[1]` is a shipped-table read, an entirely different
    # thing from `save.Research[1]` -- the player's own slot 1. Conflating the
    # two is the exact bug the `save.` prefix exists to prevent.
    rules = {"Fn.Rule": RuleRecord(formula="Research[1] + save.Research[2]")}
    containers = finders.save_containers(rules, "1.19")
    assert set(containers["Research"].slots) == {2}


def test_site_counts_add_up_across_rules(project: Path) -> None:
    rules = {
        "Fn.A": RuleRecord(formula="save.Holes[0] + save.Holes[0]"),
        "Fn.B": RuleRecord(formula="save.Holes[1]"),
    }
    containers = finders.save_containers(rules, "1.19")
    assert containers["Holes"].sites == 3


def test_span_compacts_consecutive_runs() -> None:
    from collections import Counter

    assert renderers._span(Counter({0: 1, 1: 1, 2: 1, 5: 1})) == "0-2, 5"


def test_span_falls_back_to_a_count_when_the_range_is_too_scattered() -> None:
    from collections import Counter

    scattered = Counter(dict.fromkeys(range(0, 400, 4), 1))
    result = renderers._span(scattered)
    assert result.endswith(f"between 0 and {max(scattered)}")


def test_an_answered_container_is_dropped_from_the_public_document(
    project: Path,
) -> None:
    write_toml(
        project / "overrides/names/save_containers.toml",
        '[[container]]\nname = "DNSM"\nverdict = "cache"\n'
        'evidence = "developer: a scratch cache"\n',
    )
    overrides.forget_everything_read()
    save_verdicts.cache_clear()
    from collections import Counter

    container = finders.SaveContainer("DNSM")
    container.slots = Counter({1: 5})
    text = questions.render_public({"DNSM": container}, [], [], [], "1.19")
    assert "DNSM" not in text


# ----------------------------------------------------------------------
# ragged indices


def test_a_ragged_index_shows_its_row_and_width(project: Path) -> None:
    # Index 8, not 6: `Spelunky[6]` is the tunnel-name list and is named in
    # `overrides/names/section_indexes/` now, so an entry for it is dropped
    # rather than asked about -- which is what the next test pins.
    write_section(
        project,
        "Spelunky",
        [["x"] * 15] * 8
        + [["Hustle", "Rizz", "Joy", "Courage", "Mindful", "Savvy"]]
        + [["y"]] * 30,
    )
    (project / "reports/unknown-indexes.md").write_text(
        "| `Spelunky` | 8 | read, but by nothing that carries a name | 3 |\n",
        encoding="utf-8",
    )
    found = finders.ragged_indexes("1.19")
    assert len(found) == 1
    assert found[0].section == "Spelunky"
    assert found[0].index == 8
    assert found[0].width == 6
    assert found[0].row == ["Hustle", "Rizz", "Joy", "Courage", "Mindful", "Savvy"]


def test_an_index_already_bound_is_dropped_even_if_the_report_is_stale(
    project: Path,
) -> None:
    # `reports/unknown-indexes.md` is only regenerated with the 3.0 fork and the
    # bundle to hand, so a name added to `section_indexes.toml` since the last
    # regeneration must still take effect -- the report is not the source of
    # truth, the override is.
    write_section(project, "HolesInfo", [["a"]] * 60)
    write_toml(
        project / "overrides/names/section_indexes/HolesInfo.toml",
        '[[entry]]\nsection = "HolesInfo"\nindex = 54\nname = "JarBonuses"\n'
        'evidence = "wiki"\n',
    )
    overrides.forget_everything_read()
    (project / "reports/unknown-indexes.md").write_text(
        "| `HolesInfo` | 54 | read, but by nothing that carries a name | 2 |\n",
        encoding="utf-8",
    )
    assert finders.ragged_indexes("1.19") == []


def test_a_same_width_named_neighbour_is_proposed(project: Path) -> None:
    write_section(
        project,
        "Spelunky",
        [["a"] * 6, ["b"] * 6, ["c"] * 6],
    )
    write_toml(
        project / "overrides/names/section_indexes/HolesInfo.toml",
        '[[entry]]\nsection = "Spelunky"\nindex = 0\nname = "PlayerSelectSlots"\n'
        'evidence = "rule"\n',
    )
    overrides.forget_everything_read()
    (project / "reports/unknown-indexes.md").write_text(
        "| `Spelunky` | 1 | read, but by nothing that carries a name | 1 |\n",
        encoding="utf-8",
    )
    found = finders.ragged_indexes("1.19")
    assert found[0].matching_neighbour == (0, "PlayerSelectSlots", 6)


def test_a_missing_row_is_reported_rather_than_crashing(project: Path) -> None:
    write_section(project, "WeeklySHOP", [["a"]])
    (project / "reports/unknown-indexes.md").write_text(
        "| `WeeklySHOP` | 9 | read, but by nothing that carries a name | 1 |\n",
        encoding="utf-8",
    )
    found = finders.ragged_indexes("1.19")
    assert found[0].row is None
    assert found[0].width is None


# ----------------------------------------------------------------------
# vocabulary


@pytest.mark.parametrize(
    "text",
    [
        "This blocks BubbaGiftRepo from being ported.",
        "See reports/still-to-port.md for details.",
        "See docs/architecture.md for details.",
        "Recorded in overrides/names/section_indexes/HolesInfo.toml.",
        "We prefix them all save. for clarity.",
        "Our proposal loop reviews twenty a round.",
        "Fixed by decision 65 of this project.",
        "Task 03 gathered the diffs.",
        "Task A116 stripped the narrative.",
    ],
)
def test_project_vocabulary_is_caught(text: str) -> None:
    assert renderers.check_vocabulary(text)


def test_the_game_own_vocabulary_is_not_flagged() -> None:
    text = (
        "`Spelunky[36]` holds `Hustle, Rizz, Joy` -- Charisma trait names? "
        "`HolesInfo[54]` is read 3 times."
    )
    assert renderers.check_vocabulary(text) == []


def test_render_public_never_contains_project_vocabulary(project: Path) -> None:
    write_section(project, "Spelunky", [["a"] * 6, ["b"] * 6])
    (project / "reports/unknown-indexes.md").write_text(
        "| `Spelunky` | 1 | read, but by nothing that carries a name | 1 |\n",
        encoding="utf-8",
    )
    containers = finders.save_containers(
        {"Fn.A": RuleRecord(formula="save.Foo[3]")}, "1.19"
    )
    ragged = finders.ragged_indexes("1.19")
    columns = unnamed_columns("1.19", project / "sections")
    text = questions.render_public(containers, ragged, columns, [], "1.19")
    assert renderers.check_vocabulary(text) == []


# ----------------------------------------------------------------------
# the port tracker, for the internal document


def test_port_sections_reads_repository_names_by_section(project: Path) -> None:
    (project / "reports/still-to-port.md").write_text(
        "### Indexed into a ragged section\n\n"
        "| Repository | Area | Section | Reason |\n"
        "| --- | --- | --- | --- |\n"
        "| `HoleJarRepo` | world5/hole | `HolesInfo` | ragged widths; `[52]` "
        "**unverified** |\n",
        encoding="utf-8",
    )
    found = finders.port_sections(project / "reports/still-to-port.md")
    assert found == {"HolesInfo": ["HoleJarRepo"]}


# ----------------------------------------------------------------------
# unnamed columns


def test_every_placeholder_field_says_which_column_it_reads() -> None:
    # The sweep raises rather than skipping a field whose column nothing
    # states. Without that, a model built by keyword instead of from its row
    # would drop out of the document silently -- a question the developer
    # never gets asked, with nothing to say it went missing.
    assert field_sites()


def _asked(monkeypatch: pytest.MonkeyPatch, *sites: FieldSite) -> None:
    """The sweep's fields, as a test wants them.

    Built by hand rather than taken from the tree: a column leaving this report
    because it was named is what the report is for, so a test anchored to one
    the tree still asks about would need a new anchor every time.
    """
    monkeypatch.setattr(sweep, "field_sites", lambda: list(sites))


def _site(section: str, column: int, model: str = "M", name: str = "x1") -> FieldSite:
    return FieldSite(repo=f"{model}Repo", model=model, name=name, section=section,
                     column=column, row_path=None)


def test_one_column_read_twice_is_one_question(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Two models reading the same column of one section -- `Owlz` column 6 was,
    # for Feather and for OwlUpgrade -- is one question. Asked per field it is
    # the same question twice over; the developer should see it once.
    _asked(monkeypatch, _site("Owlz", 6, "Feather"), _site("Owlz", 6, "OwlUpgrade"))
    columns = unnamed_columns("nonexistent", tmp_path)
    owlz = next(one for one in columns if one.section == "Owlz")
    shared = next(one for one in owlz.columns if one.column == 6)
    assert len(shared.sites) > 1
    assert len({site.section for site in shared.sites}) == 1


def test_a_column_reached_through_a_row_path_is_not_called_a_column() -> None:
    # A repository whose rows are the separated pieces of one entry --
    # `HolesInfo[67]`, split on `|` -- addresses a value of that entry, and
    # `HolesInfo` column 2 would name a column that section has not got.
    column = UnnamedColumn(section="HolesInfo", column=2, row_path=(67, "|"))
    assert column.address.startswith("`HolesInfo[67]`, `|`-separated,")
    assert "value" in column.address


def test_a_row_taking_one_value_from_a_list_has_no_column_to_number() -> None:
    # SpelunkingHaulRepo reads three entries of `Spelunky` side by side -- the names, the
    # numbers and the colours -- so no entry holds a row. "column 0" of a list
    # of twelve numbers is a number that means nothing to whoever is asked, so
    # the address stops at the entry.
    listed = UnnamedColumn(section="Spelunky", column=0, row_path=(3, ""))
    assert listed.address == "`Spelunky[3]`, one value per row"
    assert "column" not in listed.address


def test_a_grouping_level_is_unwrapped_before_a_column_is_sampled(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # `TaskDescriptions` is a list of task groups, each a list of tasks.
    # Sampling the outer level would show a whole group where a value belongs.
    #
    # **This test has changed subject three times and that is the point.**
    # `CardStuff` was the first, until the wiki's own `InfoCard` settled what a
    # card's two numbers are; `SpelunkRocks` was the second, until the wiki's
    # own headings named five of its columns and the developer's notes named the
    # sixth. A section leaving this report is what the report is for, so the
    # column asked about is declared here rather than found in the tree.
    _asked(monkeypatch, _site("TaskDescriptions", 2))
    write_section(project, "TaskDescriptions", [[["0", "1", "2", "3"]]])
    columns = unnamed_columns("1.19", project / "sections")
    tasks = next(one for one in columns if one.section == "TaskDescriptions")
    assert tasks.width == 4
    assert tasks.columns[0].sample == ["2"]


def test_a_section_that_cannot_be_read_says_so_rather_than_sampling_nothing(
    tmp_path: Path,
) -> None:
    columns = unnamed_columns("1.19", tmp_path)
    assert all(one.rows is None and one.first_row is None for one in columns)


def test_the_column_question_uses_no_vocabulary_of_this_project(
    project: Path,
) -> None:
    # The acceptance rule for the whole document, applied to the section it
    # gained: section names and column numbers are the game's own words, and
    # `CardRepo` and `Card.x1` are not.
    columns = unnamed_columns("1.19", project / "sections")
    text = "\n".join(renderers.unnamed_column_question(columns))
    assert renderers.check_vocabulary(text) == []


def test_models_no_repository_declares_are_counted_not_asked_about() -> None:
    # A post office slot and a chapter's four spare values are real questions,
    # but neither is one column of a section's rows. Counting them keeps them
    # visible without inventing an address for them.
    nested = nested_placeholders()
    assert "SpelunkingChapterBonus" in nested
    assert all(name not in {site.model for site in field_sites()} for name in nested)


def test_the_stamp_is_no_longer_one_of_them() -> None:
    # Every one of the thirteen values a stamp's description line holds is read
    # by `_customBlock_StampCostss` or `_customBlock_StampDetails`, so none of
    # them keeps a positional name. A placeholder reappearing here means a
    # column has lost the evidence that named it.
    assert "StampData" not in nested_placeholders()


def test_a_column_holding_one_value_throughout_says_so_in_the_public_question(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Told that a position is `0` in all 63 rows, the person who wrote the table
    # answers "reserved" or "left over" in a word. Asked what it holds, they have
    # to go and look. The two are different questions and only one of them is
    # answerable quickly.
    _asked(monkeypatch, _site("TaskDescriptions", 2))
    write_section(
        project,
        "TaskDescriptions",
        [[["a", "1", "0", "x"], ["b", "2", "0", "y"], ["c", "3", "0", "z"]]],
    )
    columns = unnamed_columns("1.19", project / "sections")
    public = renderers.unnamed_column_question(columns)
    assert any("`0` in all 3 rows" in line for line in public)
    assert renderers.check_vocabulary(" ".join(public)) == []


def test_one_row_is_not_enough_to_call_a_column_constant(project: Path) -> None:
    # In a table of one row every column holds the same value in every row, and
    # saying so is a statement about the table rather than about the column.
    write_section(project, "TaskDescriptions", [[["a", "1", "0", "x"]]])
    columns = unnamed_columns("1.19", project / "sections")
    assert all(
        column.constant is None for section in columns for column in section.columns
    )


def test_a_repository_reading_two_sections_says_which_holds_its_columns() -> None:
    # "column 6" does not say column 6 of *what* when a repository reads two
    # tables. Picking the first declared section would address a column of
    # whichever happened to be written first -- a plausible-looking wrong answer
    # rather than an admitted gap.
    from idleonwikibot.core.tools.reports.unnamed_columns import section_of
    from idleonwikibot.models._core.base import Model
    from idleonwikibot.repos._core.base import Repository

    class Silent(Repository[Model]):
        sections = ("First", "Second")

        def build(self) -> None:
            """Never run: the sweep reads the class, it does not build it."""

    with pytest.raises(ValueError, match="columns_from"):
        section_of(Silent)


def test_a_repository_cannot_name_a_section_it_does_not_read() -> None:
    from idleonwikibot.core.tools.reports.unnamed_columns import section_of
    from idleonwikibot.models._core.base import Model
    from idleonwikibot.repos._core.base import Repository

    class Wrong(Repository[Model]):
        sections = ("First", "Second")
        columns_from = "Third"

        def build(self) -> None:
            """Never run: the sweep reads the class, it does not build it."""

    with pytest.raises(ValueError, match="not one of the sections"):
        section_of(Wrong)


def test_a_model_repr_is_never_asked_about() -> None:
    # `row_id` falls back to the model's repr for a row whose id field it cannot
    # read. That is a defect here, not a question for anyone, and printing it
    # would send this project's own internals to someone outside it.
    from idleonwikibot.core.tools.reports.question_finders import _askable

    assert not _askable("PetStat(pet_id='_', x1=0.0, unlock_order=1)")
    assert not _askable("")
    assert _askable("BirchTree2")


def test_the_games_own_padding_is_not_asked_about() -> None:
    # `FILLER` is not a thing anybody forgot to name, and neither is the single
    # `Z` that fills 161 of the map table's 327 slots.
    from idleonwikibot.core.tools.reports.question_finders import _askable

    assert not _askable("FILLER")
    assert not _askable("Z")
    assert not _askable("_")


def test_the_unnamed_row_question_names_the_table_not_the_repository() -> None:
    # The public document must be readable by someone who has never seen this
    # project, so a question says which of the game's tables an id came from.
    from idleonwikibot.core.tools.reports.question_finders import UnnamedRow
    from idleonwikibot.core.tools.reports.question_renderers import (
        unnamed_row_question,
    )

    lines = unnamed_row_question([UnnamedRow("monster", "BirchTree2", {"MonsterDrops"})])
    text = "\n".join(lines)
    assert "`MonsterDrops`" in text
    assert not renderers.check_vocabulary(text)


def test_the_public_column_bullet_is_an_address_and_the_samples_are_internal(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The two documents are written for two different readers. The person the
    # public one is for wrote these tables, so naming a table and pointing at a
    # position is the whole question -- 51 tables fit on 51 lines. The person
    # reading the internal one is trying to work out what a column *is*, and
    # cannot do that without seeing values, so the samples go there instead of
    # nowhere.
    #
    # A column holding ONE value in every row is the exception and is not a
    # sample: it changes the question rather than illustrating it. This fixture
    # writes a single row, where nothing is constant in any useful sense, so no
    # such value reaches the public document here.
    _asked(monkeypatch, _site("TaskDescriptions", 2))
    write_section(project, "TaskDescriptions", [[["0", "1", "2", "3"]]])
    columns = unnamed_columns("1.19", project / "sections")
    sampled = [
        value
        for section in columns
        for column in section.columns
        for value in column.sample
    ]
    assert sampled, "nothing to tell the two documents apart"

    public = "\n".join(renderers.unnamed_column_question(columns))
    internal = "\n".join(questions._internal_columns(columns))
    for value in sampled:
        assert f"`{value}`" not in public
        assert f"`{value}`" in internal


def test_one_table_asks_on_one_line(project: Path) -> None:
    # The compaction that makes the document readable end to end: a table with
    # three unnamed columns is one bullet naming all three, not three bullets
    # and a heading. Pinned because the obvious edit -- adding a line per
    # column -- would quietly undo it.
    columns = unnamed_columns("1.19", project / "sections")
    many = next((one for one in columns if len(one.columns) > 1), None)
    assert many is not None

    bullets = [
        line
        for line in renderers.unnamed_column_question(columns)
        if line.startswith("- ")
    ]
    assert len(bullets) == len(columns)
    assert not any(line.startswith("#") for line in bullets)

    mine = next(line for line in bullets if line.startswith(f"- {many.table}"))
    for column in many.columns:
        assert str(column.column) in mine


# ----------------------------------------------------------------------
# entries no route reaches


def randolist_stores(project: Path, *, tables: str = "", indexes: str = "") -> None:
    """Every store that can name a `RANDOlist` entry, as a test wants them.

    All are always written, and the section-index one is written even to clear
    it: the fixture copies the real overrides, which already name several
    `RANDOlist` entries, so a test that does not say otherwise is checking those
    rather than its own rows. And an absent file is not the empty case -- `load`
    treats a missing override as a broken checkout and raises, deliberately,
    which is why the second section's file is written here even though no test
    below has an opinion about it.
    """
    write_toml(project / "overrides/tables/randolist.toml", tables)
    write_toml(project / "overrides/tables/randolisto2.toml", "")
    write_toml(project / "overrides/names/section_indexes/RANDOlist.toml", indexes)
    overrides.forget_everything_read()


def test_an_entry_of_numbers_nothing_reads_is_asked_about_with_its_values(
    project: Path,
) -> None:
    write_section(project, "RANDOlist", [["a", "b"], [3600, 7200, 14400]])
    randolist_stores(project)
    (project / "reports/unknown-indexes.md").write_text("", encoding="utf-8")
    found = finders.unreached_rows("1.19", {"RANDOlist"})
    assert [(e.section, e.index, e.width) for e in found] == [("RANDOlist", 1, 3)]
    rendered = "\n".join(renderers.unreached_row_question(found))
    # The values are the question here, unlike question 2 where the address is.
    # An entry nothing reads cannot be answered from its address alone.
    assert "3600, 7200, 14400" in rendered


def test_an_entry_of_words_is_not_asked_about_because_it_says_what_it_is(
    project: Path,
) -> None:
    # Bounding the question to entries of numbers is what keeps it answerable:
    # unread, unnamed ragged entries number 1,482 and the ones that cannot name
    # themselves 68. An entry full of words is unfinished work here, not a
    # question for the person who wrote the game.
    write_section(project, "RANDOlist", [["Pebble_Cove", "Sedimeadow"]])
    randolist_stores(project)
    (project / "reports/unknown-indexes.md").write_text("", encoding="utf-8")
    assert finders.unreached_rows("1.19", {"RANDOlist"}) == []


def test_an_entry_named_in_the_second_store_is_not_asked_about(project: Path) -> None:
    # `RANDOlist` entry names live in `overrides/tables/randolist.toml`, not in
    # the section-index files. A finder reading only the section-index files
    # asks about 31 entries of this one section that already have an answer,
    # and every one of those wastes the reader's attention on settled ground.
    write_section(project, "RANDOlist", [[1, 2, 3]])
    randolist_stores(
        project,
        tables='[[entry]]\nindex = 0\nname = "cog_lv_req"\nsample = ["1", "2"]\n',
    )
    (project / "reports/unknown-indexes.md").write_text("", encoding="utf-8")
    assert finders.unreached_rows("1.19", {"RANDOlist"}) == []


def test_an_entry_something_reads_is_left_to_the_address_question(
    project: Path,
) -> None:
    # Two questions, not one. An entry the game reads is asked by address and
    # width; this asks only about entries nothing reads, so the same entry must
    # never appear in both.
    write_section(project, "RANDOlist", [[1, 2, 3]])
    randolist_stores(project)
    (project / "reports/unknown-indexes.md").write_text(
        "| `RANDOlist` | 0 | read, but by nothing that carries a name | 4 |\n",
        encoding="utf-8",
    )
    assert finders.unreached_rows("1.19", {"RANDOlist"}) == []


def test_a_number_the_game_spelled_as_text_still_counts_as_a_number(
    project: Path,
) -> None:
    # The extractor yields `.20` and `-1` as strings. Treating those as words
    # would call a ladder of rates self-describing and drop it from the
    # question, which is the one place it could have been answered.
    write_section(project, "RANDOlist", [["1", ".20", "-1"]])
    randolist_stores(project)
    (project / "reports/unknown-indexes.md").write_text("", encoding="utf-8")
    assert [e.index for e in finders.unreached_rows("1.19", {"RANDOlist"})] == [0]


def test_the_unreached_question_uses_no_vocabulary_of_this_project() -> None:
    rows = [finders.UnreachedRow("RANDOlist", 88, [6, 7, 5])]
    assert not renderers.check_vocabulary(
        "\n".join(renderers.unreached_row_question(rows))
    )
