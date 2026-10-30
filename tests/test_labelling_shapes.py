"""A section's shape: measured, offered, read into rows, and written as a build()."""

from __future__ import annotations

import ast
import json
import sys
import types
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.tools.labelling import builds, render
from idleonwikibot.core.tools.labelling.evidence import section_evidence
from idleonwikibot.core.tools.labelling.labels import ColumnLabel, TableLabels, problems
from idleonwikibot.core.tools.labelling.preview import preview
from idleonwikibot.core.tools.labelling.shapes import (
    Shape,
    ShapeError,
    address,
    dimensions,
    fixture,
    presets,
    rows,
)
from idleonwikibot.repos._core.version import Version

#: `Hints` on 1.22, two worlds cut to their first rows: worlds, then `[title, text]`.
HINTS = [
    [
        ["Hint_Intro_传", "Hints_will_tell_you_specific_details!"],
        ["Game_Overview_伪", "Juggle_between_fighting_monsters_for_cash."],
    ],
    [["Talents_伬", "Talents_are_unlocked_at_level_10."]],
]

#: `CauldronP2Wbonuses` on 1.22, whole: four cauldrons of 2-3 bonuses, three columns.
CAULDRON = [
    [["3", ".2", "add"], ["2.5", "100", "decayMulti"], ["70", "100", "decay"]],
    [["400", "100", "decay"], ["1", "0", "add"]],
    [["1", "0", "add"], ["700", "30", "decay"]],
    [["35", "100", "decay"], ["1", ".1", "add"]],
]

#: `gemshopDescLANG` on 1.22 cut down, five levels deep: language, tab, page, slot, `[name, text]`.
GEMSHOP_LANG = [[[[["Blank", "NAME_OF_ITEM"], ["Quest_Book", "Desc"]], [["Blank", "NAME_OF_ITEM"]]]]]


def _hint_labels(shape: Shape | None = None, key: str = "") -> TableLabels:
    return TableLabels(
        name="Hint",
        section="Hints",
        about="One in-game hint.",
        area="misc",
        key=key,
        width=2,
        columns=[
            ColumnLabel(0, name="title", type="DisplayText"),
            ColumnLabel(1, name="text", type="DisplayText"),
        ],
        shape=shape or Shape("nested", ["world", "position"]),
    )


@pytest.fixture
def generated() -> Iterator[list[str]]:
    """Generated modules registered for one test, removed after it."""
    names: list[str] = []
    yield names
    for name in names:
        sys.modules.pop(name, None)


def _load(labels: TableLabels, section: Any, tmp_path: Path, names: list[str]) -> list[Any]:
    """The generated model and repository, run over ``section``: the rows they export."""
    module = render.snake(labels.name)
    model_name = f"idleonwikibot.models.{labels.area}.{module}"
    model = types.ModuleType(model_name)
    sys.modules[model_name] = model
    names.append(model_name)
    exec(compile(render.model_source(labels), model_name, "exec"), model.__dict__)  # noqa: S102
    repo_name = f"idleonwikibot.repos.{labels.area}.{module}_repo"
    repo = types.ModuleType(repo_name)
    sys.modules[repo_name] = repo
    names.append(repo_name)
    exec(compile(render.repository_source(labels), repo_name, "exec"), repo.__dict__)  # noqa: S102
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / f"{labels.section}.json").write_text(json.dumps(section), encoding="utf-8")
    loaded = repo.__dict__[labels.repository].load(Version("1.00", tmp_path))
    return list(loaded.items())


def test_the_dimensions_say_what_each_level_holds() -> None:
    found = [(one.kind, one.count, one.smallest, one.largest) for one in dimensions(HINTS)]
    assert found == [("list", 1, 2, 2), ("list", 2, 1, 2), ("list", 3, 2, 2), ("value", 6, 0, 0)]


def test_a_nested_section_is_offered_as_nested_first() -> None:
    assert presets(HINTS)[0] == Shape("nested", ["level_1", "position"])
    assert presets(CAULDRON)[0].preset == "nested"
    assert presets(GEMSHOP_LANG)[0].levels == ["level_1", "level_2", "level_3", "position"]


def test_a_list_of_packed_strings_is_offered_split() -> None:
    offered = presets(["a|1|x", "b|2|y", "c|3|z"])
    assert offered[0] == Shape("flat", separator="|")
    assert Shape("flat", single=True) in offered


def test_a_flat_list_is_offered_in_groups_that_divide_it() -> None:
    offered = presets(["Copper", "1", "Iron", "2", "Gold", "3"])
    assert Shape("groups", group=2) in offered
    assert Shape("groups", group=3) in offered


def test_a_dict_of_rows_is_offered_keyed_by_name() -> None:
    assert presets({"Copper": ["1", "2"], "Iron": ["3", "4"]}) == [Shape("dict", ["name"])]


def test_nested_rows_carry_their_place_at_every_level() -> None:
    found = rows(HINTS, Shape("nested", ["world", "position"]))
    assert [one.place for one in found] == [(0, 0), (0, 1), (1, 0)]
    assert found[2].cells[0] == "Talents_伬"


def test_a_shape_that_does_not_fit_names_where() -> None:
    with pytest.raises(ShapeError, match=r"Row \[0\]\[0\]\[0\] is a value, not a row"):
        rows(CAULDRON, Shape("nested", ["a", "b", "c"]))


def test_each_preset_reads_its_rows() -> None:
    assert [one.cells for one in rows(["a|1", "b|2"], Shape("flat", separator="|"))] == [
        ["a", "1"],
        ["b", "2"],
    ]
    assert [one.cells for one in rows(["x", 1, "y", 2], Shape("groups", group=2))] == [
        ["x", 1],
        ["y", 2],
    ]
    parallel = rows([["A", "B", "C"], [9], ["1", "2"]], Shape("parallel", columns=[0, 2]))
    assert [one.cells for one in parallel] == [["A", "1"], ["B", "2"]]
    element = rows([["skip"], ["p", "q"]], Shape("flat", element=1, single=True))
    assert [one.cells for one in element] == [["p"], ["q"]]


def test_a_column_is_addressed_where_the_game_reads_it() -> None:
    assert address(Shape("nested", ["world", "position"]), 1) == ["*", "*", "1"]
    assert address(Shape("flat", element=3), 0) == ["3", "*", "0"]
    assert address(Shape("parallel", columns=[4, 7]), 1) == ["7", "*"]
    assert address(Shape("groups", group=2), 0) is None


def test_a_nested_column_lists_the_handlers_reading_it() -> None:
    reads = {"Hints[*][*][1]": ["HintPanel"], "Hints[*][*][*]": ["Anything"], "Hints[2]": ["X"]}
    shape = Shape("nested", ["world", "position"])
    found = section_evidence("Hints", [one.cells for one in rows(HINTS, shape)], {}, frozenset(), reads, shape)
    assert found.columns[1].readers == ["HintPanel"]
    assert found.columns[0].readers == []
    assert found.computed_readers == ["Anything"]


def test_hints_save_as_one_row_per_hint_keyed_world_position(
    tmp_path: Path, generated: list[str]
) -> None:
    labels = _hint_labels()
    assert problems(labels) == []
    loaded = _load(labels, HINTS, tmp_path, generated)
    assert [key for key, _ in loaded] == ["0:0", "0:1", "1:0"]
    row = dict(loaded)["1:0"]
    assert (row.world, row.position, row.title.raw) == (1, 0, "Talents_伬")


def test_the_preview_keys_nested_rows_as_the_repository_does() -> None:
    labels = _hint_labels()
    shown = preview(labels, render.model_source(labels), rows(HINTS, labels.shape))
    assert list(json.loads(shown.json)) == ["0:0", "0:1", "1:0"]
    assert shown.table[1]["key"] == "0:1"


def test_a_section_three_levels_deep_saves_keyed_by_every_level(
    tmp_path: Path, generated: list[str]
) -> None:
    labels = TableLabels(
        name="CauldronP2WBonus",
        section="CauldronP2Wbonuses",
        about="One pay-to-win bonus of one cauldron.",
        width=3,
        columns=[
            ColumnLabel(0, name="x1", type="Numeric"),
            ColumnLabel(1, name="x2", type="Numeric"),
            ColumnLabel(2, name="formula", type="str"),
        ],
        shape=Shape("nested", ["cauldron", "position"]),
    )
    loaded = dict(_load(labels, CAULDRON, tmp_path, generated))
    assert len(loaded) == 9
    assert loaded["0:1"].formula == "decayMulti"
    assert loaded["3:1"].x2 == 0.1


def test_a_section_five_levels_deep_saves_keyed_by_every_level(
    tmp_path: Path, generated: list[str]
) -> None:
    labels = TableLabels(
        name="GemShopText",
        section="gemshopDescLANG",
        about="One gem-shop slot's name and text in one language.",
        width=2,
        columns=[ColumnLabel(0, name="title", type="str"), ColumnLabel(1, name="text", type="str")],
        shape=Shape("nested", ["language", "tab", "page", "slot"]),
    )
    loaded = dict(_load(labels, GEMSHOP_LANG, tmp_path, generated))
    assert list(loaded) == ["0:0:0:0", "0:0:0:1", "0:0:1:0"]
    assert loaded["0:0:0:1"].title == "Quest_Book"


@pytest.mark.parametrize(
    ("shape", "section", "keys"),
    [
        (Shape("flat", separator="|"), ["a|1", "b|2"], ["0", "1"]),
        (Shape("flat", element=1), [["skip"], [["a", "1"], ["b", "2"]]], ["0", "1"]),
        (Shape("dict", ["code"]), {"Copper": ["a", "1"], "Iron": ["b", "2"]}, ["Copper", "Iron"]),
        (Shape("groups", group=2), ["a", "1", "b", "2"], ["0", "1"]),
        (Shape("parallel", columns=[2, 0]), [["1", "2"], [0], ["a", "b"]], ["0", "1"]),
    ],
)
def test_every_preset_generates_a_build_that_reads_what_the_screen_showed(
    tmp_path: Path, generated: list[str], shape: Shape, section: Any, keys: list[str]
) -> None:
    labels = TableLabels(
        name="Pair",
        section="Pairs",
        about="One pair.",
        width=2,
        columns=[ColumnLabel(0, name="label", type="str"), ColumnLabel(1, name="amount", type="Count")],
        shape=shape,
    )
    assert problems(labels) == []
    loaded = _load(labels, section, tmp_path, generated)
    assert [key for key, _ in loaded] == keys
    shown = [[row.label, row.amount] for _, row in loaded]
    assert shown == [[cells[0], int(cells[1])] for cells in (one.cells for one in rows(section, shape))]


@pytest.mark.parametrize(
    "shape",
    [
        Shape("nested", ["world", "position"]),
        Shape("flat", element=2, separator=","),
        Shape("dict", ["name"]),
        Shape("groups", group=4),
        Shape("parallel", columns=[3, 1]),
    ],
)
def test_reopening_finds_the_shape_a_build_was_generated_from(shape: Shape) -> None:
    labels = _hint_labels(shape)
    source = render.repository_source(labels)
    module = ast.parse(source)
    method = next((node for node in ast.walk(module) if isinstance(node, ast.FunctionDef)), None)
    found = builds.recover(module, method, _hint_labels(Shape()))
    assert found is not None
    assert (found.shape, found.key) == (shape, "")


def test_a_hand_edited_build_is_not_taken_for_a_generated_one() -> None:
    written = render.repository_source(_hint_labels())
    source = written.replace('f"{group.position}:{index}"', 'f"{group.position}-{index}"')
    assert source != written
    module = ast.parse(source)
    method = next(node for node in ast.walk(module) if isinstance(node, ast.FunctionDef))
    assert builds.recover(module, method, _hint_labels(Shape())) is None


def test_the_generated_test_holds_only_the_first_row_where_it_sits() -> None:
    assert fixture(HINTS, Shape("nested", ["world", "position"])) == [[HINTS[0][0]]]
    assert fixture([["skip"], ["a|1"]], Shape("flat", element=1, separator="|")) == [[], ["a|1"]]
    text = render.test_source(_hint_labels(), HINTS)
    assert "    assert row.world == 0" in text
    assert '    assert row.title.raw == "Hint_Intro_传"' in text


def test_a_level_may_not_take_a_name_the_build_uses() -> None:
    labels = _hint_labels(Shape("nested", ["raw", "title"]))
    assert problems(labels) == [
        "Level 'raw' is a name the model or its build() already uses",
        "Column 0: 'title' names two columns",
    ]
