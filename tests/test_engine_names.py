"""Tests for printing the engine's minified classes as what the bundle says.

The whole point is that nothing here is inferred: the Haxe compiler writes
``c.__name__ = "com.stencyl.behavior.Script"`` into the bundle, so a letter's
meaning is read rather than guessed. What needs testing hardest is the refusal
-- eleven of ``u``'s sites are an ordinary temporary that happens to be spelled
``u``, and a rule keyed on the letter would rename those too.
"""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.logic.engine_names import engine_classes
from idleonwikibot.core.logic.rewrite import Rewriter


def rewrite(source: str, function: str = "_customBlock_Demo") -> str:
    """Rewrite one function's body, with the class table read off the same source."""
    raw = source.encode()
    tree = parse(raw)
    return Rewriter(raw, engine=engine_classes(tree, raw)).rewrite(_body(tree, raw, function)).text


def _body(tree: Tree, raw: bytes, function: str) -> Node:
    """The statement block of ``r.<function> = function (...) { ... }``."""
    del raw
    for definition in find_definitions(tree):
        if definition.name == function:
            return definition.body
    raise AssertionError(f"no definition named {function}")


#: A miniature bundle: one module scope registering the classes the way the
#: real one does, plus a rule to rewrite. Small enough to read, same shape.
def bundle(body: str, extra: str = "") -> str:
    return (
        "(function () {"
        'var c = function () {}; A["com.stencyl.behavior.Script"] = c;'
        'c.__name__ = "com.stencyl.behavior.Script";'
        'var D = function () {}; D.__name__ = "com.stencyl.utils.Utils";'
        'var l = function () { this.h = Object.create(null); };'
        'l.__name__ = "haxe.ds.StringMap";'
        'var y = function () {}; y.__name__ = "StringTools";'
        'var n = function () {}; n.__name__ = "js.Boot";'
        f"{extra}"
        f"r._customBlock_Demo = function (e, t, i) {{{body}}};"
        "})()"
    )


def rule(body: str, extra: str = "") -> str:
    return rewrite(bundle(body, extra))


class TestTheClassTable:
    def test_a_class_is_read_from_its_own_registration(self) -> None:
        table = engine_classes(*_parsed(bundle("return 1;")))
        assert table.qualified["c"] == "com.stencyl.behavior.Script"
        assert table.qualified["l"] == "haxe.ds.StringMap"

    def test_a_letter_registered_twice_is_dropped_not_resolved(self) -> None:
        # It has never happened -- 1,075 classes on 1.20a, no collisions -- and
        # if a build does it, "this letter means two things" is a finding rather
        # than something to pick a winner for.
        source = (
            b'(function () { var q = 1; q.__name__ = "A.One";'
            b'q.__name__ = "B.Two"; })()'
        )
        assert "q" not in engine_classes(parse(source), source).qualified


class TestWhatEachReceiverBecomes:
    def test_the_script_helper_loses_its_receiver(self) -> None:
        # `c` is a module namespace, not a value the formula computes, so
        # `c.randomInt(1, 6)` means `randomInt(1, 6)` and nothing is lost.
        assert rule("return c.randomInt(1, 6);") == "return randomInt(1, 6)"

    def test_every_other_class_keeps_a_name(self) -> None:
        # Unqualified, `replace(...)` reads as a piece of Idleon and would be
        # listed as one in the rule's Uses line.
        assert rule('return y.replace(t, "a", "b");') == 'return StringTools.replace(t, "a", "b")'

    def test_a_constructor_says_what_it_makes(self) -> None:
        assert rule("return new l();") == "return new StringMap()"

    def test_the_haxe_cast_goes_and_its_value_stays(self) -> None:
        # Decision 61 left `js.Boot` unnamed and, with it, 415 sites of
        # `n.__cast(x, T)`. Naming the receiver was the wrong question: the cast
        # is the compiler proving a type to itself and its value is the whole of
        # what it means, so it is dropped rather than qualified. `js.Boot` is
        # still not named -- there is nothing left of it to name.
        assert rule("return n.__cast(t, i);") == "return t"

    def test_a_bare_member_of_the_script_helper_keeps_a_qualifier(self) -> None:
        # A *call* drops the receiver; a plain member must not, or `mpx` would
        # read as a variable the formula had set.
        assert rule("return c.mpx;") == "return Script.mpx"


class TestTheRefusal:
    def test_a_local_of_the_same_letter_is_not_the_class(self) -> None:
        # The measured case: eleven of `u`'s forty-seven sites in the real
        # corpus are an ordinary temporary. Keying on the letter would have
        # renamed those too.
        assert rule("var y = e; return y.replace(1);") == "return e.replace(1)"

    def test_a_parameter_of_the_same_letter_is_not_the_class(self) -> None:
        source = bundle("return 1;", extra="r._other = function (c) { return c.foo(); };")
        assert rewrite(source, "_other") == "return c.foo()"

    def test_a_method_on_a_computed_value_is_left_alone(self) -> None:
        # `t.getAnimation()` is an actor the rule fetched, not a namespace.
        # Stripping the receiver would turn it into what looks like a function.
        assert rule("return t.getAnimation();") == "return t.getAnimation()"


class TestTheTwoSettledReadings:
    def test_contains_is_a_membership_test(self) -> None:
        # Proved by reading the bundle's own `Utils.contains`: a loop comparing
        # each element and returning a boolean.
        assert rule("return D.contains(i, t);") == "return t in i"

    def test_a_negated_contains_says_not_in(self) -> None:
        # `!t in i` is a different claim -- the `!` binds to the left operand.
        assert rule("return !D.contains(i, t);") == "return t not in i"

    def test_map_count_is_a_length(self) -> None:
        assert rule("return D.mapCount(t);") == "return len(t)"

    def test_a_utility_with_no_settled_reading_keeps_its_call(self) -> None:
        # "Some collection operation happened" is not worth a sentence, and
        # guessing which kind is how a wrong name gets in.
        assert rule('return D.mapContainsValue(t, "x");') == 'return Utils.mapContainsValue(t, "x")'


class TestWhatReachesTheUsesLine:
    def test_an_engine_call_is_not_recorded_as_a_rule_this_one_uses(self) -> None:
        # `randomInt` is the engine's own machinery. Listing it beside
        # `Summoning` and `CardBonus` says the rule reaches a piece of Idleon
        # that does not exist -- the mistake `call` and `keys` were excluded for.
        raw = bundle("return c.randomInt(1, 6) + D.contains(i, t);").encode()
        tree = parse(raw)
        engine = engine_classes(tree, raw)
        body = _body(tree, raw, "_customBlock_Demo")
        assert Rewriter(raw, engine=engine).rewrite(body).calls == set()


def _parsed(source: str) -> tuple[Tree, bytes]:
    raw = source.encode()
    return parse(raw), raw


class TestAValueTheCompilerWroteAsStatements:
    """A comma list used as a *value* is control flow, and now reads as one."""

    def test_a_returned_ternary_with_statement_arms_becomes_if_else(self) -> None:
        # `return x ? (a, b, v) : w` printed statements after the word `then`,
        # inside a bracket opened on the `return` line and closed several lines
        # below it. 11 rules on 1.20b, and it is where every surviving
        # `cache.DNSM = cache.DNSM` lived: a statement stranded inside an
        # expression never reaches the peephole that drops one.
        out = rule("return t < 1 ? (i = 2, c.randomInt(i, 9)) : 5;")
        assert out.splitlines()[0] == "if t < 1:"
        assert "then (" not in out
        assert out.splitlines()[-1] == "    return 5"

    def test_each_arm_keeps_its_own_statements_and_its_own_return(self) -> None:
        # The rewriter splits; folding `i = 2` into the return is the peephole's
        # job and happens after, so what is asserted here is the split alone.
        out = rule("return t < 1 ? (i = 2, i) : (i = 3, i);")
        assert out.splitlines() == [
            "if t < 1:",
            "    i = 2",
            "    return i",
            "else:",
            "    i = 3",
            "    return i",
        ]

    def test_an_or_in_statement_position_is_the_guard_it_is(self) -> None:
        # Decision 51 turned `a && b` in statement position into `if a:` and left
        # its negation, so a memoisation guard printed a line ending on a bare
        # `or` with its block below it -- four rules on 1.20b.
        out = rule("t.b || (t.b = 1);")
        assert out.startswith("if not ")
        assert not out.rstrip().endswith(" or")

    def test_the_cast_is_dropped_and_the_behaviour_names_the_field(self) -> None:
        out = rule('return n.__cast(t.behaviors.getBehavior("ActorEvents_713"), i)._GenINFO;')
        assert out == "return t.ActorEvents_713._GenINFO"
