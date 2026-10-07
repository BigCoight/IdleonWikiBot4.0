"""The capture view: from a click on the code to a saved declaration."""

from __future__ import annotations

import ast
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import Fact, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.facts.shapes.offer import Where, body_tree, hole_offers, offers, snake
from idleonwikibot.facts.shapes.writer import Capture, SaveRefused, write, written_test
from idleonwikibot.facts.world1.anvil_points import ANVIL_POINT_COSTS
from idleonwikibot.facts.world3.tiny_cog_roll import TINY_COG_ROLL

#: A small bundle: a function with a roll in it.
SOURCE = (
    'function daily(){var i;i=Math.floor(Math.min(2,c.randomFloat()'
    '+m._customBlock_ResearchStuff("Grid_Bonus",69,0)/100)),'
    'a.engine.gameAttributes.h.Cog="CogSm"+i}'
)


def tree_of(source: str) -> tuple[bytes, Any, Canon]:
    raw = source.encode()
    parsed = parse(raw)
    return raw, parsed, body_tree(parsed.root_node, raw)


def node(tree: Canon, kind: str, label: str) -> Canon:
    return next(one for one in tree.walk() if one.kind == kind and one.label == label)


def test_a_string_names_the_number_beside_it() -> None:
    assert snake("Grid_Bonus") == "grid_bonus"
    assert snake("TinyCogsPerDay") == "tiny_cogs_per_day"
    _raw, _parsed, tree = tree_of(SOURCE)
    holes = {one.code: one for one in hole_offers([node(tree, "call", "floor")])}
    # 69 is given "Grid_Bonus" by the call it sits in; 0 is an argument and
    # stays written; 2 is a whole number, offered as a range around it.
    assert holes["69"].name == "grid_bonus" and holes["69"].hole
    assert not holes["0"].hole
    assert holes["2"].type == "Int"


def test_an_offer_reads_its_holes_on_the_build_loaded() -> None:
    raw, parsed, tree = tree_of(SOURCE)
    where = Where(parsed.root_node, parsed.root_node)
    pieces = offers([node(tree, "call", "floor")], tree, where, raw)[0]
    assert pieces.refused is None
    assert pieces.anchor == "Grid_Bonus"
    assert pieces.record == {"value": 2, "grid_bonus": 69, "value_2": 100}


def load_declaration(path: Path, name: str) -> Fact[Any]:
    """Import a written declaration by its path, as the registry would find it."""
    spec = importlib.util.spec_from_file_location(f"captured_{name}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    fact = getattr(module, name.upper())
    assert isinstance(fact, Fact)
    return fact


def checkout(tmp_path: Path) -> Path:
    (tmp_path / "idleonwikibot" / "facts" / "world3").mkdir(parents=True)
    (tmp_path / "idleonwikibot" / "facts" / "world3" / "__init__.py").write_text("", encoding="utf-8")
    (tmp_path / "tests").mkdir()
    return tmp_path


def capture_of(offer: Any, name: str, branch: tuple[str, str] | None = None) -> Capture:
    return Capture(
        name=name, system="world3", about="a captured roll", kind=offer.kind, anchor=offer.anchor,
        pieces=offer.pieces, holes=offer.holes, record=offer.record, matched=offer.matched, branch=branch,
    )


def test_a_save_writes_a_declaration_that_reads_its_own_test(tmp_path: Path) -> None:
    raw, parsed, tree = tree_of(SOURCE)
    offer = offers([node(tree, "call", "floor")], tree, Where(parsed.root_node, parsed.root_node), raw)[0]
    capture = capture_of(offer, "captured_roll")
    declaration, test = write(capture, checkout(tmp_path), taken=set())
    fact = load_declaration(declaration, "captured_roll")
    # The test's own bundle is the matched code alone: the declaration reads it.
    bundle = ast.literal_eval(next(
        one.value for one in ast.parse(test.read_text(encoding="utf-8")).body
        if isinstance(one, ast.Assign) and getattr(one.targets[0], "id", "") == "SOURCE"
    ))
    records, refused = read_facts(parse(bundle.encode()), bundle.encode(), (fact,))
    assert refused == {}
    assert records["captured_roll"] == offer.record


def test_a_save_refuses_a_taken_name_and_writes_nothing(tmp_path: Path) -> None:
    raw, parsed, tree = tree_of(SOURCE)
    offer = offers([node(tree, "call", "floor")], tree, Where(parsed.root_node, parsed.root_node), raw)[0]
    root = checkout(tmp_path)
    with pytest.raises(SaveRefused, match="already named"):
        write(capture_of(offer, "tiny_cog_roll"), root, taken={"tiny_cog_roll"})
    assert not list((root / "tests").iterdir())


def test_the_written_test_is_python() -> None:
    raw, parsed, tree = tree_of(SOURCE)
    offer = offers([node(tree, "call", "floor")], tree, Where(parsed.root_node, parsed.root_node), raw)[0]
    ast.parse(written_test(capture_of(offer, "captured_roll")))


@pytest.fixture(scope="module")
def build_1_22() -> Archive:
    archive = Archive()
    try:
        archive.read_bundle(archive.by_label("1.22").entry.sha256)
    except (KeyError, MissingArtefact) as error:
        pytest.skip(f"1.22's bundle is not archived here: {error}")
    return archive


@pytest.mark.archive
def test_the_tiny_cog_roll_is_captured_from_three_clicks(build_1_22: Archive, tmp_path: Path) -> None:
    from idleonwikibot.core.app import capture_view

    query = {"version": "1.22", "handler": "Design_23_23_EveryScene._event_Every1sec"}
    page = capture_view.page_context(build_1_22, query)
    source = capture_view.loaded(build_1_22, "1.22").source

    def clicked(kind: str, starts: bytes, holds: bytes) -> list[int]:
        found = [
            one for one in page["nodes"]
            if one["kind"] == kind and source[one["start"] : one["end"]].startswith(starts)
            and holds in source[one["start"] : one["end"]]
        ]
        smallest = min(found, key=lambda one: one["end"] - one["start"])
        return [smallest["start"], smallest["end"]]

    pieces = [
        clicked("call", b"Math.floor(Math.min(2", b"RoG_BonusQTY"),
        clicked("for", b"for(", b".5>c.randomFloat()"),
        clicked("binary", b'"CogSm"+h.string', b"Number2Letter"),
    ]
    first = capture_view.offer_payload(build_1_22, {"query": query, "pieces": pieces})
    holes = first["offers"][0]["holes"]
    for hole in holes:
        # The divisor of a percentage is not a value of the roll.
        hole["hole"] = hole["hole"] and hole["code"] != "100"
    payload = {"query": query, "pieces": pieces, "chosen": {"holes": holes, "anchor": "CogSm"}}
    offered = capture_view.offer_payload(build_1_22, payload)["offers"][0]
    expected = TINY_COG_ROLL.read(parse(source).root_node, source)
    read = offered["record"]
    # The same values as the declared fact; its `kinds` is the last kind's
    # index plus one, which its record function adds.
    assert sorted(read.values()) == sorted([*(v for k, v in expected.items() if k != "kinds"), expected["kinds"] - 1])

    saved = capture_view.save_payload(
        build_1_22, {**payload, "kind": "pieces", "name": "captured_tiny_cog_roll", "system": "world3"},
        checkout(tmp_path),
    )
    assert saved["refused"] is None
    fact = load_declaration(tmp_path / saved["saved"][0], "captured_tiny_cog_roll")
    records, refused = read_facts(parse(source), source, (fact,))
    assert refused == {} and records["captured_tiny_cog_roll"] == read


@pytest.mark.archive
def test_the_anvil_chain_is_captured_from_one_click(build_1_22: Archive, tmp_path: Path) -> None:
    from idleonwikibot.core.app import capture_view

    query = {"version": "1.22", "rule": "RunCodeOfType.Costs2TypeAnvilPA"}
    page = capture_view.page_context(build_1_22, query)
    whole = page["nodes"][-1]
    payload = {"query": query, "pieces": [[whole["start"], whole["end"]]]}
    chain = next(one for one in capture_view.offer_payload(build_1_22, payload)["offers"] if one["kind"] == "chain")
    source = capture_view.loaded(build_1_22, "1.22").source
    records, _refused = read_facts(parse(source), source, (ANVIL_POINT_COSTS,))
    assert json.dumps(chain["record"]) == json.dumps(records["anvil_point_costs"])

    saved = capture_view.save_payload(
        build_1_22, {**payload, "kind": "chain", "name": "captured_anvil_chain", "system": "world3"},
        checkout(tmp_path),
    )
    assert saved["refused"] is None
    fact = load_declaration(tmp_path / saved["saved"][0], "captured_anvil_chain")
    again, refused = read_facts(parse(source), source, (fact,))
    assert refused == {}
    assert json.dumps(again["captured_anvil_chain"]) == json.dumps(records["anvil_point_costs"])
