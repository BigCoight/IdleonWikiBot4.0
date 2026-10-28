"""The canonical tree: one spelling for code that means the same."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon, canonical, text
from idleonwikibot.core.logic.canonical_render import drawn


def tree(source: str) -> Canon:
    """The canonical tree of the one statement in ``source``."""
    parsed = parse(source.encode())
    statement = parsed.root_node.named_children[0]
    node = statement.named_children[0] if statement.type == "expression_statement" else statement
    return canonical(node)


def same(left: str, right: str) -> bool:
    return tree(left).digest == tree(right).digest


def test_a_rebuild_renaming_the_minified_receivers_is_the_same_code() -> None:
    # The minifier renames every receiver on every build; a pattern that saw
    # `m.` would break on the next one.
    assert same(
        'm._customBlock_ResearchStuff("Grid_Bonus",69,0)+c.randomFloat()',
        'x._customBlock_ResearchStuff("Grid_Bonus",69,0)+u.randomFloat()',
    )


def test_both_spellings_of_a_game_attribute_are_one_name() -> None:
    assert same('a.engine.getGameAttribute("Dream")[2]', "b.engine.gameAttributes.h.Dream[2]")
    assert text(tree('a.engine.getGameAttribute("Dream")[2]')) == "Dream[2]"


def test_a_comparison_faces_one_way() -> None:
    assert same("P<5", "5>P")
    assert same("P<=5", "5>=P")
    assert not same("P<5", "P>5")


def test_numeric_sums_and_products_are_sorted() -> None:
    assert same("a+b*c", "c*b+a")


def test_a_concatenation_keeps_its_order() -> None:
    # `+` is also concatenation: sorting it would make "CogSm"+x+y the same
    # code as x+"CogSm"+y, which builds a different item name.
    assert not same('"CogSm"+x+y', 'x+"CogSm"+y')


def test_conversions_and_the_integer_cast_are_transparent() -> None:
    assert same("c.asNumber(h.string(x))", "x")
    assert same("t[0|i]", "t[i]")


def test_an_engine_alias_and_a_value_read_on_the_next_line_are_removed() -> None:
    assert same(
        "s=a.engine,i=Math.floor(Math.min(2,c.randomFloat())),s.gameAttributes.h.Tier=i",
        "a.engine.gameAttributes.h.Tier=Math.floor(Math.min(2,c.randomFloat()))",
    )


def test_a_local_read_twice_stays() -> None:
    # Moving it into both reads would run its random draw twice.
    canon = tree("i=c.randomFloat(),x=i,y=i")
    assert text(canon) == "i = random.randomFloat(), x = i, y = i"


def test_a_value_read_inside_a_loop_body_is_not_moved_into_it() -> None:
    # The loop runs its body many times; the value was computed once.
    canon = tree("{i=c.randomFloat();for(d=0;9>d;)x=i}")
    assert "i = random.randomFloat()" in text(canon)


def test_a_loop_initializer_reads_an_alias_the_loop_assigns_again() -> None:
    # The initializer runs once, before the loop assigns the local again.
    canon = tree('{t=a.engine,i=t.getGameAttribute("BossInfo")[1][1];for(t.gameAttributes.h.BossHP=i,i=0;100>i;)i++}')
    assert "for (BossHP = BossInfo[1][1], i = 0;" in text(canon)


def test_a_module_the_code_never_assigns_is_the_engine() -> None:
    assert text(tree('D.contains(t,"x")')) == 'engine.contains(t, "x")'


def test_a_local_holding_a_list_is_not_taken_for_a_module() -> None:
    assert "e.splice(1, 0)" in text(tree("{e=f();e.splice(1,0);g(e)}"))


def test_every_node_spans_the_code_it_came_from() -> None:
    source = "x=c.asNumber(a.engine.getGameAttribute(\"AnvilPAstats\")[2])"
    canon = tree(source)
    value = canon.children[1]
    # The conversion is transparent, but its node still covers the whole call,
    # so a click on `c.asNumber(...)` finds it.
    assert source[value.start : value.end] == source[2:]


def test_drawing_keeps_a_flipped_comparison_the_right_way_round() -> None:
    # The bundle wrote `e<r`; drawn in source order it must not read `e > r`.
    assert drawn(tree("e<r")).text == "r > e"


def test_drawing_puts_sorted_operands_back_in_the_bundle_order() -> None:
    assert drawn(tree("zz+aa")).text == "zz + aa"


def test_drawn_spans_nest_and_the_innermost_is_the_leaf() -> None:
    picture = drawn(tree("f(5>P)"))
    innermost = min(
        (span for span in picture.spans if span[0] <= picture.text.index("P") < span[1]),
        key=lambda span: span[1] - span[0],
    )
    assert innermost[2].label == "P"


def test_a_sum_on_a_concatenations_right_stays_a_sum() -> None:
    # `"" + (400 + x)` is the text of a number; flattened it would be "400"
    # followed by x, and a pattern for the first would match the second.
    assert not same('""+(400+x)', '""+400+x')
