"""Tests for finding data functions in a bundle."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import (
    Definition,
    find_definitions,
    find_module_aliases,
    find_module_constants,
    find_property_definitions,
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
Qa.prototype = {
    _event_KILL: function (e, i, s) { this.wrapper.enabled && s.spawn(); },
    "_customEvent_Boss": function () { drawBoss(); },
    _GeneralInfo: [1, 2, 3]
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


class TestFindPropertyDefinitions:
    """The other half of the inventory: a function written as a property."""

    def test_a_property_function_is_found(self) -> None:
        found = {definition.name for definition in find_property_definitions(parse(BUNDLE))}
        assert {"_event_KILL", "_customEvent_Boss"} <= found

    def test_a_quoted_key_names_the_same_handler_as_a_bare_one(self) -> None:
        # The bundle spells a property key three ways and they are one name.
        # Keeping the quotes would give `"_customEvent_Boss"` a page of its own
        # under a name with punctuation in it that matches nothing.
        by_name = index_by_name(find_property_definitions(parse(BUNDLE)))
        assert by_name["_customEvent_Boss"][0].parameters == ()

    def test_a_property_that_is_not_a_function_is_not_a_definition(self) -> None:
        found = {definition.name for definition in find_property_definitions(parse(BUNDLE))}
        assert "_GeneralInfo" not in found

    def test_the_assignment_walk_cannot_see_one(self) -> None:
        # The reason this second walk exists. `find_definitions` matches
        # `owner.name = function`, and every event handler the game ships is a
        # property of an object literal instead -- so without this, 1,391
        # definitions on 1.21 are invisible to everything downstream.
        assert not [d for d in definitions() if d.name.startswith(("_event_", "_customEvent_"))]

    def test_the_owner_is_left_empty_rather_than_guessed(self) -> None:
        # A property has no owner expression. The object literal it sits in is
        # an actor's behaviour table, and recording that as a module alias would
        # put a name in `owner` that `find_module_aliases` never resolves.
        by_name = index_by_name(find_property_definitions(parse(BUNDLE)))
        assert by_name["_event_KILL"][0].owner == ""

    def test_definitions_are_ordered_by_position(self) -> None:
        offsets = [d.offset for d in find_property_definitions(parse(BUNDLE))]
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
