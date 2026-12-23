"""The checks that read the code around a bonus's reads, on stats and readable code cut to one shape each."""

from __future__ import annotations

import pytest

from idleonwikibot.core.bonuses.code_checks import (
    NEVER_ROLLED,
    OTHER_INDEX,
    SHORT_GROUP,
    WRITTEN,
    WRONG_STEP,
    GroupReach,
    enclosing,
    missing_events,
    never_rolled,
    other_index,
    short_groups,
    text_groups,
    written_multipliers,
    wrong_steps,
)
from idleonwikibot.core.bonuses.game_code import GameCode
from idleonwikibot.core.bonuses.unread_rows import Unnamed
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.models.overrides.names.text_groups import EventRead, TextGroup
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant

PARCHMENT = 'RoyalG("ArmoryUpgBonus", 39, 0)'
CHANCE = "there is a $% chance to get DOUBLE!"


def _grant(term: str, text: str, key: str = "a", stacks: str = "added", group: str = "") -> StatBonusGrant:
    return StatBonusGrant(repository="OneRepo", key=key, name=key, term=term, text=text, stacks=[stacks], group=group)


def _stat(rule: str, *grants: StatBonusGrant, includes: tuple[str, ...] = ()) -> StatBonus:
    return StatBonus(id=rule, grants=list(grants), includes=list(includes))


def _double(drop: str) -> GameCode:
    return GameCode({"RoyalG.ParchmentDouble": f"return {PARCHMENT} / 100", "Events.Kill": f'DropSomething("RGenh", {drop}, 0)',
                     "Events.Screen": 'StringTools.replace(text, "$", str(100 * RoyalG("ParchmentDouble", 0, 0)))'})


DOUBLED = [_stat("RoyalG.ParchmentDouble", _grant("RoyalG('ArmoryUpgBonus', 39, 0)", CHANCE))]


def test_a_chance_only_floored_is_reported_and_the_screen_that_shows_it_is_no_roll() -> None:
    found = never_rolled(DOUBLED, _double('floor(1 + RoyalG("ParchmentDouble", 0, 0))'))
    assert [one.kind for one in found] == [NEVER_ROLLED]


@pytest.mark.parametrize("drop", [
    'floor(1 + RoyalG("ParchmentDouble", 0, 0) + randomFloat())',
    'if randomFloat() < RoyalG("ParchmentDouble", 0, 0) then 2 else 1',
    'floor(10 * RoyalG("ParchmentDouble", 0, 0))',
])
def test_a_chance_rolled_or_used_otherwise_is_not_reported(drop: str) -> None:
    assert never_rolled(DOUBLED, _double(drop)) == []


def test_a_chance_no_code_applies_is_left_to_the_unread_check() -> None:
    code = _double("1")
    assert never_rolled(DOUBLED, code) == []


CELLS = "+{% for every 10 combined LVs of all Cells!"


def _steps(formula: str) -> list[tuple[str, tuple[float, ...]]]:
    stats = [_stat("Jelly.DMG", _grant("Jelly('Upg', 32, 0)", CELLS, stacks="multiplier"))]
    return [(one.kind, one.values) for one in wrong_steps(stats, GameCode({"Jelly.DMG": formula}))]


def test_a_step_other_than_the_text_s_is_reported_with_both() -> None:
    read = 'Jelly("Upg", 32, 0) * floor(Jelly("CellLV_tot", 0, 0) / {})'
    assert _steps(f"return (1 + {read.format(100)} / 100)") == [(WRONG_STEP, (10, 100))]
    assert _steps(f"return (1 + {read.format(10)} / 100)") == []


def test_another_term_s_step_is_not_the_row_s() -> None:
    assert _steps('return (1 + (Jelly("Upg", 32, 0) + Jelly("Upg", 8, 0) * floor(LV / 100)) / 100)') == []


def test_a_written_multiplier_summed_with_others_is_reported_and_a_mark_s_is_not() -> None:
    stats = [_stat("Win", _grant("One(1)", "All Bonuses are 1.25x Bigger!", "lantern", "percent group", "Win@1"),
                   _grant("One(2)", "+{% and a 1.10x bonus", "marked", "percent group", "Win@1"),
                   _grant("One(3)", "1.50x Loot", "alone", "percent"))]
    assert [(one.kind, one.key, one.reaches) for one in written_multipliers(stats)] == [(WRITTEN, "lantern", ("marked",))]


CAVERNS = TextGroup(name="caverns", says="from caverns", but="except", members=["Well", "Harp"], through=["All"], evidence="cut")


def test_a_row_short_of_its_group_names_the_stats_it_misses() -> None:
    stats = [_stat("Well", _grant("One(1)", "+{% Resources from Caverns")), _stat("Harp")]
    assert [(one.kind, one.reaches) for one in short_groups(stats, [CAVERNS])] == [(SHORT_GROUP, ("Harp",))]


def test_a_group_reached_whole_or_named_with_an_exception_agrees() -> None:
    whole = _grant("One(1)", "+{% Resources from Caverns")
    but = _grant("One(2)", "+{% Resources from Caverns, except the Harp", "b")
    assert short_groups([_stat("Well", whole, but), _stat("Harp", whole)], [CAVERNS]) == []


def test_rows_read_only_in_the_stat_that_feeds_a_group_are_that_stat_s_one_finding() -> None:
    rows = [_grant(f"One({at})", "+{% Resources from Caverns", str(at)) for at in range(3)]
    found = short_groups([_stat("All", *rows), _stat("Well", includes=("All",)), _stat("Harp")], [CAVERNS])
    assert [(one.repository, one.key, one.reaches) for one in found] == [("StatBonusRepo", "All", ("Harp",))]


EVENTS = TextGroup(
    name="caverns", says="from caverns", named={"Harp": "the Harp"}, members=["Well", "Harp", "Jar", "Lost"], through=["All"], evidence="cut",
    event=[EventRead(member="Jar", reached_by="All", code="All() * Jar()"), EventRead(member="Lost", code="min(1, Lost())")],
)


def test_an_exception_the_text_names_is_no_miss_and_an_event_s_reads_count() -> None:
    row = _grant("One(1)", "+{% Resources from Caverns, except the Harp")
    stats = [_stat("All", row), _stat("Well", includes=("All",)), _stat("Harp"), _stat("Jar"), _stat("Lost", includes=("All",))]
    assert [one.reaches for one in short_groups(stats, [EVENTS])] == [("Lost",)]


def test_a_page_lists_the_members_a_text_s_group_reaches_and_misses() -> None:
    held = GroupReach.of_build([_stat("Well"), _stat("Harp"), _stat("Jar"), _stat("Lost")], [EVENTS])
    assert held.lines("+{% Resources from Caverns", ["Well"]) == ["caverns: reaches Well; does not reach Harp, Jar, Lost"]
    assert held.lines("+{% Coins", ["Well"]) == []


def test_an_event_a_group_describes_must_be_in_the_build() -> None:
    assert missing_events([EVENTS], GameCode({"Event": "x = min(1, Lost())"})) == ["caverns: All() * Jar()"]


def test_a_group_naming_no_stat_of_the_build_refuses() -> None:
    with pytest.raises(ValueError, match="Harp"):
        short_groups([_stat("Well")], [CAVERNS])


def test_every_group_has_members_and_its_evidence() -> None:
    assert all(len(one.members) > 1 and one.evidence for one in text_groups())


SAFFRON = _stat("Sushi.NewSushiInstaMoney", _grant("Sushi('Upg', 22, 0)", "{ hours of Fuel", "Saffron"))


@pytest.mark.parametrize(("text", "reported"), [
    ("When a sushi is created, it instantly gives { minutes of Bucks", True),
    ("When a sushi is created, it instantly unlocks Bucks", False),
    ("{ more plates", False),
])
def test_a_row_no_call_names_is_reported_where_a_rule_of_its_words_reads_another(text: str, reported: bool) -> None:
    found = other_index([SAFFRON], [Unnamed("OneRepo", "Quickpay", text)])
    assert [(one.kind, one.reaches) for one in found] == ([(OTHER_INDEX, ("Saffron",))] if reported else [])


def test_brackets_around_a_place_are_named_from_the_innermost() -> None:
    text = 'x = min(50, floor(1 + (a + "(" + b)))'
    assert [name for name, _ in enclosing(text, text.index("b)"))] == ["", "floor", "min"]


def test_each_kind_has_a_note() -> None:
    stats = [_stat("Well", _grant("One(1)", "+{% Resources from Caverns")), _stat("Harp")]
    assert "Harp" in mismatch_note(short_groups(stats, [CAVERNS])[0])
    found = never_rolled(DOUBLED, _double('floor(1 + RoyalG("ParchmentDouble", 0, 0))'))
    assert "100%" in mismatch_note(found[0])
    assert "Saffron" in mismatch_note(other_index([SAFFRON], [Unnamed("OneRepo", "Q", "a new sushi instantly gives {")])[0])
