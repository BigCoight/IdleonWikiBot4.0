"""Running a rule that is more than one expression.

Every test here is a statement about a defect that was actually found while
building this, on a fragment small enough to read. Three of them -- the chained
assignment, the alias, and the comma-separated `return` -- each turned dozens of
rules from "the two sides disagree" into "the two sides agree", and each would
turn back into a silent wrong answer if the behaviour regressed.
"""

from __future__ import annotations

import random
from typing import Any

import pytest

from idleonwikibot.core.extract.locate import parse as parse_js
from idleonwikibot.core.tools.checks.statement_bundle import read as bundle_statements
from idleonwikibot.core.tools.checks.statement_page import read as page_statements
from idleonwikibot.core.tools.checks.statements import Budget, Draws, Store, run
from idleonwikibot.core.tools.checks.value_bundle import Names
from idleonwikibot.core.tools.checks.value_eval import Undecidable
from idleonwikibot.core.tools.checks.value_page import Unsupported


def store(seed: int = 1) -> Store:
    return Store(Draws(random.Random(seed)))


def page(text: str, seed: int = 1) -> Any:
    return run(page_statements(text), store(seed), Budget())


def bundle(source: str, seed: int = 1) -> Any:
    """Run the body of ``function f(){...}``, written as JavaScript."""
    text = f"function f(){{{source}}}".encode()
    tree = parse_js(text)
    body = tree.root_node.named_children[0].child_by_field_name("body")
    assert body is not None
    return run(bundle_statements(body, text, Names()), store(seed), Budget())


# -- the page ------------------------------------------------------


def test_a_counted_loop_runs_its_body_that_many_times() -> None:
    assert page("total = 0\nfor i in range(4):\n    total += 2\nreturn total") == 8.0


def test_a_break_leaves_the_loop_and_not_the_rule() -> None:
    assert page(
        "total = 0\nfor i in range(9):\n    if i > 2:\n        break\n"
        "    total += 1\nreturn total"
    ) == 3.0


def test_elif_and_else_belong_to_the_if_above_them() -> None:
    text = "if 0 > 1:\n    x = 1\nelif 2 > 1:\n    x = 2\nelse:\n    x = 3\nreturn x"
    assert page(text) == 2.0


def test_a_loop_over_something_other_than_a_range_is_refused() -> None:
    # The 41 rules whose loop the renderer could not put in the counted shape
    # are left for their own task. Reading one here would mean inventing a
    # bound, which is the one thing a loop must not have invented.
    with pytest.raises(Unsupported, match="not over a range"):
        page_statements("for x in save.Holes:\n    y = 1\nreturn y")


def test_a_while_runs_until_its_condition_stops_holding() -> None:
    # The 31 loops the range idiom could not count state their bound as a
    # condition. No construct is added to the runner: this becomes the same
    # `loop` a `for ... in range` does, with nothing to set up and no step.
    assert page("i = 0\nwhile i < 4:\n    i += 1\nreturn i") == 4.0


def test_a_while_that_never_stops_spends_the_budget() -> None:
    # The point of the guard above. A `while` whose condition nothing in the
    # body moves has no bound, and the honest answer is that the rule could not
    # be run -- not a number reached by giving up part way.
    with pytest.raises(Undecidable, match="statements"):
        page("i = 0\nwhile i < 4:\n    x = 1\nreturn i")


def test_a_span_note_is_not_part_of_the_bound() -> None:
    # A span note reads `# walks save.X[0..2]` after a loop header, to say which
    # slots it reaches. It is a reader's annotation, like `33 = Bravery`, and
    # left on it stops 10 rules being read at all.
    assert page(
        "total = 0\nfor i in range(3): # walks save.X[0..2]\n"
        "    total += 2\nreturn total"
    ) == 6.0


def test_a_rule_that_never_returns_is_undecidable_and_not_zero() -> None:
    with pytest.raises(Undecidable, match="without returning"):
        page("x = 1")


# -- the bundle ----------------------------------------------------


def test_a_returned_comma_expression_runs_everything_before_the_last() -> None:
    # The compiler collapses a whole function body into one `return a, b, c`.
    # Converting it as an expression drops every assignment before the last
    # comma; measured while it did, 61 of 148 runnable rules "disagreed", every
    # one because a cache the page filled in was never written on this side.
    assert bundle("return x = 2, y = 3, x + y;") == 5.0


def test_a_chained_assignment_is_worth_the_value_and_not_the_target() -> None:
    # `s = (x = 0)` is worth 0. Returning the target instead made the outer name
    # an alias of `x`, so a loop counter and the total it was accumulating
    # shared one slot and the rule came out one short.
    assert bundle("var t = 0; for (s = t = 0; 4 > s;) e = s++, t += 2; return t;") == 8.0


def test_a_local_holding_a_container_names_the_container() -> None:
    # `e = getGameAttribute("DNSM"), e.h.X = 5` is the page's
    # `cache.DNSM.X = 5`. Keyed by their own spellings they are two slots, and
    # the page's later read of it would draw a random number here.
    assert (
        bundle(
            'e = a.engine.getGameAttribute("DNSM"), e.h.Total = 5;'
            'return a.engine.getGameAttribute("DNSM").h.Total;'
        )
        == 5.0
    )


def test_a_field_assignment_is_a_copy_and_not_an_alias() -> None:
    # The other half of the rule above. `e.h.X = t` puts a number in a field; if
    # that were treated as an alias, the next write to the field would land on
    # `t` instead and the field would keep the first value for good.
    assert (
        bundle(
            'e = a.engine.getGameAttribute("DNSM"), t = 1, e.h.X = t, t = 9, e.h.X = 2;'
            'return a.engine.getGameAttribute("DNSM").h.X;'
        )
        == 2.0
    )


def test_a_postfix_step_is_worth_the_value_before_it_stepped() -> None:
    assert bundle("s = 0; e = s++; return e * 10 + s;") == 1.0


def test_guarded_assignment_is_a_branch() -> None:
    # `a && (b = 1)` is how the compiler writes a conditional assignment. Run as
    # an expression it assigns nothing at all.
    assert bundle("x = 0; 1 && (x = 7); return x;") == 7.0
    assert bundle("x = 0; 0 && (x = 7); return x;") == 0.0


def test_work_in_an_if_condition_happens_before_the_branch() -> None:
    assert bundle("if ((t = 5, t > 1)) { return t; } return 0;") == 5.0


def test_hasownproperty_is_the_pages_is_set() -> None:
    # The page renders the cache probe as `X is set`; the bundle asks
    # `Object.prototype.hasOwnProperty.call(e.h, "X")`. Two spellings of one
    # question, and without this the bundle draws a number for a call named
    # `call`.
    source = (
        'e = a.engine.getGameAttribute("DNSM");'
        'if (Object.prototype.hasOwnProperty.call(e.h, "Total")) { return 1; }'
        "return 0;"
    )
    assert bundle(source) == 0.0


def test_a_membership_test_names_the_slot_it_actually_reached() -> None:
    # A membership test is a read -- the container is opaque to both sides --
    # and a read has to name the slot the loop had reached. Spelled without
    # resolving its subscripts it carried the loop variable's own name, so the
    # page's `index` and the bundle's `_` were two different questions about
    # one slot.
    here = store()
    run(
        page_statements(
            'total = 0@for index in range(2):@'
            '    if "T" in save.Order[round(1 + index)]:@'
            '        total += 1@return total'.replace("@", chr(10))
        ),
        here,
        Budget(),
    )
    assert here.asked >= {'"T" in save.Order[1]', '"T" in save.Order[2]'}


# -- the two together ----------------------------------------------


def test_both_sides_see_the_same_value_for_the_same_read() -> None:
    # The basis of the whole comparison. Neither side enumerates its reads in
    # advance -- which slot a loop touches depends on how far it has got -- so
    # they share one table of drawn values instead.
    draws = Draws(random.Random(4))
    here, there = Store(draws), Store(draws)
    left = run(page_statements("return save.Holes[3]"), here, Budget())
    right = run(
        bundle_statements(
            parse_js(b'function f(){return a.engine.getGameAttribute("Holes")[3];}')
            .root_node.named_children[0]
            .child_by_field_name("body"),  # type: ignore[arg-type]
            b'function f(){return a.engine.getGameAttribute("Holes")[3];}',
            Names(),
        ),
        there,
        Budget(),
    )
    assert left == right
    assert here.asked == there.asked == {"save.Holes[3]"}


def test_a_loop_bound_that_is_not_real_spends_the_budget() -> None:
    # A rule looping on a drawn number can run away. Reported as unrunnable
    # rather than as an answer, because an answer this did not compute is the
    # plausible wrong value that costs more than an error.
    with pytest.raises(Undecidable, match="statements"):
        run(
            page_statements("x = 0\nfor i in range(9999):\n    x += 1\nreturn x"),
            store(),
            Budget(50),
        )


def test_a_number_spelled_as_text_is_a_number_to_arithmetic() -> None:
    # The game's own tables spell most numbers as strings and every read for
    # arithmetic goes through `asNumber`, which the bundle converter strips.
    assert page('return 2 * "3"') == 6.0


def test_a_number_spelled_as_text_is_equal_to_the_number() -> None:
    # `"1" == 1` is true in JavaScript and false in Python, and the compiled
    # game uses `==`. Getting this wrong sent `Holes.BuildCost` down the wrong
    # branch: it returned 50 where the game returned 6.
    assert page('return if "1" == 1 then 1 else 0') == 1.0
    assert page('return if "x" == 1 then 1 else 0') == 0.0
