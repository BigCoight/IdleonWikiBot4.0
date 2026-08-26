"""Generating the developer question list, and keeping it free of this project's
own vocabulary -- the one rule the document exists to enforce."""

from __future__ import annotations

import json
import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

from idleonwikibot.logic.rules import RuleRecord
from idleonwikibot.repos.overrides import OVERRIDES_DIR, load, save_verdicts
from idleonwikibot.tools import questions


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    """An isolated project tree: overrides, a version's sections, and its docs."""
    fake_overrides = tmp_path / "overrides"
    fake_overrides.mkdir()
    for name in ("section_indexes", "save_containers"):
        shutil.copy(OVERRIDES_DIR / f"{name}.toml", fake_overrides / f"{name}.toml")
    monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake_overrides)
    # Three roots, not one: `generated/` is a sibling of the documents, not a
    # child of them, so pointing the tool at a fixture tree has to say both.
    monkeypatch.setattr(questions, "ROOT", tmp_path)
    monkeypatch.setattr(questions, "SECTIONS", tmp_path / "sections")
    monkeypatch.setattr(questions, "EXPORTED", tmp_path / "exported")
    load.cache_clear()
    save_verdicts.cache_clear()
    (tmp_path / "docs").mkdir()
    (tmp_path / "sections/1.19").mkdir(parents=True)
    yield tmp_path
    load.cache_clear()
    save_verdicts.cache_clear()


def write_toml(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def write_section(project: Path, name: str, rows: object, version: str = "1.19") -> None:
    (project / f"sections/{version}/{name}.json").write_text(
        json.dumps(rows), encoding="utf-8"
    )


# ----------------------------------------------------------------------
# save slots


def test_a_container_with_no_matching_section_is_unshipped(project: Path) -> None:
    rules = {"Fn.Rule": RuleRecord(formula="save.NONdummies[8] + save.NONdummies[9]")}
    containers = questions.save_containers(rules, "1.19")
    assert containers["NONdummies"].shipped is False
    assert set(containers["NONdummies"].slots) == {8, 9}


def test_a_container_sharing_a_section_name_is_flagged_shipped(project: Path) -> None:
    write_section(project, "Research", [["a"], ["b"], ["c"]])
    rules = {"Fn.Rule": RuleRecord(formula="1 + save.Research[1]")}
    containers = questions.save_containers(rules, "1.19")
    research = containers["Research"]
    assert research.shipped is True
    assert research.shipped_rows == 3
    assert research.inside_shipped == 1


def test_a_bare_index_with_no_save_prefix_is_not_counted(project: Path) -> None:
    # `CustomLists.Research[1]` is a shipped-table read, an entirely different
    # thing from `save.Research[1]` -- the player's own slot 1. Conflating the
    # two is the exact bug the `save.` prefix exists to prevent.
    rules = {"Fn.Rule": RuleRecord(formula="Research[1] + save.Research[2]")}
    containers = questions.save_containers(rules, "1.19")
    assert set(containers["Research"].slots) == {2}


def test_site_counts_add_up_across_rules(project: Path) -> None:
    rules = {
        "Fn.A": RuleRecord(formula="save.Holes[0] + save.Holes[0]"),
        "Fn.B": RuleRecord(formula="save.Holes[1]"),
    }
    containers = questions.save_containers(rules, "1.19")
    assert containers["Holes"].sites == 3


def test_span_compacts_consecutive_runs() -> None:
    from collections import Counter

    assert questions._span(Counter({0: 1, 1: 1, 2: 1, 5: 1})) == "0-2, 5"


def test_span_falls_back_to_a_count_when_the_range_is_too_scattered() -> None:
    from collections import Counter

    scattered = Counter(dict.fromkeys(range(0, 400, 4), 1))
    result = questions._span(scattered)
    assert result.endswith(f"between 0 and {max(scattered)}")


def test_an_answered_container_is_dropped_from_the_public_document(
    project: Path,
) -> None:
    write_toml(
        project / "overrides/save_containers.toml",
        '[[container]]\nname = "DNSM"\nverdict = "cache"\n'
        'evidence = "developer: a scratch cache"\n',
    )
    load.cache_clear()
    save_verdicts.cache_clear()
    from collections import Counter

    container = questions.SaveContainer("DNSM")
    container.slots = Counter({1: 5})
    text = questions.render_public({"DNSM": container}, [], "1.19")
    assert "DNSM" not in text


# ----------------------------------------------------------------------
# ragged indices


def test_a_ragged_index_shows_its_row_and_width(project: Path) -> None:
    write_section(
        project,
        "Spelunky",
        [["x"] * 15] * 6
        + [["Hustle", "Rizz", "Joy", "Courage", "Mindful", "Savvy"]]
        + [["y"]] * 30,
    )
    (project / "docs/unknown-indexes.md").write_text(
        "| `Spelunky` | 6 | read, but by nothing that carries a name | 3 |\n",
        encoding="utf-8",
    )
    found = questions.ragged_indexes("1.19")
    assert len(found) == 1
    assert found[0].section == "Spelunky"
    assert found[0].index == 6
    assert found[0].width == 6
    assert found[0].row == ["Hustle", "Rizz", "Joy", "Courage", "Mindful", "Savvy"]


def test_an_index_already_bound_is_dropped_even_if_the_report_is_stale(
    project: Path,
) -> None:
    # `docs/unknown-indexes.md` is only regenerated with the 3.0 fork and the
    # bundle to hand, so a name added to `section_indexes.toml` since the last
    # regeneration must still take effect -- the report is not the source of
    # truth, the override is.
    write_section(project, "HolesInfo", [["a"]] * 60)
    write_toml(
        project / "overrides/section_indexes.toml",
        '[[entry]]\nsection = "HolesInfo"\nindex = 54\nname = "JarBonuses"\n'
        'evidence = "wiki"\n',
    )
    load.cache_clear()
    (project / "docs/unknown-indexes.md").write_text(
        "| `HolesInfo` | 54 | read, but by nothing that carries a name | 2 |\n",
        encoding="utf-8",
    )
    assert questions.ragged_indexes("1.19") == []


def test_a_same_width_named_neighbour_is_proposed(project: Path) -> None:
    write_section(
        project,
        "Spelunky",
        [["a"] * 6, ["b"] * 6, ["c"] * 6],
    )
    write_toml(
        project / "overrides/section_indexes.toml",
        '[[entry]]\nsection = "Spelunky"\nindex = 0\nname = "PlayerSelectSlots"\n'
        'evidence = "rule"\n',
    )
    load.cache_clear()
    (project / "docs/unknown-indexes.md").write_text(
        "| `Spelunky` | 1 | read, but by nothing that carries a name | 1 |\n",
        encoding="utf-8",
    )
    found = questions.ragged_indexes("1.19")
    assert found[0].matching_neighbour == (0, "PlayerSelectSlots", 6)


def test_a_missing_row_is_reported_rather_than_crashing(project: Path) -> None:
    write_section(project, "WeeklySHOP", [["a"]])
    (project / "docs/unknown-indexes.md").write_text(
        "| `WeeklySHOP` | 9 | read, but by nothing that carries a name | 1 |\n",
        encoding="utf-8",
    )
    found = questions.ragged_indexes("1.19")
    assert found[0].row is None
    assert found[0].width is None


# ----------------------------------------------------------------------
# vocabulary


@pytest.mark.parametrize(
    "text",
    [
        "This blocks BubbaGiftRepo from being ported.",
        "See docs/still-to-port.md for details.",
        "Recorded in overrides/section_indexes.toml.",
        "We prefix them all save. for clarity.",
        "Our proposal loop reviews twenty a round.",
        "Fixed by decision 65 of this project.",
        "Task 03 gathered the diffs.",
    ],
)
def test_project_vocabulary_is_caught(text: str) -> None:
    assert questions.check_vocabulary(text)


def test_the_game_own_vocabulary_is_not_flagged() -> None:
    text = (
        "`Spelunky[36]` holds `Hustle, Rizz, Joy` -- Charisma trait names? "
        "`HolesInfo[54]` is read 3 times."
    )
    assert questions.check_vocabulary(text) == []


def test_render_public_never_contains_project_vocabulary(project: Path) -> None:
    write_section(project, "Spelunky", [["a"] * 6, ["b"] * 6])
    (project / "docs/unknown-indexes.md").write_text(
        "| `Spelunky` | 1 | read, but by nothing that carries a name | 1 |\n",
        encoding="utf-8",
    )
    containers = questions.save_containers(
        {"Fn.A": RuleRecord(formula="save.Foo[3]")}, "1.19"
    )
    ragged = questions.ragged_indexes("1.19")
    text = questions.render_public(containers, ragged, "1.19")
    assert questions.check_vocabulary(text) == []


# ----------------------------------------------------------------------
# the port tracker, for the internal document


def test_port_sections_reads_repository_names_by_section(project: Path) -> None:
    (project / "docs/still-to-port.md").write_text(
        "### Indexed into a ragged section\n\n"
        "| Repository | Area | Section | Reason |\n"
        "| --- | --- | --- | --- |\n"
        "| `HoleJarRepo` | world5/hole | `HolesInfo` | ragged widths; `[52]` "
        "**unverified** |\n",
        encoding="utf-8",
    )
    found = questions.port_sections(project / "docs/still-to-port.md")
    assert found == {"HolesInfo": ["HoleJarRepo"]}
