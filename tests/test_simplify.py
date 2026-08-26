"""Tests for the statement-level peephole that collapses minifier scaffolding.

Each test is a statement about one transform, fed the kind of text the rewriter
emits. The pass must never change meaning, so the awkward cases -- a counter still
read in the body, a value used twice -- are pinned as things it declines to touch.
"""

from __future__ import annotations

from idleonwikibot.logic.simplify import simplify


class TestContainerAlias:
    def test_an_alias_is_folded_into_its_target(self) -> None:
        assert simplify("e = save.DNSM\ne.Field = 5") == "save.DNSM.Field = 5"

    def test_an_alias_is_folded_at_every_use(self) -> None:
        text = "e = save.DNSM\ne.A = 1\ne.B = 2"
        assert simplify(text) == "save.DNSM.A = 1\nsave.DNSM.B = 2"

    def test_an_alias_reassigned_to_a_value_ends(self) -> None:
        # `e = save.DNSM` aliases; `e = Talent(3) + 1` reassigns it to a computed
        # value, so the alias stops and `e` is no longer read as the container.
        # (Used twice below so the adjacent-collapse pass leaves it in place.)
        text = "e = save.DNSM\ne = Talent(3) + 1\nsave.Y = e + e"
        assert simplify(text) == "e = Talent(3) + 1\nsave.Y = e + e"

    def test_an_alias_does_not_leak_out_of_its_block(self) -> None:
        # Set inside the `if`, `e` must not be substituted after it.
        text = "if save.X > 0:\n    e = save.DNSM\n    e.A = 1\ne = 5"
        assert simplify(text) == "if save.X > 0:\n    save.DNSM.A = 1\ne = 5"


class TestLoopIdiom:
    def test_a_counted_loop_becomes_a_range(self) -> None:
        text = "for (i = 0; i < 9):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == "for s in range(9):\n    save.X[s] = 1"

    def test_an_inclusive_bound_adds_one(self) -> None:
        text = "for (i = 0; i <= 5):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == "for s in range(5 + 1):\n    save.X[s] = 1"

    def test_an_expression_bound_is_kept(self) -> None:
        text = "for (i = 0; i < save.Meals[0].length):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == "for s in range(save.Meals[0].length):\n    save.X[s] = 1"

    def test_a_chained_init_hoists_its_container_half(self) -> None:
        text = "for (i = save.DNSM.Calc = 0; i < 9):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "save.DNSM.Calc = 0\nfor s in range(9):\n    save.X[s] = 1"
        )

    def test_a_preceding_chained_init_is_adopted(self) -> None:
        text = "i = save.DNSM.Calc = 0\nfor (i < 9):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "save.DNSM.Calc = 0\nfor s in range(9):\n    save.X[s] = 1"
        )

    def test_a_counter_still_read_in_the_body_is_not_a_plain_loop(self) -> None:
        # Turning this into a range would drop the `i` the body needs, so it is
        # left as it was rather than quietly changed.
        text = "for (i = 0; i < 9):\n    s = i++\n    save.X = i"
        assert simplify(text).startswith("for (")


class TestChainedAssignment:
    def test_a_standalone_chain_splits_into_plain_assignments(self) -> None:
        assert simplify("i = save.X.Field = 0") == "i = 0\nsave.X.Field = 0"


class TestAdjacentCollapse:
    def test_an_intermediate_read_next_is_folded_in(self) -> None:
        # The collapse brackets what it folds in, so that `x * s` cannot become
        # `x * a + b`; when the fold lands on a whole right-hand side those
        # brackets wrap everything and the shorthand pass then removes them.
        assert simplify("s = 1 + Talent(2)\nsave.X = s") == "save.X = 1 + Talent(2)"

    def test_a_bare_value_needs_no_brackets(self) -> None:
        assert simplify("s = Talent(2)\nsave.X = s") == "save.X = Talent(2)"

    def test_a_value_read_twice_is_left_alone(self) -> None:
        # Folding would evaluate the expression twice; leave it in its temporary.
        text = "s = 1 + Talent(2)\nsave.Y = s + s"
        assert simplify(text) == text

    def test_a_counter_step_is_not_collapsed(self) -> None:
        # `s = i++` has a side effect and belongs to the loop idiom, not here.
        text = "for (Cond):\n    s = i++\n    save.X = s"
        assert "s = i++" in simplify(text)


class TestSelfAssignment:
    def test_a_self_assignment_is_dropped(self) -> None:
        text = "save.DNSM = save.DNSM\nsave.DNSM.Field = 5"
        assert simplify(text) == "save.DNSM.Field = 5"


class TestPassThrough:
    def test_a_clean_single_line_rule_is_returned_unchanged(self) -> None:
        text = 'return 1 + StampBonus("QuestExp") / 100'
        assert simplify(text) == text

    def test_a_clean_multi_line_rule_is_returned_unchanged(self) -> None:
        text = "if save.X > 5:\n    return 1\nreturn 0"
        assert simplify(text) == text


class TestPropertyGuards:
    """`hasOwnProperty` read as the question it asks, which is not always the same one.

    On an ordinary container it asks whether a key is there. On the developer's
    cache it asks whether a value has been worked out yet -- 55 of the corpus's
    65 guarded rules -- and rendering that as a membership test is technically
    correct and tells the reader the wrong thing (decision 65).
    """

    def test_a_guard_on_a_save_container_is_a_membership_test(self) -> None:
        text = 'if Object.prototype.hasOwnProperty.call(save.TimeAway, "Daily"):\n    x = 1'
        assert simplify(text) == 'if "Daily" in save.TimeAway:\n    x = 1'

    def test_a_negated_guard_on_a_save_container_is_an_absence_test(self) -> None:
        text = 'if !Object.prototype.hasOwnProperty.call(save.TimeAway, "Daily"):\n    x = 1'
        assert simplify(text) == 'if "Daily" not in save.TimeAway:\n    x = 1'

    def test_a_negated_guard_on_the_cache_is_a_cache_miss(self) -> None:
        text = 'if !Object.prototype.hasOwnProperty.call(cache.DNSM, "AtomBonCalc1"):\n    x = 1'
        assert simplify(text) == "if cache.DNSM.AtomBonCalc1 is not set:\n    x = 1"

    def test_a_guard_on_the_cache_is_a_cache_hit(self) -> None:
        text = 'if Object.prototype.hasOwnProperty.call(cache.DNSM, "Prices"):\n    x = 1'
        assert simplify(text) == "if cache.DNSM.Prices is set:\n    x = 1"

    def test_the_guard_names_the_path_the_body_writes_to(self) -> None:
        # Guard and body have to name the same thing, or the reader has to work
        # out that `"AtomBonCalc1" in cache.DNSM` and `cache.DNSM.AtomBonCalc1`
        # are the same place.
        text = (
            'if !Object.prototype.hasOwnProperty.call(cache.DNSM, "AtomBonCalc1"):\n'
            "    cache.DNSM.AtomBonCalc1 = 0"
        )
        assert simplify(text).splitlines()[0] == "if cache.DNSM.AtomBonCalc1 is not set:"

    def test_a_computed_key_keeps_its_subscript(self) -> None:
        text = 'if !Object.prototype.hasOwnProperty.call(cache.DNSM, str(i)):\n    x = 1'
        assert simplify(text) == "if cache.DNSM[str(i)] is not set:\n    x = 1"

    def test_a_key_that_is_not_an_identifier_keeps_its_subscript(self) -> None:
        text = 'if !Object.prototype.hasOwnProperty.call(cache.DNSM, "5secDN"):\n    x = 1'
        assert simplify(text) == 'if cache.DNSM["5secDN"] is not set:\n    x = 1'

    def test_the_container_is_resolved_before_the_question_is_asked(self) -> None:
        # This is why the guard is read here and not at the parse tree: the
        # compiler parks the container in a temporary, so at the tree the
        # container is `e` and there is no way to tell a cache from a save.
        text = 'e = cache.DNSM\nif !Object.prototype.hasOwnProperty.call(e, "A"):\n    e.A = 0'
        assert simplify(text) == "if cache.DNSM.A is not set:\n    cache.DNSM.A = 0"

    def test_an_unresolved_container_gets_the_membership_form(self) -> None:
        # `i` is an input, not a container this pass can name. Claiming it is a
        # cache would be a guess; the membership test is what is actually known.
        text = 'if Object.prototype.hasOwnProperty.call(i, "RooTotalShiny"):\n    x = 1'
        assert simplify(text) == 'if "RooTotalShiny" in i:\n    x = 1'

    def test_a_guard_inside_a_larger_expression_is_still_read(self) -> None:
        text = 'return if Object.prototype.hasOwnProperty.call(save.KRbest, t) then 1 else 0'
        assert simplify(text) == "return if t in save.KRbest then 1 else 0"

    def test_two_guards_on_one_line_are_both_read(self) -> None:
        text = (
            'if Object.prototype.hasOwnProperty.call(save.A, "x") '
            'and !Object.prototype.hasOwnProperty.call(cache.DNSM, "y"):\n    z = 1'
        )
        assert simplify(text) == 'if "x" in save.A and cache.DNSM.y is not set:\n    z = 1'
