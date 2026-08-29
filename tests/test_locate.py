"""Tests for finding data functions in a bundle."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import (
    Definition,
    find_definitions,
    find_module_aliases,
    find_module_constants,
    index_by_name,
    parse,
)

BUNDLE = b"""
var z = {};
z["scripts.MonsterDefinitions"] = G;
G.__name__ = "scripts.MonsterDefinitions";
G.MONSTER_TYPE = "Monster";
G.make = function () {
    G.addNewMonster("ForgeA", { Name: "Fire_Forge", Type: G.MONSTER_TYPE });
};
la.JadeUpg = function () {
    return ["Quick_Ref_Access 500 1 0".split(" ")];
};
r._customBlock_ArcadeBonus = function (d) {
    return d * 2;
};
"""


def definitions() -> list[Definition]:
    return find_definitions(parse(BUNDLE))


class TestFindDefinitions:
    def test_finds_assigned_functions(self) -> None:
        names = {definition.name for definition in definitions()}
        assert {"make", "JadeUpg", "_customBlock_ArcadeBonus"} <= names

    def test_records_the_owning_alias(self) -> None:
        by_name = index_by_name(definitions())
        assert by_name["JadeUpg"][0].owner == "la"
        assert by_name["make"][0].owner == "G"

    def test_zero_argument_functions_are_data_candidates(self) -> None:
        by_name = index_by_name(definitions())
        assert by_name["JadeUpg"][0].is_data_function
        assert by_name["make"][0].is_data_function

    def test_functions_taking_arguments_are_engine_logic(self) -> None:
        by_name = index_by_name(definitions())
        assert not by_name["_customBlock_ArcadeBonus"][0].is_data_function

    def test_definitions_are_ordered_by_position(self) -> None:
        offsets = [definition.offset for definition in definitions()]
        assert offsets == sorted(offsets)


class TestModuleAliases:
    def test_maps_minified_alias_to_script_name(self) -> None:
        assert find_module_aliases(parse(BUNDLE))["G"] == "scripts.MonsterDefinitions"


class TestModuleConstants:
    def test_collects_non_function_assignments(self) -> None:
        constants = find_module_constants(parse(BUNDLE))
        assert "MONSTER_TYPE" in constants["G"]

    def test_excludes_function_assignments(self) -> None:
        constants = find_module_constants(parse(BUNDLE))
        assert "make" not in constants.get("G", {})
        assert "JadeUpg" not in constants.get("la", {})
