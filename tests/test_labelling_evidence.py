"""What a section says about its columns, what labels may be saved, and what they render."""

from __future__ import annotations

import ast
import json
from dataclasses import replace
from pathlib import Path

from idleonwikibot.core.logic.handlers import HANDLERS_FILE
from idleonwikibot.core.tools.labelling import render
from idleonwikibot.core.tools.labelling.builds import recover
from idleonwikibot.core.tools.labelling.evidence import (
    column_readers,
    links,
    section_evidence,
    suggest,
)
from idleonwikibot.core.tools.labelling.labels import (
    ColumnLabel,
    NeverShownLabel,
    TableLabels,
    problems,
)
from idleonwikibot.core.tools.labelling.preview import compiled_model, preview
from idleonwikibot.core.tools.labelling.shapes import Shape, rows

#: `EvolvingBundles` on 1.22, its first five rows.
BUNDLES = [
    ["52", "2500", "800", "7", "bin_a", "JELLY_JOY_PACK:"],
    ["53", "3400", "1350", "13", "bin_b", "KOISOME_PACK:"],
    ["54", "4200", "2100", "20", "bin_c", "NEONSCALE_PACK"],
    ["55", "5500", "3100", "30", "bin_d", "PIRATE_PACK"],
    ["0", "2500", "1000", "10", "bin_n", "KING_DOOT_PACK"],
]


def test_a_suggestion_carries_its_evidence() -> None:
    assert suggest(["7", "13", "20"]).type == "Count"
    assert suggest(["7", "13", "20"]).evidence == "all 3 values are whole numbers, 7 to 20"
    assert suggest(["0", "1", "1"]).type == "Flag"
    assert suggest(["0.5", "2"]).type == "Numeric"
    assert suggest(["JELLY_JOY_PACK:", "PIRATE_PACK"]).type == "DisplayText"
    assert suggest(["bin_a", "bin_b"]).type == "str"


def test_a_column_whose_values_settle_nothing_suggests_no_type() -> None:
    # A column of one value looks like a flag or a count; and a column of
    # numbers with a word in it is the crafting level that once recorded -1 for
    # 82 items. Both say why and name no type.
    assert suggest(["1", "1", "1"]).type == ""
    mixed = suggest(["5", "10", "DUNGEON"])
    assert mixed.type == ""
    assert "'DUNGEON'" in mixed.evidence


def test_a_link_to_a_number_keyed_repository_is_listed_and_never_suggested() -> None:
    keys = {"TalentRepo": frozenset(map(str, range(600))), "ItemRepo": frozenset({"Copper"})}
    hints = links(["52", "53", "0"], keys, named=frozenset({"ItemRepo"}))
    assert [(one.repository, one.suggested) for one in hints] == [("TalentRepo", False)]
    named = links(["Copper", "Copper"], keys, named=frozenset({"ItemRepo"}))
    assert [(one.repository, one.share, one.suggested) for one in named] == [("ItemRepo", 1.0, True)]


def test_a_column_lists_the_handlers_that_read_it(tmp_path: Path) -> None:
    logic = tmp_path / "1.22" / "logic"
    logic.mkdir(parents=True)
    handlers = {
        "ActorEvents_741._event_7": {
            "formula": "", "calls": [], "state": [], "params": [],
            "tables": ["EvolvingBundles[*][5]", "EvolvingBundles[*][3]"],
        },
        "SceneEvents_10.init": {
            "formula": "", "calls": [], "state": [], "params": [],
            "tables": ["EvolvingBundles"],
        },
    }
    (logic / HANDLERS_FILE).write_text(json.dumps(handlers), encoding="utf-8")

    readers = column_readers("1.22", tmp_path)
    found = section_evidence("EvolvingBundles", BUNDLES, {}, frozenset(), readers)

    assert found.readers_known
    assert found.columns[5].readers == ["ActorEvents_741._event_7"]
    assert found.columns[4].readers == []


def test_without_a_handler_record_the_readers_are_unknown_not_empty(tmp_path: Path) -> None:
    assert column_readers("1.22", tmp_path) is None
    assert not section_evidence("EvolvingBundles", BUNDLES, {}, frozenset(), None).readers_known


def _labels() -> TableLabels:
    return TableLabels(
        name="GemShopEvolvingBundle",
        section="EvolvingBundles",
        about="One evolving bundle.",
        key="code",
        width=6,
        columns=[
            ColumnLabel(0, name="shop_item", type="Count", comment="placed in a shop slot", asked=True),
            ColumnLabel(1, exported=False),
            ColumnLabel(2, exported=False),
            ColumnLabel(3, name="price_dollars", type="Count", comment="drawn as $ + (n - 1)"),
            ColumnLabel(4, name="code", type="str", comment="key of BundlesReceived"),
            ColumnLabel(5, name="name", type="DisplayText", comment="drawn on the panel"),
        ],
    )


def test_every_column_is_decided_before_a_save() -> None:
    labels = _labels()
    labels.columns[1] = ColumnLabel(1)
    labels.columns[3].type = ""
    assert problems(labels) == [
        "Column 1 is undecided: name it, or mark it not exported",
        "Column 3: pick a type (DisplayText, str, Count, Numeric, Flag)",
    ]


def test_a_column_saves_without_a_note() -> None:
    # The note is optional: a column is decided by its name and type.
    labels = _labels()
    labels.columns[3].comment = ""
    assert problems(labels) == []
    assert "#:" not in render.model_source(labels).split("price_dollars")[0].split("shop_item")[1]


def test_an_item_link_needs_its_route() -> None:
    labels = _labels()
    labels.columns[4].refers = "SpecificItemRepo"
    assert problems(labels) == ["A column names items: choose the repository's item route verdict"]


def test_the_rendered_repository_has_the_shape_reopening_recognises() -> None:
    labels = _labels()
    tree = ast.parse(render.repository_source(labels))
    assert not any(isinstance(node, ast.FunctionDef) for node in ast.walk(tree))
    found = recover(tree, None, replace(labels, key=""))
    assert found is not None
    assert found.key == "code"


def test_the_rendered_model_reads_rows_as_labelled() -> None:
    labels = _labels()
    model = compiled_model(render.model_source(labels), labels.name)
    row = model.from_row(BUNDLES[0])
    assert row.model_dump(by_alias=True) == {
        "shopItem": 52,
        "priceDollars": 7,
        "code": "bin_a",
        "name": "JELLY JOY PACK:",
    }
    assert "shop_item: Count = column(0, asked=True)" in render.model_source(labels)


def test_the_rendered_test_asserts_values_written_from_the_row() -> None:
    text = render.test_source(_labels(), BUNDLES)
    assert "    assert row.shop_item == 52" in text
    assert '    assert row.name.raw == "JELLY_JOY_PACK:"' in text
    assert all(len(line) <= render.WIDTH or "noqa" in line for line in text.splitlines())


def test_the_preview_keys_rows_and_leaves_out_the_never_shown() -> None:
    labels = _labels()
    labels.never_shown = [NeverShownLabel("code", "bin_n", "no shop slot reaches it")]
    shown = preview(labels, render.model_source(labels), rows(BUNDLES, Shape()))
    assert (shown.rows, shown.left_out, shown.problems) == (4, 1, [])
    assert list(json.loads(shown.json)) == ["bin_a", "bin_b", "bin_c", "bin_d"]
    assert "export interface GemShopEvolvingBundleModel" in shown.typescript
