"""The capture view: from a click on the code to a saved declaration."""

from __future__ import annotations

import ast
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Chance, Int
from idleonwikibot.facts.shapes.offer import Where, body_tree, hole_offers, offers, snake
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.writer import Capture, SaveRefused, write, written_test
from idleonwikibot.facts.world1.anvil_points import ANVIL_POINT_COSTS
from idleonwikibot.facts.world3.tiny_cog_roll import _record
from idleonwikibot.models.world_3.construction.tiny_cog_roll import TinyCogRoll
from idleonwikibot.repos._core.places import Place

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


#: The roll as 1.22 wrote it, which the archived 1.22 bundle holds: the declared
#: fact reads the loop's limit as an expression since 1.23.
TINY_COG_ROLL_122 = Fact(
    name="tiny_cog_roll",
    at=WHOLE_FILE,
    about="how a new Tiny Cog's tier and kind are rolled",
    read=Pieces(
        anchor=Literal("CogSm"),
        pieces=(
            "floor(min($startCap, random.randomFloat() + (ResearchStuff(\"Grid_Bonus\", $gridBonus, 0)"
            " + JellyOperation(\"RoG_BonusQTY\", $jellyBonus, 0)) / 100))",
            "for ($_; $climbs > $_ && $climbChance > random.randomFloat(); $_)"
            " DummyNumber2 = round(DummyNumber2 + 1)",
            "\"CogSm\" + Number2Letter[random.randomInt(0, $lastKind)] + max(0, min($tierCap, $_))",
        ),
        holes={
            "startCap": Int(1, 9), "gridBonus": Int(0, 999), "jellyBonus": Int(0, 999), "climbs": Int(1, 20),
            "climbChance": Chance(), "lastKind": Int(0, 25), "tierCap": Int(1, 20),
        },
        record=_record,
    ),
    gives=TinyCogRoll,
    publish=OneRow("tiny_cogs", place=Place("Construction")),
)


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
    expected = TINY_COG_ROLL_122.read(parse(source).root_node, source)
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


#: A dispatch function with one rule, and a function that is a rule whole.
RULES = (
    'q._customBlock_Tower2Stats=function(e,t){if("BaseTowerCost"==e)return 0==t?2:1==t?4:2==t?7:3==t?13:1;'
    'if("Other"==e)return 5};'
    'q._customBlock_Dungon=function(e){return 3*e+"Mark"};'
)


def loaded_rules() -> Any:
    from idleonwikibot.core.app.capture_view import Loaded

    raw = RULES.encode()
    parsed = parse(raw)
    return Loaded("t", raw, parsed)


def test_a_rule_named_after_its_function_is_the_function_whole() -> None:
    from idleonwikibot.core.app import capture_view

    load = loaded_rules()
    whole = capture_view.rule_body(load, "Dungon.Dungon")
    assert (whole.branch, whole.block) == (None, "Dungon")
    assert load.source[whole.node.start_byte : whole.node.end_byte].startswith(b"{return 3*e")
    branch = capture_view.rule_body(load, "Tower2Stats.BaseTowerCost")
    assert (branch.branch, branch.block) == (("Tower2Stats", "BaseTowerCost"), None)
    with pytest.raises(KeyError):
        capture_view.rule_body(load, "Tower2Stats.Missing")


def test_a_function_is_named_for_what_the_bundle_assigns_it_to() -> None:
    from idleonwikibot.core.app import capture_view

    load = loaded_rules()
    found = capture_view.found_bodies(load, "BaseTowerCost")
    assert [capture_view.function_name(load, one) for one in found] == ["_customBlock_Tower2Stats"]


def keyed_offer_of(rule: str, key: str, tmp_path: Path) -> tuple[Any, Any]:
    from idleonwikibot.core.app import capture_view

    load = loaded_rules()
    body = capture_view.rule_body(load, rule)
    tree = body_tree(body.node, load.source)
    where = Where(load.tree.root_node, body.node, body.branch, body.block)
    found = offers([tree], tree, where, load.source)
    return found, body


def test_an_equality_chain_is_offered_as_its_keys_on_the_rules_own_branch(tmp_path: Path) -> None:
    found, body = keyed_offer_of("Tower2Stats.BaseTowerCost", "", tmp_path)
    by_kind = {one.kind: one for one in found}
    assert by_kind["keyed"].anchor is None
    assert by_kind["keyed"].record == {
        "reads": "t", "keys": {"0": 2, "1": 4, "2": 7, "3": 13}, "otherwise": 1,
    }
    # A rule is read on its own branch: no anchor sends the read over the bundle.
    assert by_kind["pieces"].anchor is None


def test_a_capture_from_a_rule_is_declared_on_its_branch_and_read_there(tmp_path: Path) -> None:
    found, body = keyed_offer_of("Tower2Stats.BaseTowerCost", "", tmp_path)
    for kind in ("pieces", "keyed"):
        offer = next(one for one in found if one.kind == kind)
        capture = Capture(
            name=f"tower_{kind}", system="world3", about="tower costs", kind=kind, anchor=offer.anchor,
            pieces=offer.pieces, holes=offer.holes, record=offer.record, matched=offer.matched,
            branch=body.branch,
        )
        declaration, test = write(capture, checkout(tmp_path / kind), taken=set())
        assert 'at=Branch("Tower2Stats", "BaseTowerCost")' in declaration.read_text(encoding="utf-8")
        fact = load_declaration(declaration, f"tower_{kind}")
        bundle = ast.literal_eval(next(
            one.value for one in ast.parse(test.read_text(encoding="utf-8")).body
            if isinstance(one, ast.Assign) and getattr(one.targets[0], "id", "") == "SOURCE"
        ))
        records, refused = read_facts(parse(bundle.encode()), bundle.encode(), (fact,))
        assert refused == {} and records[f"tower_{kind}"] == offer.record


def test_a_capture_from_a_whole_function_is_declared_on_the_function(tmp_path: Path) -> None:
    found, body = keyed_offer_of("Dungon.Dungon", "", tmp_path)
    offer = found[0]
    assert offer.kind == "pieces" and offer.anchor is None and offer.refused is None
    capture = Capture(
        name="dungon_mark", system="world3", about="the mark", kind="pieces", anchor=None,
        pieces=offer.pieces, holes=offer.holes, record=offer.record, matched=offer.matched, block=body.block,
    )
    declaration, test = write(capture, checkout(tmp_path), taken=set())
    assert 'at=Block("Dungon")' in declaration.read_text(encoding="utf-8")
    fact = load_declaration(declaration, "dungon_mark")
    bundle = ast.literal_eval(next(
        one.value for one in ast.parse(test.read_text(encoding="utf-8")).body
        if isinstance(one, ast.Assign) and getattr(one.targets[0], "id", "") == "SOURCE"
    ))
    records, refused = read_facts(parse(bundle.encode()), bundle.encode(), (fact,))
    assert refused == {} and records["dungon_mark"] == offer.record


def test_a_keyed_chain_reads_equality_tests_with_two_terms_or_listed_members() -> None:
    from idleonwikibot.facts.shapes.keyed import read_keyed

    def read(code: str) -> Any:
        _raw, _parsed, tree = tree_of(f"function f(){{return {code}}}")
        return read_keyed(next(one for one in tree.walk() if one.kind == "ternary"))

    assert read("0==w&&8==u?5:1==w&&2==u?6:0") == (("w", "u"), {"0:8": 5, "1:2": 6}, 0)
    assert read('2==t||3==t?"a":4==t?"b":"c"') == (("t",), {"2": "a", "3": "a", "4": "b"}, "c")
    from idleonwikibot.core.extract.facts import FactNotFound

    with pytest.raises(FactNotFound, match="code, not a value"):
        read("0==t?f(1):1==t?2:3")
    with pytest.raises(FactNotFound, match="twice"):
        read("0==t?1:0==t?2:3")
    with pytest.raises(FactNotFound, match="not a test"):
        read("5>t?1:2")


SCREEN = (
    'function screen(){this._DT1=""+a.engine.getGameAttribute("CustomLists").h.XUPG[this._R][5];'
    'this._DT1=y.replace(this._DT1,"{","7");'
    '2==this._R&&(this._DT1=y.replace(this._DT1,"$",1+this._R));'
    '4==this._R&&(this._DT1=y.replace(this._DT1,"$","b"))}'
)


def test_a_test_on_a_term_that_fills_a_mark_is_offered_as_the_screens_fills(tmp_path: Path) -> None:
    raw, parsed, tree = tree_of(SCREEN)
    arm = next(one for one in tree.walk() if one.kind == "binary" and one.label == "&&" and raw[one.start : one.end].startswith(b"2=="))
    found = offers([arm], tree, Where(parsed.root_node, parsed.root_node), raw)
    fills = next(one for one in found if one.kind == "fills")
    assert fills.refused is None and fills.anchor == "XUPG" and fills.anchor_name
    assert fills.pieces == ['"" + CustomLists.h.XUPG[$value][5]']
    assert fills.record == {"dollar": {"2": "1+2", "4": '"b"'}}
    # The test holds every arm the record's keys come from, not only the one clicked.
    assert len(fills.matched) == 3
    capture = Capture(
        name="x_fills", system="world3", about="a screen", kind="fills", anchor=fills.anchor, pieces=fills.pieces,
        holes=[], record=fills.record, matched=fills.matched, anchor_name=True,
    )
    declaration, test = write(capture, checkout(tmp_path), taken=set())
    fact = load_declaration(declaration, "x_fills")
    bundle = ast.literal_eval(next(
        one.value for one in ast.parse(test.read_text(encoding="utf-8")).body
        if isinstance(one, ast.Assign) and getattr(one.targets[0], "id", "") == "SOURCE"
    ))
    records, refused = read_facts(parse(bundle.encode()), bundle.encode(), (fact,))
    assert refused == {} and records["x_fills"] == fills.record


def test_code_that_fills_no_mark_gets_no_fills_offer() -> None:
    raw, parsed, tree = tree_of(SOURCE)
    found = offers([node(tree, "call", "floor")], tree, Where(parsed.root_node, parsed.root_node), raw)
    assert [one.kind for one in found] == ["pieces"]
