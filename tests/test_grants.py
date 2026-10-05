"""What the code hands out is read from the call, and never from an expression.

The bundle gives items in two ways and computes a quarter of what it gives. The
tests here pin the line between the two: a literal argument is an item, a
concatenation is a family, and anything else is nothing at all.
"""

from __future__ import annotations

from idleonwikibot.core.extract.grants import Grant, find_grants
from idleonwikibot.core.extract.locate import parse


def _grants(source: str) -> list[Grant]:
    return find_grants(parse(source.encode("utf-8")))


def test_a_literal_argument_names_the_item() -> None:
    found = _grants('v._customBlock_GiveItem("Trophy8", 1, new l);')
    assert [(one.item, one.quantity) for one in found] == [("Trophy8", 1.0)]


def test_a_dropped_item_is_read_the_same_way_as_a_given_one() -> None:
    found = _grants('p._customBlock_DropSomething("Copper", 3, 0, 0);')
    assert [(one.item, one.call) for one in found] == [
        ("Copper", "_customBlock_DropSomething")
    ]


def test_registering_an_item_is_not_giving_one() -> None:
    # `addNewItem` sits in scripts.ItemDefinitions.make beside addNewEquip and
    # addNewConsumable: 1,448 calls that declare which items exist. Reading it as
    # a grant sources an item from its own definition.
    assert _grants('e.addNewItem("Leaf6", e);') == []


def test_a_computed_argument_names_nothing() -> None:
    # A quarter of the drop calls decide what they drop when the game runs. An
    # item read off an expression nobody evaluated is invented.
    assert _grants('p._customBlock_DropSomething(e, 1, 0);') == []
    assert _grants('p._customBlock_DropSomething("" + h.string(x), 1, 0);') == []


def test_a_concatenation_names_a_family_and_not_an_item() -> None:
    found = _grants('p._customBlock_DropSomething("Bone" + tier(x), 1, 0);')
    assert len(found) == 1
    assert found[0].item == ""
    assert found[0].prefix == "Bone"
    assert (found[0].low, found[0].high) == (None, None)


def test_a_family_the_expression_bounds_keeps_those_bounds() -> None:
    # `Math.min(4, ...)` after "TalentPoint" means four talent points, and the
    # item list ships six. Where the code states a bound its word beats the list.
    found = _grants(
        'p._customBlock_DropSomething("TalentPoint" + Math.max(1, Math.min(4, x)), 1);'
    )
    assert (found[0].prefix, found[0].low, found[0].high) == ("TalentPoint", 1, 4)


def test_a_family_offset_by_a_constant_starts_there() -> None:
    # "EquipmentNametag" + Math.round(22 + x) cannot reach the twenty-two
    # nametags below it, and reading the addition as unbounded would source them.
    found = _grants('v._customBlock_GiveItem("EquipmentNametag" + Math.round(22 + x), 1);')
    assert (found[0].prefix, found[0].low) == ("EquipmentNametag", 22)


def test_a_random_range_bounds_a_family_at_both_ends() -> None:
    found = _grants('p._customBlock_DropSomething("DungCredits" + c.randomInt(1, 2), 1);')
    assert (found[0].low, found[0].high) == (1, 2)


def test_a_packed_code_is_not_recorded_as_a_quantity() -> None:
    # The game reads the second argument as which talent book to give, so three
    # and a half million would reach the wiki as a stack size.
    found = _grants('p._customBlock_DropSomething("TalentBook1", 3635100, 1);')
    assert found[0].item == "TalentBook1"
    assert found[0].quantity is None


def _book(source: str) -> tuple[str, str, int | None, int | None, bool]:
    found = _grants(source)[0]
    return found.code, found.code_tail, found.code_low, found.code_high, found.code_chosen


def test_a_chosen_talent_names_the_list_it_is_read_from() -> None:
    # The list is what ties the call to the shop whose rows it serves; without
    # it a reader can only guess which route a chosen talent belongs to.
    found = _grants(
        'k._customBlock_GiveItem("TalentBook1", Math.round(c.asNumber("3" + h.string('
        'a.engine.getGameAttribute("CustomLists").h.RANDOlist[44][n - 4 | 0]) + "101")));'
    )
    assert found[0].code_chosen_from == "RANDOlist[44]"


def test_a_literal_packed_code_is_kept_whole() -> None:
    # 3649200 is talent 649 to level 200; splitting it here would decide the
    # talent number's width, which the code's own first digit says.
    assert _book('p._customBlock_DropSomething("TalentBook1", 3649200, 0);') == (
        "3649200", "", None, None, False,
    )


def test_a_computed_level_keeps_the_head_and_the_range_it_states() -> None:
    # Four times a roll of 5 to 25 is 20 to 100. Reading the roll's own bounds
    # would publish a book of level 5 the game never gives.
    assert _book(
        'q._customBlock_DropSomething("TalentBook1", c.asNumber("3628" + 4 * c.randomInt(5, 25)), 1);'
    ) == ("3628", "", 20, 100, False)


def test_a_level_set_one_step_earlier_is_read_from_its_assignment() -> None:
    # The Liquid Shop rolls the level into a scratch slot, then concatenates the
    # slot. Without following it the book would have a talent and no level.
    assert _book(
        'this._GenINFO[98] = c.randomInt(151, 204), '
        'this._DTreward = "" + k._customBlock_GiveItem("TalentBook1", '
        'Math.round(c.asNumber("3621" + h.string(this._GenINFO[98]))));'
    ) == ("3621", "", 151, 204, False)


def test_a_level_rolled_again_on_an_unlock_spans_every_roll() -> None:
    # The Liquid Shop rolls 4 to 104, then on an unlock may roll 101 to 150.
    # The last roll alone would hide the base book most players get.
    assert _book(
        "(this._GenINFO[98] = 4 * c.randomInt(1, 26), "
        "u && (this._GenINFO[98] = c.randomInt(101, 150)), "
        'this._DTreward = "" + k._customBlock_GiveItem("TalentBook1", '
        'Math.round(c.asNumber("3621" + h.string(this._GenINFO[98])))));'
    ) == ("3621", "", 4, 150, False)


def test_a_sibling_branch_assigning_the_same_slot_is_not_read() -> None:
    # One dispatch serves every purchase and reuses the scratch slot; the other
    # purchase's roll is not this book's level.
    assert _book(
        '"3" == x ? (this._GenINFO[98] = c.randomInt(500, 600), q()) : '
        "(this._GenINFO[98] = c.randomInt(1, 2), "
        'k._customBlock_GiveItem("TalentBook1", c.asNumber("3621" + h.string(this._GenINFO[98]))));'
    ) == ("3621", "", 1, 2, False)


def test_a_whole_code_held_in_a_variable_is_read_from_its_assignment() -> None:
    assert _book(
        'i = c.asNumber("3635100"), t = 0, q._customBlock_DropSomething("TalentBook1", i, 1, t);'
    ) == ("3635100", "", None, None, False)


def test_a_talent_chosen_at_run_time_keeps_its_level_and_says_it_is_chosen() -> None:
    # The Flurbo Shop picks the talent from a list by the row bought. The head
    # is only the number's width; naming a talent from it would invent one.
    assert _book(
        'k._customBlock_GiveItem("TalentBook1", Math.round(c.asNumber('
        '"3" + h.string(lists.RANDOlist[44][n - 4 | 0]) + "101")));'
    ) == ("3", "101", None, None, True)
    assert _book(
        'k._customBlock_GiveItem("TalentBook1", Math.round(c.asNumber('
        '"3" + h.string(lists.RANDOlist[44][n - 4 | 0]) + 4 * c.randomInt(1, 25))));'
    ) == ("3", "", 4, 100, True)


def test_a_packed_code_with_no_literal_head_records_nothing() -> None:
    assert _book('q._customBlock_DropSomething("TalentBook1", e, 1);') == (
        "", "", None, None, False,
    )


def test_an_ordinary_item_carries_no_packed_code() -> None:
    assert _book('v._customBlock_GiveItem("Trophy8", 1);') == ("", "", None, None, False)


def test_a_computed_quantity_is_left_absent() -> None:
    found = _grants('v._customBlock_GiveItem("Quest38", c.asNumber(x));')
    assert found[0].quantity is None


def test_a_grant_inside_a_bundle_guard_takes_the_bundle_as_its_reference() -> None:
    found = _grants(
        'if ("SERVER_ITEM_BUNDLE" == s[1]) if ("bun_a" == s[2]) '
        'v._customBlock_GiveItem("Trophy8", 1, new l);'
    )
    assert found[0].bundle == "bun_a"
    assert found[0].reference == "bun_a"


def test_a_grant_outside_a_bundle_guard_is_referenced_by_its_route() -> None:
    # The machine's own name for the route, deliberately. A friendly name would
    # be a second thing to keep right; this one can be searched for in the bundle.
    found = _grants(
        'G.__name__ = "scripts.ActorEvents_510";'
        'q._customEvent_PachiStuff2 = function () {'
        '  v._customBlock_GiveItem("Trophy8", 1, new l);'
        '};'
    )
    assert found[0].reference == "scripts.ActorEvents_510._customEvent_PachiStuff2"


def test_a_guard_further_out_does_not_name_the_bundle() -> None:
    # Every bundle sits inside one shared branch. Searching all the way out would
    # attribute every grant in that branch to whichever bundle was checked first.
    found = _grants(
        'if ("bun_a" == s[2]) { if (a) { if (b) { if (c) {'
        ' v._customBlock_GiveItem("Trophy8", 1); } } } }'
    )
    assert found[0].bundle == ""
