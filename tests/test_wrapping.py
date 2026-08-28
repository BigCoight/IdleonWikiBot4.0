"""A rule shown whole carries one read of the game per line.

Showing a rule whole stopped the term matcher printing `* (1 +)` as a finding.
It did not make the change findable: `ArbitraryCode.KillPerKill` was 3,580
characters of unwrapped line to find the 80 that moved.
"""

from __future__ import annotations

import json

from idleonwikibot.diff.whole import mark
from idleonwikibot.diff.wrapping import reads_the_game, wrap
from idleonwikibot.paths import EXPORTED_ROOT


class TestWhatCountsAsOneThing:
    """The maintainer's three worked cases, which is what pins the rule."""

    def test_a_bonus_scaled_by_a_number_is_one_thing(self) -> None:
        line = "cache.DNSM.SailzArtiBonusL[25] = 2 * cache.DNSM.SailzArtiBonusL[25]"
        assert wrap(line) == line

    def test_a_bonus_divided_by_a_number_is_one_thing(self) -> None:
        # `/ 500` on a line of its own is not a mathematical object.
        assert wrap("cache.DNSM.HoleozDNm / 500") == "cache.DNSM.HoleozDNm / 500"

    def test_two_reads_multiplied_are_two_things(self) -> None:
        line = 'return max(0, save.Meals[0][73] - 75) * Summoning2("Bonus", t, 0)'
        assert wrap(line).splitlines() == [
            "return max(0, save.Meals[0][73] - 75)",
            '    * Summoning2("Bonus", t, 0)',
        ]

    def test_the_assignment_target_is_not_one_of_the_factors(self) -> None:
        # `X = 2 * X` is one bonus doubled. Counting the name on the left makes
        # it two reads and splits a statement that reads fine as one line.
        line = "save.Thing = 2 * save.Thing"
        assert wrap(line) == line

    def test_an_augmented_assignment_hides_its_target_too(self) -> None:
        line = 'cache.DNSM.HoleozDN += Holes("CosmoBonusQTY", 0, 0) / 100'
        assert wrap(line) == line


class TestWhatIsAReadOfTheGame:
    def test_a_save_or_cache_path_is(self) -> None:
        assert reads_the_game("save.Meals[0][73]")
        assert reads_the_game("cache.DNSM.KpKDumm")
        assert reads_the_game("CustomLists.AnvilProductionInfo[2]")

    def test_a_named_call_is(self) -> None:
        assert reads_the_game('RoyalG("StatueBon", 2, 0)')

    def test_arithmetic_is_not(self) -> None:
        assert not reads_the_game("max(1, floor(t / 4))")
        assert not reads_the_game("pow(2.8 + t / 3.55, t)")

    def test_the_language_and_the_engine_are_not(self) -> None:
        # `return (` and `if (` match anything shaped like a call, and an
        # engine cast says nothing about what is being cast.
        assert not reads_the_game("return (4 + t)")
        assert not reads_the_game("__cast(t, qb)")

    def test_a_name_nobody_has_classified_counts_as_a_read(self) -> None:
        # Fail towards splitting. A function the next patch introduces gets its
        # own line rather than being folded silently into another bonus.
        assert reads_the_game("SomethingTheGameAddedLater(3)")


class TestWhatIsLeftAlone:
    def test_a_rule_whose_lines_are_short_renders_exactly_as_today(self) -> None:
        body = "if x:\n    a = 1\nreturn save.Thing / 100"
        assert wrap(body) == body

    def test_half_a_statement_is_not_wrapped(self) -> None:
        # The renderer breaks a long `for` across lines, so a line can open a
        # bracket it does not close. Half a statement has no depth to measure.
        line = "for (r = a.engine * save.Thing * Talent(1, 9)"
        assert wrap(line) == line

    def test_a_sum_is_not_broken(self) -> None:
        # The compiler writes a sum as a right-nested chain that never returns
        # to depth zero, so there is nothing at the top level to break at.
        line = "return (1 + (Talent(1, 9) + (Companions(4) + save.Thing)))"
        assert wrap(line) == line


def test_wrapping_a_line_rebuilds_it_word_for_word() -> None:
    # The property that makes this a rewrapping rather than an edit, asserted
    # over every rule of the installed build rather than over an example.
    rules = json.loads(
        (EXPORTED_ROOT / "1.20a" / "logic" / "_rules.json").read_text(encoding="utf-8")
    )
    split = 0
    for rule in rules.values():
        for line in rule["formula"].splitlines():
            shown = wrap(line).splitlines()
            split += len(shown) > 1
            assert " ".join(one.strip() for one in shown) == " ".join(line.split())
    assert split > 300, "the wrapping should be reaching a few hundred lines"


def test_the_stored_rules_are_not_reformatted() -> None:
    # Decision 52. `_rules.json` is what the logic diff compares and it is
    # archived: reformatting it would make every capture taken before differ
    # from every one after, on every rule it touched, and a capture whose
    # bundle Steam has overwritten cannot be re-derived to undo it.
    path = EXPORTED_ROOT / "1.20a" / "logic" / "_rules.json"
    before = path.read_bytes()
    rules = json.loads(before.decode("utf-8"))
    for rule in rules.values():
        mark(rule["formula"], rule["formula"])
        wrap(rule["formula"])
    assert path.read_bytes() == before


def test_the_inserted_factor_is_the_only_line_marked() -> None:
    # The acceptance case, in miniature. `KillPerKill` gained one factor in
    # each branch of a ternary that repeats the whole product, and the
    # character diff answered with two fragments that are not expressions.
    factors = [
        "* (1 + Companions(14 = Rift Jocund))",
        "* (1 + Comp(168 = Crystal Glunko))",
        '* (1 + EtcBonus("96") / 100)',
    ]
    inserted = '* (1 + RoyalG("StatueBon", 2, 0) / 100)'
    before = "return max(1, Mainframe(4)) " + " ".join(factors)
    after = f"return max(1, Mainframe(4)) {factors[0]} {inserted} " + " ".join(factors[1:])
    rows = mark(before, after)
    changed = [row for row in rows if row.mark != " "]
    assert [row.mark for row in changed] == ["+"]
    assert changed[0].text.strip() == inserted


def test_a_compiler_rename_marks_no_line_at_all() -> None:
    # `o` became `_` between 1.19 and 1.20 and the game did nothing. Decision
    # 150 masked these for the term matcher; this path was built afterwards and
    # marked four lines of `DamageDealed.Max` for it -- 11 of the 34 changed
    # lines across the nine rules shown whole on that pair.
    before = (
        "for o in range(floor(save.FoodSlotsOwned)):\n"
        '    if "Blank" != save.EquipmentOrder[2][o]:\n'
        "        cache.DNSM.DDoTmap = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][o])]"
    )
    after = before.replace("[o]", "[_]").replace("for o in", "for _ in")
    assert [row.mark for row in mark(before, after)] == [" ", " ", " "]


def test_a_real_change_on_a_renamed_line_is_still_shown() -> None:
    # Masking must not swallow the line it happens to sit on: the temporary is
    # blanked for the match, and the rest of the line still has to differ for
    # the line to compare equal.
    before = "cache.DNSM.X = 10 * n.__cast(save.PixelHelperActor[26], pb)._GenINFO[107]"
    after = "cache.DNSM.X = 20 * n.__cast(save.PixelHelperActor[26], qb)._GenINFO[107]"
    assert [row.mark for row in mark(before, after)] == ["-", "+"]


def test_a_line_shown_as_unchanged_is_the_new_builds_own_text() -> None:
    # Two builds spell one temporary differently and the line is unchanged, so
    # only one of the two spellings can be printed. The new one is the version a
    # reader can look up against the bundle on their disk.
    before = "return max(1, o) * (1 + StampBonus('a') / 100)"
    after = "return max(1, _) * (1 + StampBonus('a') / 100)"
    rows = mark(before, after)
    assert [row.mark for row in rows] == [" "]
    assert "max(1, _)" in rows[0].text
