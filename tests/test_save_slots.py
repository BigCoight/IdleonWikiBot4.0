"""Reading the save slots out of what the game writes into them."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.save_keys import find_save_entries
from idleonwikibot.core.extract.writes import (
    find_slot_reads,
    find_slot_writes,
    writes_by_slot,
    written_together,
)
from idleonwikibot.core.logic.annotate import Annotator
from idleonwikibot.core.tools.saves.save_slot_report import write_report
from idleonwikibot.core.tools.saves.save_slots import (
    COUNTER,
    HARVEST,
    VALUE,
    _agreement,
    _suggested,
    _words,
    propose,
)
from idleonwikibot.repos._core.overrides import (
    SOURCES,
    SaveIndex,
    _slot_path,
    save_indexes,
)
from idleonwikibot.repos._core.version import Version

# ----------------------------------------------------------------------
# Finding the writes
# ----------------------------------------------------------------------


def test_an_indexed_write_is_found_with_its_container_and_index() -> None:
    source = b'a.engine.getGameAttribute("OptionsList")[5]=3'
    writes = find_slot_writes(parse(source))
    assert [(w.container, w.path) for w in writes] == [("OptionsList", (5,))]


def test_the_value_keeps_its_whole_extent() -> None:
    # The reason this is a parser extension and not a search. A pattern anchored
    # on the assignment comes back with `'3)'` or a fragment cut through the
    # middle of the expression, and a proposal built on half an expression is
    # worse than no proposal.
    source = (
        b'a.engine.getGameAttribute("OptionsList")[5]='
        b'c.asNumber(a.engine.getGameAttribute("Money")[0])+7'
    )
    write = find_slot_writes(parse(source))[0]
    assert write.value == 'c.asNumber(a.engine.getGameAttribute("Money")[0])+7'


def test_a_run_time_index_is_not_collected() -> None:
    # `MonsterHP[0|this._MonsterID]` writes a slot chosen while the game runs.
    # There is no slot number to name, so collecting it would fill the report
    # with rows that cannot ever resolve to anything.
    source = b'a.engine.getGameAttribute("MonsterHP")[0|this._MonsterID]=5'
    assert find_slot_writes(parse(source)) == []


def test_a_read_is_not_counted_as_a_write() -> None:
    # tree-sitter hands out a fresh wrapper for the same node on every request,
    # so an `is` comparison against the assignment's left-hand side is never
    # true and every write would be filed as a read as well.
    source = b'x=a.engine.getGameAttribute("OptionsList")[5]'
    assert find_slot_writes(parse(source)) == []
    assert find_slot_reads(parse(source)) == {("OptionsList", (5,)): 1}


def test_the_enclosing_function_name_is_kept_without_its_object() -> None:
    # The object is a minified temporary reshuffled on every build; the property
    # is the name the developer wrote.
    source = b'v._customEvent_EmperorDed=function(){a.engine.getGameAttribute("O")[3]=1}'
    assert find_slot_writes(parse(source))[0].function == "_customEvent_EmperorDed"


def test_named_sources_come_off_the_access_path_only() -> None:
    # A plain walk over the value collects `engine`, `getGameAttribute` and
    # `asNumber` in equal number to the one name that means anything.
    source = (
        b'a.engine.getGameAttribute("OptionsList")[5]='
        b'c.asNumber(a.engine.getGameAttribute("FamilyValuesMap").h.MinigameHiscores[3])'
    )
    write = find_slot_writes(parse(source))[0]
    assert write.sources == ("FamilyValuesMap", "MinigameHiscores")


def test_a_negated_literal_still_counts_as_a_constant() -> None:
    # The minifier writes `-1` as a unary expression over `1`, so a node-type
    # test alone would call it an expression and propose the slot.
    source = b'a.engine.getGameAttribute("O")[3]=-1'
    assert find_slot_writes(parse(source))[0].is_constant


def test_slots_written_in_different_functions_are_not_neighbours() -> None:
    # Adjacent in the file is not adjacent in the code: the bundle packs
    # unrelated functions end to end.
    source = (
        b'v._event_A=function(){a.engine.getGameAttribute("O")[1]=1};'
        b'v._event_B=function(){a.engine.getGameAttribute("O")[2]=1}'
    )
    writes = find_slot_writes(parse(source))
    assert written_together(writes, 400) == {("O", (1,)): set(), ("O", (2,)): set()}


# ----------------------------------------------------------------------
# The save-key table
# ----------------------------------------------------------------------


def test_a_save_key_is_read_with_the_attribute_behind_it() -> None:
    source = (
        b'u.addSaveEntryList("OptLacc",a.engine.getGameAttribute("OptionsListAccount"))'
    )
    assert find_save_entries(parse(source)) == [
        entry
        for entry in find_save_entries(parse(source))
        if entry.key == "OptLacc" and entry.attribute == "OptionsListAccount"
    ]


def test_a_wrapped_value_does_not_drag_the_wrapper_into_the_path() -> None:
    # A text slice from the end of the `getGameAttribute` call runs through the
    # closing bracket and picks up the division as though it were an access.
    source = (
        b'u.addSaveEntry("PTimeAway"+a.engine.getGameAttribute("DummyText3"),'
        b'c.asNumber(a.engine.getGameAttribute("TimeAway").h.Player)/1e3)'
    )
    entry = find_save_entries(parse(source))[0]
    assert (entry.attribute, entry.path) == ("TimeAway", ".Player")


def test_a_per_character_key_is_recorded_as_a_prefix() -> None:
    # `DummyText3` holds the character being saved, so the key is `OptL_0`
    # through `OptL_9` and the bundle never spells any of them out.
    source = b'u.addSaveEntryList("OptL"+a.engine.getGameAttribute("DummyText3"),a.engine.getGameAttribute("OptionsList"))'
    entry = find_save_entries(parse(source))[0]
    assert (entry.key, entry.suffix, entry.is_templated) == ("OptL", "character", True)


def test_an_entry_through_the_player_database_keeps_its_own_name() -> None:
    # Every character's state hangs off `PlayerDATABASE`. Recording that as the
    # attribute would give a dozen unrelated keys the same meaningless answer.
    source = (
        b'u.addSaveEntryList("ItemQTY"+a.engine.getGameAttribute("DummyText"),'
        b'a.engine.getGameAttribute("PlayerDATABASE").h[""+r].h.ItemQuantity)'
    )
    entry = find_save_entries(parse(source))[0]
    assert entry.attribute == "ItemQuantity"


# ----------------------------------------------------------------------
# Turning evidence into a proposal
# ----------------------------------------------------------------------


def test_a_slot_written_from_something_named_is_proposed_with_that_name() -> None:
    source = (
        b'v._event_PopupButtons=function(){a.engine.getGameAttribute("OptionsList")[5]='
        b'a.engine.getGameAttribute("FamilyValuesMap").h.MinigameHiscores[3]}'
    )
    proposals = {(p.container, p.path): p for p in propose(source, {})[0]}
    slot = proposals[("OptionsList", (5,))]
    assert (slot.kind, slot.name) == (VALUE, "MinigameHiscores")


def test_a_counter_is_reported_as_one_and_offered_no_name() -> None:
    # `OptionsList[1]` is incremented and is also seeded from another container.
    # Naming it after the seed would call a running count "OptionsListAccount",
    # which is the place a starting number came from and not what is counted.
    source = (
        b'v._event_Attacks=function(){'
        b'a.engine.getGameAttribute("OptionsList")[1]='
        b'c.asNumber(a.engine.getGameAttribute("OptionsList")[1])+1;'
        b'a.engine.getGameAttribute("OptionsList")[1]='
        b'c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[0])-1}'
    )
    slot = {(p.container, p.path): p for p in propose(source, {})[0]}[("OptionsList", (1,))]
    assert (slot.kind, slot.name) == (COUNTER, None)


def test_a_slot_written_only_with_constants_is_not_proposed() -> None:
    # `x[47] = 10` says a ten went in and nothing about what a ten means there.
    # It has a named enclosing function, which would otherwise earn it a row
    # saying nothing.
    source = b'v._event_Setup=function(){a.engine.getGameAttribute("O")[47]=10}'
    proposals, ceiling, _ = propose(source, {})
    assert proposals == []
    assert (ceiling.written, ceiling.constant_only) == (1, 1)


def test_scratch_state_is_never_offered_as_a_name() -> None:
    # `DNSM` is the developer's cache of calculated values. That a
    # value was computed before being stored is worth knowing and is not a name.
    assert _suggested(("DNSM",)) is None
    assert _suggested(("FamilyValuesMap", "MinigameHiscores")) == "MinigameHiscores"


def test_the_counts_reconcile() -> None:
    source = (
        b'v._event_A=function(){'
        b'a.engine.getGameAttribute("O")[1]=10;'
        b'a.engine.getGameAttribute("O")[2]=a.engine.getGameAttribute("Money")[0];'
        b'x=a.engine.getGameAttribute("O")[3]}'
    )
    proposals, ceiling, _ = propose(source, {})
    assert ceiling.written == 2
    assert ceiling.constant_only == 1
    # `O[3]` and `Money[0]`: one read here, one read to fill `O[2]`. Neither is
    # ever written, which is the group this method cannot touch at all.
    assert ceiling.read_never_written == 2
    assert ceiling.proposed == len(proposals) == 1


# ----------------------------------------------------------------------
# Comparing notes with idleon-efficiency
# ----------------------------------------------------------------------


def test_camel_case_is_split_before_two_names_are_compared() -> None:
    # `MoneyBANK` has to come apart or "Most money held in storage" is reported
    # as contradicting the very write that confirms it.
    assert "money" in _words("MoneyBANK")
    assert _words("Most money held in storage") & _words("MoneyBANK")


def test_short_words_do_not_make_two_names_agree() -> None:
    assert not (_words("Max owned") & _words("Own the day"))


def test_a_transcription_no_write_reaches_is_labelled_as_such() -> None:
    # The honest limit of the harvest: these have one source and no second one,
    # and a reader has to be able to see that at a glance.
    assert _agreement(HARVEST, (), _harvested()) == "transcription only"


def test_a_transcription_a_write_corroborates_is_labelled_both() -> None:
    assert _agreement(VALUE, ("MinigameHiscores",), _harvested()) == "both"


def test_a_transcription_naming_something_else_is_raised_not_resolved() -> None:
    assert _agreement(VALUE, ("FarmPlot",), _harvested()) == "unmatched"


def _harvested() -> SaveIndex:
    return SaveIndex(
        container="OptionsList",
        path=(5,),
        name="Minigame hiscores",
        verdict="proposed",
        source="idleon-efficiency",
        evidence="test fixture",
    )


# ----------------------------------------------------------------------
# The override file, and what may reach the logic
# ----------------------------------------------------------------------


def test_every_confirmed_name_says_what_it_rests_on() -> None:
    # This replaces "nothing is confirmed yet", which was a tripwire against a
    # bulk promotion and was tripped deliberately. What guards the same thing now
    # is not that the count is zero: it is that a confirmed name has to carry the
    # route it came from and the evidence that route saw, so a promotion with
    # nothing behind it fails here rather than reaching a rendered rule.
    assert save_indexes(), "the transcribed atlas should not be empty"
    confirmed = [
        entry for entry in save_indexes().values() if entry.is_confirmed
    ]
    assert confirmed, "the atlas has names somebody has agreed to"
    for entry in confirmed:
        assert entry.source in SOURCES, entry.name
        assert entry.evidence.strip(), entry.name


def test_every_recorded_entry_names_where_it_came_from() -> None:
    # Against the declared vocabulary rather than a literal set: a route
    # arriving is a decision recorded in `SOURCES`, and a test carrying its own
    # copy of the list makes adding one look like breaking something.
    for entry in save_indexes().values():
        assert entry.source in SOURCES
        assert entry.evidence.strip()


def test_the_report_is_written_where_it_is_asked_for(tmp_path: Path) -> None:
    source = (
        b'v._event_A=function(){a.engine.getGameAttribute("O")[2]='
        b'a.engine.getGameAttribute("Money")[0]}'
    )
    proposals, ceiling, keys = propose(source, {})
    destination = tmp_path / "save-slots.md"
    write_report(destination, proposals, ceiling, keys, "abcdef123456")
    written = destination.read_text(encoding="utf-8")
    assert "## The ceiling" in written
    assert "`save.O[2]`" in written


def test_grouping_keeps_a_slots_writes_in_bundle_order() -> None:
    source = (
        b'v._event_A=function(){a.engine.getGameAttribute("O")[1]=1;'
        b'a.engine.getGameAttribute("O")[1]=2}'
    )
    grouped = writes_by_slot(find_slot_writes(parse(source)))
    assert [w.value for w in grouped[("O", (1,))]] == ["1", "2"]


# ----------------------------------------------------------------------
# What reaches the deciphered logic
# ----------------------------------------------------------------------


@pytest.fixture
def annotator(tmp_path: Path) -> Annotator:
    """An annotator over an empty version: none of these tests reads a table."""
    (tmp_path / "1.19").mkdir()
    return Annotator(Version("1.19", tmp_path))


def test_a_confirmed_name_is_printed_inside_the_formula(annotator: Annotator) -> None:
    # `_save_indexes` holds the whole entry, not just its name: a proposed
    # verdict annotates differently, and telling the two apart needs the
    # verdict, which only the entry carries.
    annotator._save_indexes = {
        ("OptionsListAccount", (369,)): SaveIndex(
            container="OptionsListAccount",
            path=(369,),
            name="Emperor kills",
            verdict="confirmed",
            source="write",
            evidence="test",
        )
    }
    assert (
        annotator.annotate("save.OptionsListAccount[369] + 1")
        == "save.OptionsListAccount[369 = Emperor kills] + 1"
    )


def test_a_slot_nobody_confirmed_keeps_its_bare_number(annotator: Annotator) -> None:
    # The point of the whole exercise: an unnamed slot has to go on looking
    # unnamed. `save.OptionsListAccount[42]` says the search is unfinished; a
    # plausible name says it is over.
    annotator._save_indexes = {}
    text = "save.OptionsListAccount[42] * 2"
    assert annotator.annotate(text) == text


def test_a_shipped_table_never_names_a_save_slot(annotator: Annotator) -> None:
    # `save.Research[12]` is the player's
    # research levels; entry 12 of the shipped `Research` table is a different
    # thing, and matching them by name mislabelled 13 slots out of 14.
    annotator._indexes = {("Research", 12): "Glimbo Cost"}
    annotator._save_indexes = {}
    text = "save.Research[12] + Research[12]"
    assert annotator.annotate(text) == "save.Research[12] + Research[12 = Glimbo Cost]"


# ----------------------------------------------------------------------
# A slot is a path
# ----------------------------------------------------------------------


def test_a_write_two_brackets_deep_is_found_at_its_full_path() -> None:
    # The whole point of the path key. Before this the finder stopped at the
    # first subscript, so 789 of the bundle's writes were invisible and the
    # only name that could be recorded landed on the row.
    source = b'a.engine.getGameAttribute("Holes")[11][37]=3'
    writes = find_slot_writes(parse(source))
    assert [(w.container, w.path) for w in writes] == [("Holes", (11, 37))]


def test_a_read_is_counted_where_it_ends_not_at_every_level() -> None:
    # Counting the prefixes as well would say `Holes[11]` was read every time
    # any one of its eighty-odd slots was, which is true of the array and
    # useless about the slot.
    source = b'x=a.engine.getGameAttribute("Holes")[11][37]'
    assert find_slot_reads(parse(source)) == {("Holes", (11, 37)): 1}


def test_reading_a_whole_row_still_counts_at_its_own_depth() -> None:
    source = b'x=a.engine.getGameAttribute("Holes")[11].length'
    assert find_slot_reads(parse(source)) == {("Holes", (11,)): 1}


def test_a_computed_bracket_anywhere_in_the_chain_names_no_slot() -> None:
    # `Holes[11][t]` walks over a slot nobody can name from here. Refusing is
    # the same refusal the single-index finder made, one level deeper.
    source = b'x=a.engine.getGameAttribute("Holes")[11][t]'
    assert find_slot_reads(parse(source)) == {}


class TestTheOverrideKey:
    def test_an_index_and_a_one_element_path_are_the_same_slot(self) -> None:
        assert _slot_path({"index": 11}) == _slot_path({"path": [11]}) == ((11,), None)

    def test_a_path_may_be_any_depth(self) -> None:
        assert _slot_path({"path": [11, 37, 2, 5]}) == ((11, 37, 2, 5), None)

    def test_a_span_carries_its_last_slot_and_a_single_slot_does_not(self) -> None:
        # The two are told apart by `last` alone, which is what keeps a span and
        # the slot at its first index from ever colliding on one key.
        assert _slot_path({"span": [20, 99]}) == ((20,), 99)
        assert _slot_path({"index": 20}) == ((20,), None)

    def test_an_entry_giving_both_is_an_error_not_a_precedence_rule(self) -> None:
        # An entry that says two things about which slots it names is a mistake
        # to be shown, not something to resolve quietly in favour of one.
        with pytest.raises(ValueError, match="index and path"):
            _slot_path({"index": 11, "path": [11, 37]})
        with pytest.raises(ValueError, match="index and span"):
            _slot_path({"index": 11, "span": [11, 37]})

    def test_a_span_that_ends_where_it_starts_names_nothing_and_is_refused(
        self,
    ) -> None:
        # `span = [20, 20]` is a single slot written the long way and
        # `span = [99, 20]` is a typo; both would record a name against no
        # slots at all and look answered in the file.
        with pytest.raises(ValueError, match="ends at or before it starts"):
            _slot_path({"span": [20, 20]})
        with pytest.raises(ValueError, match="ends at or before it starts"):
            _slot_path({"span": [99, 20]})

    def test_an_entry_naming_no_slot_at_all_is_refused(self) -> None:
        with pytest.raises(KeyError):
            _slot_path({"name": "Something"})


class TestNamingEachDepth:
    def test_a_row_and_a_slot_can_both_be_named_on_one_read(
        self, annotator: Annotator
    ) -> None:
        annotator.with_proposals = True
        annotator._save_indexes = {
            ("Holes", (1,)): _entry("Holes", (1,), "Villager levels"),
            ("Holes", (1, 3)): _entry("Holes", (1, 3), "That villager"),
        }
        assert (
            annotator.annotate("save.Holes[1][3]")
            == "save.Holes[1 ?Villager levels][3 ?That villager]"
        )

    def test_a_row_is_named_even_when_the_slot_inside_it_is_computed(
        self, annotator: Annotator
    ) -> None:
        annotator.with_proposals = True
        annotator._save_indexes = {("Holes", (1,)): _entry("Holes", (1,), "Villager levels")}
        assert (
            annotator.annotate("save.Holes[1][floor(t)]")
            == "save.Holes[1 ?Villager levels][floor(t)]"
        )

    def test_a_row_name_does_not_reach_a_slot_it_does_not_name(
        self, annotator: Annotator
    ) -> None:
        # The bug the path key exists to fix: `Holes[11]` is a grab-bag row, so
        # the name recorded for it was printed over a jar count, a kill count
        # and a best score alike.
        annotator.with_proposals = True
        annotator._save_indexes = {("Holes", (11, 37)): _entry("Holes", (11, 37), "Jars")}
        assert annotator.annotate("save.Holes[11][37]") == "save.Holes[11][37 ?Jars]"


def _entry(container: str, path: tuple[int, ...], name: str) -> SaveIndex:
    return SaveIndex(
        container=container,
        path=path,
        name=name,
        verdict="proposed",
        source="idleon-efficiency",
        evidence="test fixture",
    )


def test_the_grab_bag_row_carries_no_name() -> None:
    # The sixteen transcribed `Holes` entries. Fourteen name
    # a row that means one thing; `Holes[11]` is read as owned jars, gloomie
    # kills, golem kills, a best score and three monument rounds, so it has no
    # name at that depth and its slots carry theirs instead.
    recorded = save_indexes()
    assert ("Holes", (11,)) not in recorded
    assert recorded[("Holes", (11, 37))].name == "Jar types owned"


# ----------------------------------------------------------------------
# What the other route independently found
# ----------------------------------------------------------------------


class TestCorroboration:
    """Two routes reaching one slot is the strongest evidence this atlas has.

    It was computed on every report run and written down nowhere, so nothing
    downstream -- and no reader of the file -- could see it.
    """

    def test_the_agreement_is_recorded_on_the_entry(self) -> None:
        recorded = save_indexes()
        reached = [e for e in recorded.values() if e.corroborated_by]
        # 110: seven transcribed Killroy names ("... podiums") were wrong, and
        # those slots are now named from the shop's own write, which is the
        # entry's source rather than a corroboration of it.
        assert len(reached) == 110
        assert all(e.corroborated_by == "write" for e in reached)
        assert all(e.write_evidence.strip() for e in reached)

    def test_a_name_still_comes_from_exactly_one_route(self) -> None:
        # `source` says where the NAME came from and is never blended: a name
        # transcribed from another project is a different kind of claim from one
        # read off the game's own code, and a reader has to tell them apart.
        for entry in save_indexes().values():
            assert entry.source in SOURCES

    def test_a_disagreement_is_kept_rather_than_resolved(self) -> None:
        # Neither side is quietly preferred -- the transcription keeps the name,
        # and what the write says sits beside it. The count is not pinned: the
        # report recomputes agreement against the bundle on every run, so these
        # three fields are a snapshot a round happened to record, and a later
        # round that records none of them has not made a disagreement go away.
        unmatched = [e for e in save_indexes().values() if e.unmatched]
        assert unmatched
        for entry in unmatched:
            assert entry.corroborated_by == "write"
            assert entry.name and entry.write_evidence

    def test_a_slot_no_write_reaches_claims_no_corroboration(self) -> None:
        # The invariant, not the census: an entry that says a write reaches it
        # has to show which write, and one that says nothing does must not also
        # claim the two disagree. Without this an entry could carry
        # `unmatched = true` with nothing to be unmatched against, which reads
        # as a finding and is an empty field.
        for entry in save_indexes().values():
            if entry.corroborated_by:
                assert entry.write_evidence
            else:
                assert not entry.unmatched
                assert not entry.write_evidence

    def test_a_corroborated_entry_was_not_promoted_by_being_corroborated(
        self,
    ) -> None:
        # Recording evidence is not agreeing with it. Confirmation stays the
        # maintainer's call, so an entry the write route corroborated is still
        # only a proposal until somebody says otherwise -- `corroborated_by` on
        # a `proposed` entry is the ordinary case and must stay so.
        entries = save_indexes().values()
        corroborated = [entry for entry in entries if entry.corroborated_by]
        assert corroborated
        assert any(entry.verdict == "proposed" for entry in corroborated)


class TestTheTableAnAlignmentTakesNamesFrom:
    def test_a_table_of_rows_names_its_rows(self) -> None:
        from idleonwikibot.core.naming.subjects import aligned

        rows = [["Woodular Shrine", "1"], ["Crystal Shrine", "2"]]
        assert aligned.named_rows(rows) == {0: "Woodular Shrine", 1: "Crystal Shrine"}

    def test_a_table_whose_rows_are_groups_names_nothing(self) -> None:
        # `StampDescriptions` is three rows of 27, 44 and 57 -- one per stamp
        # book -- so column 0 of a row is that book's FIRST STAMP and not the
        # book's name. Reading it called `save.StampLevelMAX[0]` "+{ Base
        # Damage", which is a real string from the right table at the right
        # index and is not what the slot holds. Uniform width is what tells a
        # table of rows from a table of bags.
        from idleonwikibot.core.naming.subjects import aligned

        books = [["+{ Base Damage", "+{ Base HP"], ["+{ Quest Exp"], ["a", "b", "c"]]
        assert aligned.named_rows(books) == {}

    def test_an_internal_id_is_resolved_to_the_word_the_game_ships(self) -> None:
        # `AnvilProductionInfo` opens with `CraftMat1`, and an atlas printing
        # that has named the slot with a token nobody reads.
        from idleonwikibot.core.naming.subjects import aligned
        from idleonwikibot.repos._core.names import NameSource

        class _Names:
            def resolved(self, source: object, key: str) -> str | None:
                return "Thread" if source is NameSource.ITEM and key == "x" else None

        name, said = aligned.spoken("x", _Names())  # type: ignore[arg-type]
        assert name == "Thread"
        assert "`x`" in said and "Thread" in said

    def test_an_id_that_means_two_things_keeps_its_id(self) -> None:
        # `Copper` is the ore node as a monster and Copper Ore as an item, and
        # nothing about an alignment says which namespace the column is in.
        # Guessing is silent and right half the time.
        from idleonwikibot.core.naming.subjects import aligned

        class _Both:
            def resolved(self, source: object, key: str) -> str | None:
                return "Copper Ore"

        name, said = aligned.spoken("Copper", _Both())  # type: ignore[arg-type]
        assert name == "Copper"
        assert said == ""
