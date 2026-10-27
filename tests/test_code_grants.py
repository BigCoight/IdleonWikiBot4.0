"""A family is expanded only where the item list says the family is whole.

`"Bone" + <tier>` reaches four items and the item list settles which; where the
numbering has a hole, the numbers are not the family the code is indexing and
expanding them would source items the call cannot reach.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.repos.items.item_code_grant_repo import ItemCodeGrantRepo

BONES = frozenset({"Bone0", "Bone1", "Bone2", "Bone3"})
NAMETAGS = frozenset(
    {"EquipmentNametag5", "EquipmentNametag7", "EquipmentNametag6b", "EquipmentNametagReplica6"}
)
TALENT = frozenset({f"TalentPoint{one}" for one in range(1, 7)})


def _row(**fields: Any) -> dict[str, Any]:
    row: dict[str, Any] = {
        "item": "",
        "prefix": "",
        "low": None,
        "high": None,
        "quantity": None,
        "call": "_customBlock_DropSomething",
        "module": "scripts.ActorEvents_1",
        "route": "_event_KILL",
        "bundle": "",
    }
    row.update(fields)
    return row


def _items(row: dict[str, Any], known: frozenset[str]) -> list[tuple[str, bool]]:
    repo = ItemCodeGrantRepo.__new__(ItemCodeGrantRepo)
    repo._refused = set()
    return repo._items_of(row, known)


def test_a_named_item_the_game_ships_is_taken_as_it_stands() -> None:
    assert _items(_row(item="Bone1"), BONES) == [("Bone1", False)]


def test_a_named_item_the_game_does_not_ship_is_dropped() -> None:
    # The call is real and the item is not. Adding a row for it would put a
    # source on something no reader can look up.
    assert _items(_row(item="Bone9"), BONES) == []


def test_a_whole_family_expands_to_every_member() -> None:
    assert _items(_row(prefix="Bone"), BONES) == [
        ("Bone0", True),
        ("Bone1", True),
        ("Bone2", True),
        ("Bone3", True),
    ]


def test_an_expanded_member_is_marked_as_chosen_at_run_time() -> None:
    # The route is certain and the member is not. A reader showing this to a
    # player has to be able to say so rather than promise the item.
    assert all(runtime for _, runtime in _items(_row(prefix="Bone"), BONES))


def test_a_family_with_a_hole_is_refused_entirely() -> None:
    # The game skips a number: there is no `EquipmentNametag6`, only a `6b`. The
    # numbered items are therefore not the index the code is counting through,
    # and keeping the ones that happen to exist would be a guess dressed as a
    # measurement.
    assert _items(_row(prefix="EquipmentNametag"), NAMETAGS) == []


def test_a_stated_upper_bound_beats_the_item_list() -> None:
    # Six talent points exist and `Math.min(4, ...)` says the call reaches four.
    got = _items(_row(prefix="TalentPoint", low=1, high=4), TALENT)
    assert [name for name, _ in got] == [f"TalentPoint{one}" for one in range(1, 5)]


def test_a_stated_lower_bound_cuts_the_family_off_below_it() -> None:
    got = _items(_row(prefix="TalentPoint", low=5), TALENT)
    assert [name for name, _ in got] == ["TalentPoint5", "TalentPoint6"]


def test_a_family_nothing_is_named_after_contributes_nothing() -> None:
    assert _items(_row(prefix="Bone"), frozenset({"Copper"})) == []


def test_a_row_naming_neither_an_item_nor_a_family_is_ignored() -> None:
    assert _items(_row(), BONES) == []
