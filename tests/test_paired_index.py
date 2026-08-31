"""Naming a save slot from the shipped row the game reads beside it."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.paired import Alignment, Site, find_alignments
from idleonwikibot.core.naming.subjects import aligned

#: The serialiser call that puts a container in the save file. The route only
#: pairs containers the game actually saves, so every fixture needs one.
SAVED = b'u.addSaveEntryList("TowInf",a.engine.getGameAttribute("TowerInfo"));'


def pairs(source: bytes) -> list[tuple[str, str, int]]:
    return [
        (one.container, one.table, len(one.sites))
        for one in find_alignments(parse(SAVED + source))
    ]


def test_a_save_slot_and_a_shipped_row_read_at_one_index_are_aligned() -> None:
    # The maintainer's find, and the whole route. `save.TowerInfo[9 + t]` is a
    # level and `CustomLists.TowerInfo[9 + t][2]` is that tower's bonus per
    # level; the game is saying which table indexes the container.
    source = (
        b'x=(1+(c.asNumber(a.engine.getGameAttribute("TowerInfo")[9+t|0])-1)'
        b'*c.asNumber(a.engine.getGameAttribute("CustomLists").h.TowerInfo[9+t|0][2])'
        b"/100)"
    )
    assert pairs(source) == [("TowerInfo", "TowerInfo", 1)]


def test_a_literal_index_is_not_evidence_of_anything() -> None:
    # Two arrays read at `[1]` near each other are near each other. This is
    # decision 76's exact failure -- the shipped namesake naming the player's
    # slots, measured putting wrong labels on 13 slots in 14 -- and the literal
    # rule is the whole of what keeps it out.
    source = (
        b'x=c.asNumber(a.engine.getGameAttribute("TowerInfo")[1])'
        b'*c.asNumber(a.engine.getGameAttribute("CustomLists").h.TowerInfo[1][2])'
    )
    assert pairs(source) == []


def test_two_reads_in_one_statement_but_not_one_expression_are_proximity() -> None:
    # A loop body that reads a save container and, a statement later, an
    # unrelated table. Sharing a neighbourhood is not being computed together,
    # and the loose form of this route reaches 51 pairings on the real bundle
    # against 28 for the tight one.
    source = (
        b'function f(){a.engine.getGameAttribute("TowerInfo")[t]=1;'
        b'y=a.engine.getGameAttribute("CustomLists").h.PetStats[t][0]}'
    )
    assert pairs(source) == []


def test_a_container_the_game_never_saves_is_not_paired() -> None:
    # `Number2Letter` is a lookup from 0 to "a", read at the same index as
    # whatever is being labelled. Without the save-key test it comes out
    # "aligned" to four unrelated tables at once.
    source = (
        b'x=a.engine.getGameAttribute("Number2Letter")[t]'
        b'+a.engine.getGameAttribute("CustomLists").h.GamingBoxes[t][0]'
    )
    assert pairs(source) == []


def test_a_container_aligned_to_two_tables_comes_back_twice() -> None:
    # Both tables are indexed the same way and only one of them names the rows.
    # Picking one here would be resolving a finding instead of reporting it.
    source = (
        b'x=a.engine.getGameAttribute("TowerInfo")[t]'
        b'*a.engine.getGameAttribute("CustomLists").h.TowerInfo[t][0]'
        b'+a.engine.getGameAttribute("TowerInfo")[s]'
        b'*a.engine.getGameAttribute("CustomLists").h.ShrineInfo[s][0]'
    )
    assert sorted(pairs(source)) == [
        ("TowerInfo", "ShrineInfo", 1),
        ("TowerInfo", "TowerInfo", 1),
    ]


def test_a_row_that_is_a_single_value_names_nothing() -> None:
    # `MapAFKtarget` is 327 single strings. The value is the row's contents, not
    # its name, and naming slot after slot "Nothing" would be recording what the
    # table holds instead of which row the slot is.
    assert aligned.named_rows(["Nothing", "Boss", "Nothing"]) == {}


def test_a_name_standing_against_two_rows_identifies_neither() -> None:
    # `MapDispName` repeats 161 of its 327 names, so a name taken from it would
    # be right about which map only half the time. The rows whose name is unique
    # are still named: this is a decision per slot, not per table.
    rows = [["Alpha", "1"], ["Beta", "2"], ["Alpha", "3"], ["Gamma", "4"]]
    assert aligned.named_rows(rows) == {1: "Beta", 3: "Gamma"}


def test_a_column_of_figures_is_not_a_column_of_names() -> None:
    # `StarQuests` opens with "0". A slot called "0" is worse than a slot called
    # nothing, because the bare index at least admits it is unidentified.
    assert aligned.named_rows([["0", "x"], ["-1.5", "y"], ["Real Name", "z"]]) == {
        2: "Real Name"
    }


def test_a_shipped_name_is_written_the_way_a_person_writes_it() -> None:
    # The game stores every name with underscores because its text format splits
    # on whitespace. Carrying that encoding into a file a person edits would be
    # storing the game's serialisation rather than the name.
    assert aligned.readable("Pulse_Mage") == "Pulse Mage"


def test_a_save_long_enough_for_the_table_corroborates_the_alignment() -> None:
    class Reading:
        reached = True
        value = list(range(93))

    class Evidence:
        newest = Reading()

    class Saves:
        def evidence(self, container: str, path: tuple[int, ...]) -> Evidence:
            return Evidence()

    route, reaches = aligned.corroboration(Saves(), "TowerInfo", 27)  # type: ignore[arg-type]
    assert route is not None and route.origin == "saves"
    # The route reaches the row and offers no name: it says the shape fits and
    # nothing about what any slot holds. A name from it would be a length
    # naming a thing.
    assert route.name is None
    assert reaches == 93


def test_a_save_shorter_than_the_table_refutes_its_tail() -> None:
    # A value refutes on its own. The table names a row the player's container
    # does not reach, so those slots are not that row however clearly the table
    # names it -- and no corroborating route is offered for the rest either.
    class Reading:
        reached = True
        value = list(range(26))

    class Evidence:
        newest = Reading()

    class Saves:
        def evidence(self, container: str, path: tuple[int, ...]) -> Evidence:
            return Evidence()

    route, reaches = aligned.corroboration(Saves(), "Territory", 29)  # type: ignore[arg-type]
    assert (route, reaches) == (None, 26)


def test_no_save_at_all_is_neither_support_nor_refutation() -> None:
    # A checkout without the four cloud saves runs every route and loses only
    # the corroboration, which it shows by scoring lower rather than by failing.
    assert aligned.corroboration(None, "TowerInfo", 27) == (None, None)


def test_the_evidence_quotes_the_indexes_the_pairing_rests_on() -> None:
    # A reviewer's next move is to look at those sites. "Aligned" on its own
    # tells them nothing they can check.
    alignment = Alignment("TowerInfo", "TowerInfo", [Site("9+t", 10), Site("9+t", 20)])
    assert alignment.evidence == (
        "the game reads `save.TowerInfo` and `CustomLists.TowerInfo` at the "
        "same index in one expression, 2 times, at `9+t`"
    )
