"""The confidence function, and the rules it is not allowed to break."""

from __future__ import annotations

from idleonwikibot.core.naming.verdicts import (
    AGREED,
    CONTESTED,
    STRONG,
    WEAK,
    Route,
    Row,
    Strength,
    Verdict,
    agree,
    independent,
    judge,
    tally,
)

TRANSCRIBED = Route(
    origin="idleon-efficiency",
    strength=Strength.STRONG,
    name="Dungeon XP",
    evidence="`dungeons.xp = optionList[71]`, dungeons.tsx:270",
)


def written(name: str | None) -> Route:
    return Route(
        origin="write",
        strength=Strength.STRONG,
        name=name,
        evidence="the game writes this slot",
        names_alone=False,
    )


ENCLOSING = Route(
    origin="function",
    strength=Strength.WEAK,
    name=None,
    evidence="written in `_customEvent_EmperorDed`",
)


def test_two_independent_routes_agreeing_is_the_top_band() -> None:
    verdict = judge([TRANSCRIBED, written("DungeonXP")])
    assert verdict.confidence == AGREED
    # The name comes from the route allowed to give one, never from the write.
    assert verdict.source == "idleon-efficiency"
    assert verdict.name == "Dungeon XP"


def test_a_route_that_reaches_without_naming_still_corroborates() -> None:
    # The game stepping a counter up from its own contents reaches the slot by
    # another way and contradicts nothing. Demanding a name from both sides
    # would throw away the strongest evidence this atlas has.
    verdict = judge([TRANSCRIBED, written(None)])
    assert verdict.confidence == AGREED
    assert verdict.name == "Dungeon XP"


def test_two_routes_that_disagree_are_ranked_low_rather_than_resolved() -> None:
    verdict = judge([TRANSCRIBED, written("PixelHelperActor")])
    assert verdict.confidence == CONTESTED
    assert verdict.contested
    # Still the transcription's name, and still on the queue: a disagreement is
    # a finding for a person, not a tie broken by preferring either side.
    assert verdict.name == "Dungeon XP"


def test_an_agreement_anywhere_beats_a_disagreement_that_came_first() -> None:
    # Otherwise which of two routes was appended first would decide the band.
    disagreeing = Route(
        origin="write",
        strength=Strength.STRONG,
        name="PixelHelperActor",
        evidence="x",
        names_alone=False,
    )
    agreeing = Route(
        origin="write", strength=Strength.STRONG, name="Dungeon", evidence="y"
    )
    assert judge([disagreeing, TRANSCRIBED, agreeing]).confidence == AGREED


def test_one_strong_route_alone_is_the_second_band() -> None:
    verdict = judge([TRANSCRIBED])
    assert verdict.confidence == STRONG
    assert verdict.name == "Dungeon XP"


def test_the_write_inference_never_names_a_slot_on_its_own() -> None:
    # Measured over the corpus: what a write names is the container the value
    # was read from -- `save.UserInfo[0]` out of `OptionsList`, on a slot
    # holding the username. Printing that in a formula is a plausible wrong
    # answer where the bare number was honest.
    verdict = judge([written("OptionsList"), ENCLOSING])
    assert verdict.name is None
    assert verdict.confidence == WEAK


def test_a_weak_route_proposes_evidence_and_no_name() -> None:
    verdict = judge([ENCLOSING])
    assert verdict.verdict is Verdict.PROPOSED
    assert verdict.confidence == WEAK
    assert verdict.name is None


def test_no_route_at_all_is_unreachable() -> None:
    verdict = judge([])
    assert verdict.verdict is Verdict.UNREACHABLE
    assert verdict.confidence == 0.0
    assert verdict.name is None


def test_nothing_is_ever_confirmed_by_a_route() -> None:
    # Confirming is a person's act. A function that could return CONFIRMED is a
    # function that could bind a name nobody agreed to.
    for routes in ([], [ENCLOSING], [TRANSCRIBED], [TRANSCRIBED, written("Dungeon")]):
        assert judge(routes).verdict is not Verdict.CONFIRMED


def test_agreement_only_counts_between_routes_declared_independent() -> None:
    # Two routes reading the same evidence agree whatever their code looks
    # like, so independence is a declared list and not "they are different
    # functions". A new route corroborates nothing until somebody has checked.
    invented = Route(
        origin="a-new-route",
        strength=Strength.STRONG,
        name="Dungeon XP",
        evidence="somewhere",
    )
    assert not independent("idleon-efficiency", "a-new-route")
    assert judge([TRANSCRIBED, invented]).confidence == STRONG


def test_two_routes_from_the_same_origin_do_not_corroborate_each_other() -> None:
    assert not independent("write", "write")
    # And with nothing else beside them there is no name to take: what a write
    # names is not the slot, so a row reached only by writes is reached and
    # unnameable, which is `unreachable` with `constants` in its `tried` list --
    # not a proposal nobody can accept.
    assert judge([written("A"), written("B")]).verdict is Verdict.UNREACHABLE


def test_the_word_test_ignores_words_that_agree_with_everything() -> None:
    # Without this `BugInfo` and `RefineryInfo` agree on being information, and
    # three-letter words match each other by accident.
    assert not agree("Bug Info", "Refinery Info")
    assert not agree("the max own", "own max the")
    assert agree("Dungeon credits", "DungeonStuffsZ")


def test_a_row_nothing_reads_still_ranks_by_how_unsure_it_is() -> None:
    # Impact times uncertainty, with impact + 1. Measured on 1.20c, 98 of the
    # save atlas's 191 proposals are read by the corpus zero times: multiplying
    # by the bare count sends a third of the queue to score nought, where the
    # ordering says nothing at all.
    unread = Row("save slot", "a", None, Verdict.PROPOSED, WEAK, "", impact=0)
    sure = Row("save slot", "b", "x", Verdict.PROPOSED, AGREED, "", impact=0)
    assert unread.score > sure.score > 0


def test_impact_and_uncertainty_both_move_the_score() -> None:
    read_often = Row("save slot", "a", "x", Verdict.PROPOSED, STRONG, "", impact=30)
    read_once = Row("save slot", "b", "x", Verdict.PROPOSED, STRONG, "", impact=1)
    assert read_often.score > read_once.score


def test_the_tally_adds_up_to_every_row() -> None:
    rows = [
        Row("save slot", "a", "x", Verdict.CONFIRMED, 1.0, "hand"),
        Row("save slot", "b", "x", Verdict.PROPOSED, STRONG, "write"),
        Row("save slot", "c", "x", Verdict.REJECTED, 0.0, "hand"),
        Row("save slot", "d", None, Verdict.UNREACHABLE, 0.0, "", tried=("write",)),
    ]
    counted = tally("save slot", rows)
    assert counted.total == len(rows)
    assert (counted.confirmed, counted.proposed, counted.rejected) == (1, 1, 1)
    assert counted.unreachable == 1
    assert counted.bands == {STRONG: 1}
