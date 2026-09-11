"""A rule that draws says so, rather than being filtered out of the corpus.

The corpus is defined by shape -- a function that dispatches on a string, one
named rule per key -- and drawing code has that shape as readily as a bonus
does. `GrowImgInstREAL` names twenty-four easing curves the way `SkillStats`
names thirty-seven skill bonuses, and nothing in the code can tell them apart.

**Marked and not dropped**, because the boundary is not clean and a filter would
have to be right about it: `setAnimation` is what tells us a building is a shop.
A marked rule is still on the page and still cross-linked, and carries the one
sentence a reader needs to skip it; a dropped rule is invisible and the next
reader has no way to learn it was ever there.

Which functions those are is a judgement about what a rule is for, so it is a
hand-worked fact in `overrides/names/logic_kinds.toml` with its evidence, not a
set in the code.
"""

from __future__ import annotations

from idleonwikibot.core.logic.markdown import rule_section
from idleonwikibot.core.logic.report import Deciphered, presentation
from idleonwikibot.core.logic.rules import RuleRecord


def a_rule(draws: str = "") -> Deciphered:
    return Deciphered(
        function="GrowImgInstREAL",
        key="Bounce Out",
        formula="return growImageTo(e, 1, 1, s, Easing.bounceOut)",
        calls=[],
        state=[],
        size=60,
        draws=draws,
    )


class TestWhichFunctionsDraw:
    def test_they_come_from_the_overrides(self) -> None:
        marked = presentation()
        assert "GrowImgInstREAL" in marked
        assert "easing" in marked["GrowImgInstREAL"]

    def test_the_number_formatter_is_one_of_them(self) -> None:
        # Module:NumberFormater on the wiki is this same function, published
        # from `wiki/` as the page that formats numbers.
        assert "NotateNumber" in presentation()

    def test_a_rule_that_decides_something_is_not_one(self) -> None:
        # `playerfitsinshape.circle` measures the distance to another player and
        # answers yes or no. It is drawn from the geometry the renderer uses and
        # it decides what the game does, so it stays unmarked.
        assert "playerfitsinshape" not in presentation()

    def test_engine_code_is_not_marked_as_presentation(self) -> None:
        # `Oi.create` and `ne.createPolygon` are Stencyl's own and reach the
        # corpus because it is defined by shape. They are left exactly as they
        # are -- three rules of 1,578 -- and they are not presentation.
        marked = presentation()
        assert "create" not in marked
        assert "createPolygon" not in marked
        assert "mapToList" not in marked


class TestTheMarkReachesTheReader:
    def test_the_page_says_so_before_the_formula(self) -> None:
        # Before, not after. A reader told at the end that they were reading a
        # tween curve has already read it as a bonus.
        page = rule_section(a_rule("the game's animation easing curves"), {})
        assert "**Presentation:** the game's animation easing curves" in page
        assert page.index("**Presentation:**") < page.index("growImageTo")

    def test_an_ordinary_rule_says_nothing(self) -> None:
        assert "Presentation" not in rule_section(a_rule(), {})

    def test_the_console_rendering_says_so_too(self) -> None:
        assert "presentation: the game's animation easing curves" in a_rule(
            "the game's animation easing curves"
        ).render()


class TestASavedRuleKeepsIt:
    """An archived capture's reader needs it as much as a live one's, and the
    bundle the judgement was made against is gone by then."""

    def test_it_round_trips(self) -> None:
        record = RuleRecord(formula="return 1", draws="how a number is written")
        assert RuleRecord.from_json(record.to_json()).draws == "how a number is written"

    def test_an_unmarked_rule_writes_no_field(self) -> None:
        # Absent rather than empty on all but 41 of 1,578 rules. Every archived
        # capture predates the field, and writing it everywhere would report the
        # whole corpus as changed the next time anything compared two captures.
        assert "draws" not in RuleRecord(formula="return 1").to_json()

    def test_a_capture_written_before_the_field_reads_back_unmarked(self) -> None:
        assert RuleRecord.from_json({"formula": "return 1"}).draws == ""

    def test_a_rule_saved_as_bare_text_still_reads_back(self) -> None:
        # The archive's own 1.18 and 1.19 predate the record format entirely.
        assert RuleRecord.from_json("return 1").draws == ""
