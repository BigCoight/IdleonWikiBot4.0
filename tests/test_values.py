"""Tests for evaluating a rule both ways and comparing the answers.

The three checkers before this one ask whether the page still *says* what the
game says. None of them can see a precedence error: ``a + b * c`` and
``(a + b) * c`` hold the same names, the same numbers and the same operators.

Most of this file is the proof that the check has teeth. A checker that passes
everything is worth nothing, so each kind of mistake it exists to find is made
on purpose here and the check has to catch it -- and the two rewrites that are
*not* mistakes have to come back clean.
"""

from __future__ import annotations

import random

import pytest

from idleonwikibot.core.extract.locate import parse as parse_js
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.report import RENAME, Decipherer
from idleonwikibot.core.tools.checks.against_bare_values import _LABEL, _returned, compare
from idleonwikibot.core.tools.checks.value_bundle import Names, convert, engine_classes
from idleonwikibot.core.tools.checks.value_eval import evaluate, leaves, signature
from idleonwikibot.core.tools.checks.value_page import Unsupported, parse


def agrees(one: str, two: str) -> bool:
    return compare(parse(one), parse(two), random.Random(11)) is None


def bundle_name(source: str, engine: str = "") -> str:
    """What the checker calls the read in one JavaScript expression.

    ``engine`` is whatever class registration the expression's receivers need
    -- ``u.__name__ = "FirebaseStorage";`` -- because what a minified letter
    means is read off the bundle rather than assumed about it.
    """
    text = f"{engine}function f(){{return {source};}}".encode()
    root = parse_js(text).root_node
    body = root.named_children[-1].child_by_field_name("body")
    assert body is not None
    returned = body.named_children[0].named_children[0]
    names = Names(classes=engine_classes(root, text))
    return signature(convert(returned, text, names))


#: The registrations the tests below need, in the shape the bundle writes them.
ENGINE = (
    'u.__name__ = "FirebaseStorage";'
    'D.__name__ = "com.stencyl.utils.Utils";'
    'c.__name__ = "com.stencyl.behavior.Script";'
)


def page_name(text: str) -> str:
    """What the checker calls the same read, written the page's way."""
    return signature(parse(text))


class TestTheCheckCatchesTheMistakesItIsFor:
    """Each of these is a rewrite that keeps every name, number and operator."""

    def test_a_precedence_error(self) -> None:
        assert not agrees("a + b * c", "(a + b) * c")

    def test_a_comparison_the_wrong_way_round(self) -> None:
        # The de-yoda pass flips `9 > i` to `i < 9`. Flipping it without
        # turning the operator round is the mistake that pass could make.
        assert not agrees("x < 9", "9 < x")

    def test_an_operator_swapped(self) -> None:
        assert not agrees("a * b", "a + b")

    def test_a_factor_dropped(self) -> None:
        assert not agrees("a * b * c", "a * b")

    def test_a_divisor_that_moved(self) -> None:
        # The bracket-flattening decision turns on exactly this: `1 + (A + B)
        # / 100` is not `1 + A + B / 100`, and the sum's own bracket stays.
        assert not agrees("1 + (a + b) / 100", "1 + a + b / 100")

    def test_a_branch_swapped(self) -> None:
        assert not agrees("if c then a else b", "if c then b else a")

    def test_a_negation_dropped(self) -> None:
        assert not agrees("if not c then a else b", "if c then a else b")


class TestTheCheckAcceptsWhatIsReallyTheSame:
    """The other half: a checker that fails everything is worth as little."""

    def test_a_reordered_sum(self) -> None:
        assert agrees("1 + (a + b) / 100", "1 + (b + a) / 100")

    def test_a_bracket_that_changes_nothing(self) -> None:
        assert agrees("a * (b * c)", "(a * b) * c")

    def test_a_comparison_flipped_properly(self) -> None:
        assert agrees("9 > x", "x < 9")

    def test_an_identity_removed(self) -> None:
        assert agrees("a * 1", "a")


class TestTheTwoSidesSpellAReadTheSameWay:
    """One read has to have one name, or the two sides draw two numbers for it.

    Each pair here is a convention the page's renderer already declares
    (`logic.rewrite_idioms`), taught to the bundle side so the same read gets
    the same name. **Every one is followed by the case it must still keep
    apart**: a convention that quietly merges two different reads would make
    the two implementations agree about a mistake, which is the one failure
    this whole comparison exists to prevent.
    """

    def test_an_empty_string_added_is_the_pages_str(self) -> None:
        assert bundle_name('"" + t') == page_name("str(t)")

    def test_a_concatenation_with_real_text_is_not_a_cast(self) -> None:
        # `"StampA" + n` builds an item id and is a different read from `n`.
        # Treating every `+` on a string as a cast would collapse the two.
        assert bundle_name('"StampA" + t') != page_name("str(t)")

    def test_a_method_call_keeps_what_it_was_called_on(self) -> None:
        assert bundle_name(
            'a.engine.getGameAttribute("Holes")[0].shout(1)'
        ) == page_name("save.Holes[0].shout(1)")

    def test_two_receivers_are_two_reads(self) -> None:
        # Dropping the receiver is what made `shout(x)` on one actor and
        # `shout(x)` on another the same read, and 25 of those the same read
        # as every other `shout` in the corpus.
        assert bundle_name(
            'a.engine.getGameAttribute("Holes")[0].shout(1)'
        ) != bundle_name('a.engine.getGameAttribute("Holes")[1].shout(1)')

    def test_an_indexof_against_the_sentinel_is_a_membership_test(self) -> None:
        assert bundle_name(
            'a.engine.getGameAttribute("DungUpg")[2].indexOf(t) != -1'
        ) == page_name("t in save.DungUpg[2]")

    def test_the_sentinel_test_the_other_way_round_is_negated(self) -> None:
        assert bundle_name(
            'a.engine.getGameAttribute("DungUpg")[2].indexOf(t) == -1'
        ) == page_name("t not in save.DungUpg[2]")

    def test_an_indexof_used_as_a_position_stays_a_position(self) -> None:
        # `x.indexOf(y) > 5` asks *where* something is, not whether it is
        # there, and 38 of the corpus's 46 `.indexOf` sites use the answer as
        # a subscript. Reading those as membership would compare a boolean
        # against a slot number.
        assert "indexOf" in bundle_name(
            'a.engine.getGameAttribute("DungUpg")[2].indexOf(t) > 5'
        )

    def test_a_prefix_test_needs_a_receiver_that_is_provably_text(self) -> None:
        # `== 0` is "starts with" for a string and "is the first element" for
        # an array. Only the two shapes that prove text -- a literal and the
        # compiler's `"" + x` cast -- may read as `startswith`.
        assert bundle_name('("" + t).indexOf("a") == 0') == page_name(
            'str(t).startswith("a")'
        )
        assert "startswith" not in bundle_name(
            'a.engine.getGameAttribute("DungUpg")[2].indexOf(t) == 0'
        )


class TestTheGuardTheCompilerHasOneSpellingFor:
    """`hasOwnProperty(x, k)` asks two different questions and the page says so.

    Of the developer's own cache it asks whether a value has been worked out
    yet -- decision 65's `is set`; of anything else it asks whether the key is
    there, which is membership. `logic.guards` splits it on the container, and
    this side has to split it the same way or one guard gets two names.
    """

    def test_a_guard_on_the_cache_is_the_pages_cache_probe(self) -> None:
        assert bundle_name(
            'Object.prototype.hasOwnProperty.call('
            'a.engine.getGameAttribute("DNSM").h, "AtomBonCalc1")'
        ) == page_name("cache.DNSM.AtomBonCalc1 is set")

    def test_a_guard_on_a_shipped_table_is_a_membership_test(self) -> None:
        assert bundle_name(
            'Object.prototype.hasOwnProperty.call('
            'a.engine.getGameAttribute("CustomMaps").h.NonAFKscreens.h, "" + t)'
        ) == page_name("str(t) in CustomMaps.NonAFKscreens")

    def test_a_guard_on_a_local_keeps_the_caches_spelling(self) -> None:
        # A bare name is the shape the compiler most often parks a container
        # in, and only the statement runner's alias table can say what it
        # holds. Answering the question here from a name that has not been
        # followed yet made 21 rules disagree about which slot they meant.
        assert "probe(" in bundle_name(
            'Object.prototype.hasOwnProperty.call(e.h, "AtomBonCalc1")'
        )


class TestTheCacheKeepsTheNameTheSiteUsed:
    def test_both_spellings_of_the_cache_survive(self) -> None:
        # The game reads the developer's cache under two attribute names and
        # the page prints whichever the site was written with -- 132 sites use
        # the long one. It costs one slot being counted as two where a rule
        # writes it under one name and reads it under the other; both sides pay
        # that identically, so what the comparison asks is unaffected.
        assert bundle_name(
            'a.engine.getGameAttribute("DNSM").h.X'
        ) == page_name("cache.DNSM.X")
        assert bundle_name(
            'a.engine.getGameAttribute("DummyNumbersStatManager").h.X'
        ) == page_name("cache.DummyNumbersStatManager.X")


class TestTheEngineClassesTheBundleNames:
    """The bundle registers each minified letter; both sides have to read it.

    `logic.engine_names` reads the same `X.__name__ = "..."` lines for the
    page. They are read again here rather than shared, so that a wrong answer
    about what a receiver is called cannot be the *same* wrong answer on both
    sides.
    """

    def test_a_registered_class_is_named_the_way_the_page_names_it(self) -> None:
        assert bundle_name('u.getServerVarLoad("A_MineCost")', ENGINE) == page_name(
            'FirebaseStorage.getServerVarLoad("A_MineCost")'
        )

    def test_the_script_helpers_receiver_comes_off(self) -> None:
        # Its members are the game's own scripting verbs and its name is a
        # module, so `c.randomInt(1, 6)` is `randomInt(1, 6)` on the page.
        assert bundle_name("c.randomInt(1, 6)", ENGINE) == page_name("randomInt(1, 6)")

    def test_utils_contains_is_the_pages_membership_word(self) -> None:
        assert bundle_name(
            'D.contains(a.engine.getGameAttribute("DungUpg")[2], t)', ENGINE
        ) == page_name("t in save.DungUpg[2]")

    def test_a_letter_the_bundle_does_not_register_keeps_its_receiver(self) -> None:
        # The load-bearing half. `t` is a rule's own input, not a class, and
        # dropping it made `t.indexOf("Crystal")` the same read as every other
        # `.indexOf` in the corpus -- one value drawn for 46 different
        # questions.
        assert bundle_name('t.indexOf("Crystal")', ENGINE) == page_name(
            't.indexOf("Crystal")'
        )

    def test_a_letter_registered_under_two_names_is_not_resolved(self) -> None:
        # "This letter means two things here" is a finding, not something to
        # pick a winner for. It has never happened; the alternative is a
        # confident wrong name for every receiver spelled with it.
        twice = 'u.__name__ = "FirebaseStorage";u.__name__ = "StringTools";'
        assert bundle_name('u.getServerVarLoad("X")', twice) == page_name(
            'u.getServerVarLoad("X")'
        )


class TestThePageLanguage:
    def test_a_ternary_is_a_value(self) -> None:
        assert parse("if a then 1 else 2")[0] == "if"

    def test_a_membership_list_is_not_one_bracketed_value(self) -> None:
        # `t in (9, 11, 26)` is the membership fold's spelling.
        node = parse("t in (9, 11, 26)")
        assert node[0] == "in"
        assert node[2][0] == "list"
        assert len(node[2][1]) == 3

    def test_a_cache_probe_parses_both_ways(self) -> None:
        assert parse("cache.DNSM.K is set")[0] == "probe"
        assert parse("cache.DNSM.K is not set")[0] == "not"

    def test_a_read_is_named_by_its_whole_path(self) -> None:
        assert signature(parse("save.Spelunk[5][floor(t)]")) == (
            "save.Spelunk[5][floor(t)]"
        )

    def test_arithmetic_is_computed_rather_than_read(self) -> None:
        # `floor` is the page's own arithmetic; `save.X` is the game's.
        found: set[str] = set()
        leaves(parse("floor(save.X[0] / 2)"), found)
        assert found == {"save.X[0]"}

    def test_something_it_was_not_taught_says_so(self) -> None:
        with pytest.raises(Unsupported):
            parse("a ?? b")


class TestEvaluation:
    def test_a_read_takes_its_value_from_the_environment(self) -> None:
        assert evaluate(parse("save.X[0] * 2"), {"save.X[0]": 3.0}) == 6.0

    def test_round_goes_the_way_the_game_rounds(self) -> None:
        # JavaScript's `Math.round` takes .5 upwards, which Python's `round`
        # does not: it takes .5 to the even number.
        assert evaluate(parse("round(2.5)"), {}) == 3.0
        assert evaluate(parse("round(3.5)"), {}) == 4.0


class TestTheInstalledCorpus:
    @pytest.mark.slow
    def test_no_rule_computes_something_different(
        self, real_decipherer: Decipherer | None
    ) -> None:
        """Every rule that is one returned expression, evaluated both ways.

        The examples above prove the check can catch a mistake; this is the
        check actually being run. A rule it cannot evaluate -- because the page
        shows several statements, or because a read is spelled one way here and
        another there -- is *not* counted as agreeing, which is why the count
        is asserted as well as the disagreements.
        """
        if real_decipherer is None:
            pytest.skip("the game is not installed")
        source = load_bundle().data
        names = Names(
            RENAME, engine_classes(real_decipherer.tree.root_node, source)
        )
        rng = random.Random(20260829)
        agreed = 0
        differing = []
        for function, _count in real_decipherer.names():
            for branch in real_decipherer.keys(function):
                expression = _returned(branch.body)
                if expression is None:
                    continue
                rendered = real_decipherer.decipher(function, branch.key).formula
                if not rendered.startswith("return ") or "\n" in rendered.strip():
                    continue
                bare = _LABEL.sub(lambda one: one.group(1), rendered)
                try:
                    bundle = convert(expression, source, names)
                    page = parse(bare.removeprefix("return ").strip())
                except (Unsupported, RecursionError):
                    continue
                here: set[str] = set()
                there: set[str] = set()
                leaves(page, here)
                leaves(bundle, there)
                if here != there:
                    continue
                found = compare(page, bundle, rng)
                if found is None:
                    agreed += 1
                else:
                    differing.append(f"{function}.{branch.key}: {found}")
        assert not differing, differing[:10]
        assert agreed > 600, f"only {agreed} rules could be checked at all"
