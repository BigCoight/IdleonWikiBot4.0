"""Tests for the statement-level peephole that collapses minifier scaffolding.

Each test is a statement about one transform, fed the kind of text the rewriter
emits. The pass must never change meaning, so the awkward cases -- a counter still
read in the body, a value used twice -- are pinned as things it declines to touch.
"""

from __future__ import annotations

from idleonwikibot.core.logic.blocks import _parse, _render, negated
from idleonwikibot.core.logic.guards import property_guards
from idleonwikibot.core.logic.simplify import rename_hoists, simplify
from idleonwikibot.core.logic.simplify_hoists import _overwritten_path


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

    def test_an_alias_reassigned_after_its_block_ends_there(self) -> None:
        # Set inside the `if`, `e` is still the cache after it -- `var` is
        # function-scoped. What stops the substitution below is the `e = 5`:
        # the name has been given a value that is not a container, so the alias
        # ends there and the line stays.
        text = "if save.X > 0:\n    e = save.DNSM\n    e.A = 1\ne = 5"
        assert simplify(text) == "if save.X > 0:\n    save.DNSM.A = 1\ne = 5"


class TestLoopIdiom:
    """The `range` conversion.

    Each of these ends in an indexed save read, and the span pass resolves those
    to the slots the loop walks -- `save.X[s]` under `range(9)` is
    `save.X[0..8]`. The body is what these say about the conversion, and the span
    is a statement
    about the same loop from `tests/test_spans.py`.

    The counter is not whichever letter the compiler happened to number its
    locals with: it reads `index`. What these tests say about the conversion --
    the bound,
    the hoisted initialiser, the counter that is still read and so blocks it --
    is unchanged, and only the counter's spelling moved. The rename has its own
    tests below.
    """

    def test_a_counted_loop_becomes_a_range(self) -> None:
        text = "for (i = 0; i < 9):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "for index in range(9): # walks save.X[0..8]\n    save.X[index] = 1"
        )

    def test_an_inclusive_bound_adds_one(self) -> None:
        text = "for (i = 0; i <= 5):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "for index in range(5 + 1): # walks save.X[0..5]\n    save.X[index] = 1"
        )

    def test_an_expression_bound_is_kept(self) -> None:
        text = "for (i = 0; i < save.Meals[0].length):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "for index in range(save.Meals[0].length):"
            " # walks save.X[0..save.Meals[0].length - 1]\n"
            "    save.X[index] = 1"
        )

    def test_a_chained_init_hoists_its_container_half(self) -> None:
        text = "for (i = save.DNSM.Calc = 0; i < 9):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "save.DNSM.Calc = 0\n"
            "for index in range(9): # walks save.X[0..8]\n"
            "    save.X[index] = 1"
        )

    def test_a_preceding_chained_init_is_adopted(self) -> None:
        text = "i = save.DNSM.Calc = 0\nfor (i < 9):\n    s = i++\n    save.X[s] = 1"
        assert simplify(text) == (
            "save.DNSM.Calc = 0\n"
            "for index in range(9): # walks save.X[0..8]\n"
            "    save.X[index] = 1"
        )

    def test_an_uncounted_loop_states_its_bound_as_a_condition(self) -> None:
        # `for (cond):` names no variable and walks no sequence, and the page
        # it ends up on claims to be Python-shaped. What the compiler wrote is
        # a loop that runs while a condition holds, so that is what it says.
        assert "while save.X > 0:" in simplify("for (save.X > 0):\n    save.X = 1")

    def test_a_header_with_a_clause_left_in_it_is_not_called_a_while(self) -> None:
        # The initialiser hoist takes every one in this corpus, so nothing
        # reaches the rename carrying a `;`. One that did would be a loop with
        # work in its header, and `while` would be a claim about it this cannot
        # make -- so it keeps the compiler's spelling, where it is visible.
        text = "for (i = 0; i < 9):\n    s = i++\n    save.X = i"
        assert simplify(text).startswith("for (")

    def test_a_counter_still_read_in_the_body_is_not_a_plain_loop(self) -> None:
        # Turning this into a range would drop the `i` the body needs, so it is
        # left as it was rather than quietly changed.
        text = "for (i = 0; i < 9):\n    s = i++\n    save.X = i"
        assert simplify(text).startswith("for (")


class TestACounterIsNamed:
    """A compiler letter is not a name, and a loop counter is the
    one place this package can supply a real one without guessing.

    Everywhere else, inventing a name would be claiming to know what a value
    means. Here the meaning is exhaustive and comes from the `for` itself: a
    counter over `range(N)` is an index into whatever the body subscripts, and
    `index` says so. 182 of the corpus's 227 range loops read better for it;
    the letters `s`, `r`, `i` and `t` carried no information at all. The other
    45 keep their letter, because something after the loop still reads it or
    the body writes it -- and where the body writes it, `index` would be a
    promise about what the name holds that the rule itself breaks.
    """

    def test_a_counter_reads_as_an_index(self) -> None:
        text = "for s in range(4):\n    save.X[s] = 1"
        assert simplify(text).startswith("for index in range(4):")

    def test_a_second_loop_is_numbered_rather_than_reused(self) -> None:
        # Numbered across the rule, not per nesting level. Two loops sharing
        # the name would read as one thing being counted twice.
        text = (
            "for s in range(4):\n"
            "    for i in range(3):\n"
            "        save.X[s] = save.Y[i]"
        )
        rendered = simplify(text)
        assert "for index in range(4):" in rendered
        assert "for index2 in range(3):" in rendered
        assert "save.X[index] = save.Y[index2]" in rendered

    def test_a_counter_read_after_its_loop_keeps_its_name(self) -> None:
        # The rename is local to the loop. A counter the following statements
        # still read is not the loop's to rename, and renaming only the header
        # would leave the read below pointing at nothing.
        text = "for s in range(4):\n    save.X[s] = 1\nsave.Z = s"
        assert "for s in range(4):" in simplify(text)
        assert simplify(text).endswith("save.Z = s")

    def test_a_loop_the_range_idiom_could_not_read_is_left_alone(self) -> None:
        # No range means no proof the letter is an index, so there is nothing
        # to claim and the letter stays.
        text = "for (s < 4):\n    save.X[s] = 1\n    o = s++"
        assert "s" in simplify(text)
        assert "index" not in simplify(text)


class TestChainedAssignment:
    def test_a_standalone_chain_splits_into_plain_assignments(self) -> None:
        assert simplify("i = save.X.Field = 0") == "i = 0\nsave.X.Field = 0"

    def test_a_chain_whose_value_steps_steps_once(self) -> None:
        # `this._DN5 = i = t++` in the Lab's chip rotation. Written as two
        # lines each holding `t++` it stepped `t` twice.
        assert simplify("this._DN5 = i = t++") == "i = t++\nthis._DN5 = i"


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

    def test_an_alias_in_a_condition_keeps_its_own_name_on_the_left(self) -> None:
        # `ArbitraryCode.CardChanceDaily`. A comma sequence inside a block
        # header carries an assignment along with the reads, and the header is
        # de-aliased whole -- so the alias went into its own target and the page
        # said `save.AFKtarget = save.AFKtarget`. A target is a place; the reads
        # around it still resolve.
        text = (
            "if _ = save.AFKtarget, _ in save.Map:\n"
            "    _ = save.AFKtarget\n"
            "    return save.Map[_]"
        )
        assert simplify(text) == (
            "if temp = save.AFKtarget, temp in save.Map:\n"
            "    return save.Map[save.AFKtarget]"
        )

    def test_a_path_target_is_still_de_aliased(self) -> None:
        # Only a *bare* name being written is protected. `e.Field = 5` is the
        # case the whole pass exists for, and guarding it too would undo it.
        assert simplify("e = save.DNSM\ne.Field = 5") == "save.DNSM.Field = 5"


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
    correct and tells the reader the wrong thing.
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


class TestAnInitialiserHoistedOutOfAHeader:
    """The peephole's side of the hoist.

    The rewriter lifts a `for`'s initialisers above the loop, so what
    arrives here is several ordinary statements followed by a one-line header.
    What the peephole had to learn is that the counter's own initialiser is no
    longer the line immediately above the loop.
    """

    def test_the_counter_init_is_found_past_unrelated_statements(self) -> None:
        # `for (t = e++, cache.DNSM.K = t, s = 0, t = len(X); s < t; )` hoists to
        # four lines, and `s = 0` lands third of them. Looking only at the line
        # above would leave a dead `s = 0` beside a `range` that has already
        # absorbed it.
        text = "s = 0\ncache.DNSM.K = 1\nfor (s < 4):\n    o = s++\n    save.Y = o"
        assert simplify(text) == (
            "cache.DNSM.K = 1\nfor index in range(4):\n    save.Y = index"
        )

    def test_the_scan_stops_at_a_statement_that_reads_the_counter(self) -> None:
        # If something between the initialiser and the loop reads the counter,
        # the initialiser is load-bearing where it stands and is left alone.
        # (`s + s` rather than a single use, so the adjacent collapse -- which
        # runs after this, by which time the loop no longer needs `s` -- also
        # declines and the line is still there to assert on.)
        text = "s = 0\nsave.Z = s + s\nfor (s < 4):\n    o = s++\n    save.Y = o"
        assert simplify(text).startswith("s = 0\nsave.Z = s + s\n")

    def test_an_unrelated_assignment_above_a_loop_is_not_adopted(self) -> None:
        text = "cache.DNSM.K = 0\nfor (s < 4):\n    o = s++\n    save.Y = o"
        assert simplify(text).startswith("cache.DNSM.K = 0\n")


class TestTheCollapseWillNotStrandAName:
    """A fold removes the line that set the name, so nothing may still read it."""

    def test_a_name_read_after_the_fold_is_not_folded(self) -> None:
        # `_ = []` … `e = _` … `cache.X = _`. Folding the first would store the
        # value `_` held four lines earlier. Measured on `Spelunk.ShopUpgBonus`,
        # which is where this arrived once the header parsed properly.
        text = "_ = []\ne = _\ncache.DNSM.X = _"
        # Spelled out rather than asserted equal to the input: the scratch
        # register is renamed on the way out, so identity would now fail for a
        # reason that has nothing to do with the fold this pins.
        assert simplify(text) == "temp = []\ne = temp\ncache.DNSM.X = temp"

    def test_a_name_overwritten_after_the_fold_is_still_folded(self) -> None:
        # The compiler reuses two-letter names constantly. Once `o` is written
        # again without being read, everything after is a different value and
        # the first job is finished.
        text = "o = len(save.A)\nsave.X = o\no = len(save.B)\nsave.Y = o"
        assert simplify(text) == "save.X = len(save.A)\nsave.Y = len(save.B)"

    def test_a_block_that_reads_the_name_blocks_the_fold(self) -> None:
        # One use in a header is not one use in the block: the body would be
        # left holding a name nothing defines. The value is arithmetic rather
        # than a bare container path, or the de-alias pass claims it first and
        # substitutes it everywhere -- which is a different transform and a safe
        # one, since re-reading a container gives the same container.
        text = "s = save.A[0] + 1\nfor index in range(s):\n    save.Y = s"
        assert simplify(text) == text


def _lines(*statements: str) -> str:
    """A rule body from its statements, so no fixture has to spell an escape."""
    return "\n".join(statements)


class TestADeadRepeat:
    """The compiler sets one scratch name twice in a row, and the second is dead.

    The name is read twice in each fixture, so the collapse pass leaves it
    standing and what is under test is the repeat and nothing else.
    """

    def test_an_identical_assignment_just_before_is_dropped(self) -> None:
        # `_ = str(save.UserInfo[0])` twice running. 23 such lines across 1.20b
        # once the Haxe cast around the use was gone and the inliner stopped
        # swallowing the first of them.
        body = _lines(
            "_ = str(save.UserInfo[0])",
            "_ = str(save.UserInfo[0])",
            "return save.A[_] + save.B[_]",
        )
        assert simplify(body) == _lines(
            "temp = str(save.UserInfo[0])", "return save.A[temp] + save.B[temp]"
        )

    def test_a_repeat_of_something_that_writes_is_kept(self) -> None:
        # A `_customBlock_` call writes to the game's own cache, so a second one
        # is a second write, and dropping it would be dropping that.
        body = _lines(
            's = Summoning("VaultUpgBonus", 5, 0)',
            's = Summoning("VaultUpgBonus", 5, 0)',
            "return save.A[s] + save.B[s]",
        )
        assert simplify(body) == body

    def test_a_value_overwritten_before_it_is_read_is_dropped(self) -> None:
        # Not the same rule as the repeat above and worth its own line: the two
        # values differ, so this is not "said twice" -- it is a store nothing
        # ever sees, which is dead whatever the two values are. Only where the
        # right-hand side can be skipped; a call that writes to the game's cache
        # is kept, which the test above pins.
        body = _lines(
            "_ = str(save.UserInfo[0])",
            "_ = str(save.UserInfo[1])",
            "return save.A[_] + save.B[_]",
        )
        assert simplify(body) == _lines(
            "temp = str(save.UserInfo[1])", "return save.A[temp] + save.B[temp]"
        )


class TestALongReadSpelledOverAndOver:
    """`WeeklyBoss.TaskQTY` answers 17 of its 26 questions with the same 87
    characters and a different final index.

    The prefix is identical on every branch; the index is the only thing that
    differs and the only thing a reader is there to find. Named once at the
    top, each branch is `return PlayerDATABASE_entry.Lv0[1]`.

    Named after what it is made of -- an entry of `PlayerDATABASE` -- and
    nothing else. `chosen` or `this_player` would be a guess about meaning of
    exactly the kind of guess a name should not make.

    The refusals matter more than the fold, because a name lifted above a loop
    is one value standing for many.
    """

    def test_a_read_on_every_branch_is_named_once(self) -> None:
        text = _lines(
            "if t == 0:",
            "    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[1]",
            "if t == 1:",
            "    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[4]",
            "else:",
            "    return save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[9]",
        )
        out = simplify(text)
        assert out.startswith("PlayerDATABASE_entry = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]")
        assert "return PlayerDATABASE_entry.Lv0[1]" in out
        assert out.count("save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]") == 1

    def test_the_name_comes_from_the_container_it_starts_at(self) -> None:
        # Not from the last container the subscript consults on the way, which
        # is `OptionsListAccount` here and names the wrong thing entirely.
        out = simplify(
            _lines("save.A = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]", "save.B = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]", "save.C = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]")
        )
        assert out.startswith("PlayerDATABASE_entry = ")

    def test_a_read_that_changes_each_time_round_is_never_named_above_the_loop(
        self,
    ) -> None:
        # `Sailing.ArtifactChance` reads a different slot every iteration, so a
        # name at the top of the rule would be one value standing for many.
        text = _lines(
            "for index in range(4):",
            "    save.Out[0] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[1] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[2] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
        )
        assert not simplify(text).startswith("Sailing_entry")

    def test_but_it_is_named_inside_the_loop_body(self) -> None:
        # Within one iteration `index` is fixed and the read is the same read
        # every time it is spelled, so the name belongs at the top of the body.
        # Refusing it there as well was a guard answering a question nobody
        # had asked it.
        text = _lines(
            "for index in range(4):",
            "    save.Out[0] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[1] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[2] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
        )
        lines = simplify(text).splitlines()
        assert lines[0].startswith("for index in range")
        assert lines[1].strip().startswith("Sailing_entry = save.Sailing[3]")
        assert lines[1].startswith("    ")

    def test_a_body_that_assigns_a_name_the_read_mentions_is_refused_too(self) -> None:
        # The second guard, asked in the scope the hoist would land in. The
        # body steps `index` itself, so the read is not one value even within
        # a single iteration.
        text = _lines(
            "for i in range(4):",
            "    save.Out[0] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    index = index + 1",
            "    save.Out[1] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[2] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
        )
        assert "_entry" not in simplify(text)

    def test_a_write_to_the_container_still_refuses_a_hoist_inside_a_loop(self) -> None:
        # The container guard is asked about the whole rule, not the body: a
        # write after the loop still makes the read before it and the read
        # after it two different values.
        text = _lines(
            "for index in range(4):",
            "    save.Out[0] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[1] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "    save.Out[2] = save.Sailing[3][floor(cache.DNSM.SailzDNzzzz + index)]",
            "save.Sailing = 1",
        )
        assert "Sailing_entry" not in simplify(text)

    def test_a_read_whose_container_the_rule_writes_is_left_alone(self) -> None:
        # If the rule assigns into `save.Thing`, the read before the write and
        # the read after it are two different values.
        text = _lines(
            "a = save.ThingyThingyThing[floor(save.SomeOtherLongThing[2])]",
            "b = save.ThingyThingyThing[floor(save.SomeOtherLongThing[2])]",
            "save.ThingyThingyThing = 1",
            "c = save.ThingyThingyThing[floor(save.SomeOtherLongThing[2])]",
        )
        assert "_entry" not in simplify(text)

    def test_a_read_spelled_twice_is_not_yet_a_pattern(self) -> None:
        text = _lines("save.A = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]", "save.B = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]")
        assert "_entry" not in simplify(text)

    def test_a_short_read_is_shorter_than_a_name_for_it(self) -> None:
        text = _lines("a = save.X[0]", "b = save.X[0]", "c = save.X[0]")
        assert "_entry" not in simplify(text)


class TestWhatANameHasToBuyBack:
    """The threshold is characters saved, not how long the read is.

    A length threshold is true of one occurrence and false of forty-seven, and
    wrong the other way too: `save.AnvilPAstats[2]` is spelled 25 times and
    `AnvilPAstats_entry` is nearly as long as the read, so naming it saves nine
    characters and costs a reader a name to hold.
    """

    def test_a_read_barely_longer_than_its_name_is_refused_however_often_it_appears(
        self,
    ) -> None:
        # 20 characters against an 18-character name. Twenty-five of them save
        # nine characters between them.
        text = _lines(*[f"save.Out[{i}] = save.AnvilPAstats[2]" for i in range(25)])
        assert "_entry" not in simplify(text)

    def test_a_long_read_spelled_three_times_is_taken(self) -> None:
        # The case the pass exists for, and the one a threshold that scaled
        # with the read's length would refuse.
        text = _lines(
            *[
                f"save.Out[{i}] = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])]"
                for i in range(3)
            ]
        )
        assert simplify(text).startswith("PlayerDATABASE_entry = ")

    def test_a_short_read_spelled_often_enough_is_taken(self) -> None:
        # `ArbitraryCode.ChangeExistingPlayer` spells `save.DummyList[2]` 39
        # times. Seventeen characters, and it is worth naming at that count.
        text = _lines(*[f"save.Out[{i}] = save.DummyList[2]" for i in range(39)])
        assert simplify(text).startswith("DummyList_entry = save.DummyList[2]")


class TestTheUnitIsTheReadAndItsPureCall:
    def test_a_pure_call_around_the_read_comes_with_it(self) -> None:
        # `AFKcode.AnvilPA` spells `floor(save.AnvilPAselect[index])` sixteen
        # times. Naming the read alone hoists the inner characters and leaves
        # `floor(...)` written out sixteen times over.
        read = "floor(save.Anvil[floor(save.Chosen[2])])"
        text = _lines(*[f"save.Out[{i}] = {read}" for i in range(4)])
        out = simplify(text)
        assert out.startswith(f"Anvil_entry = {read}")
        assert "floor(" not in out.split("\n", 1)[1]

    def test_a_call_that_is_not_pure_is_left_outside(self) -> None:
        # A `_customBlock_` writes to the game's cache, so a name standing for
        # one of those would stand for a write.
        read = "save.Anvil[floor(save.Chosen[2])]"
        text = _lines(*[f"save.Out[{i}] = Summoning({read})" for i in range(4)])
        out = simplify(text)
        assert out.startswith(f"Anvil_entry = {read}")
        assert out.count("Summoning(") == 4

    def test_nested_reads_are_defined_innermost_first(self) -> None:
        # Two reads, one inside the other, and both spelled often enough on
        # their own. Written outermost first, the top line spells out a read
        # the line below it names, and uses a name before it exists.
        inner = "floor(save.AnvilSelect[floor(save.Chosen[2])])"
        outer = f"CustomLists.Prod[{inner}][1]"
        text = _lines(
            *[f"save.Out[{i}] = {outer}" for i in range(4)],
            *[f"save.Other[{i}] = {inner}" for i in range(4)],
        )
        lines = simplify(text).splitlines()
        assert lines[0] == f"AnvilSelect_entry = {inner}"
        assert lines[1] == "Prod_entry = CustomLists.Prod[AnvilSelect_entry][1]"


class TestANameTheReadItselfOffers:
    """A name written in the line being hoisted is read, not guessed at.

    `rename_hoists` runs after annotation because that is when the slot names
    exist: `simplify` sees `CustomLists.RANDOlist[54]` and the annotator turns
    it into `[54 = BaseBreedChance]` afterwards.
    """

    def test_a_confirmed_slot_name_beats_the_container(self) -> None:
        text = "RANDOlist_entry = CustomLists.RANDOlist[54 = BaseBreedChance][2]\nreturn RANDOlist_entry"
        out = rename_hoists(text)
        assert out.startswith("BaseBreedChance_entry = ")
        assert out.endswith("return BaseBreedChance_entry")

    def test_a_proposed_slot_name_keeps_its_question_mark(self) -> None:
        # A local called `WishCounts_entry` is indistinguishable from one the
        # atlas confirmed. The `?` is the whole of what says nobody has agreed
        # to the name, and a variable has nowhere else to put it.
        text = "Holes_entry = save.Holes[21 ?Wish counts][floor(t)]\nreturn Holes_entry"
        assert rename_hoists(text).startswith("?WishCounts_entry = ")

    def test_a_multi_word_slot_name_is_raised_rather_than_run_together(self) -> None:
        text = "x_entry = save.DungUpg[0 ?Dungeon item levels][floor(t)]\nreturn x_entry"
        assert rename_hoists(text).startswith("?DungeonItemLevels_entry = ")

    def test_a_proposed_input_name_is_not_a_slot_name(self) -> None:
        # `floor(?ninja)` proposes a name for the rule's *input*, not for the
        # slot. It is the subscript, and it is the same word for every read in
        # the rule -- `Ninja.ItemStat` has four, and `NjEQ` and `Ninja` are
        # what tell them apart.
        text = "NjEQ_entry = CustomMaps.NjEQ[str(save.Ninja[floor(?ninja)][0])][3]\nreturn NjEQ_entry"
        assert rename_hoists(text).startswith("NjEQ_entry = ")

    def test_a_local_is_never_named_after_another_local(self) -> None:
        text = "x_entry = CustomMaps.NjEQ[Ninja_entry][5]\nreturn x_entry"
        assert rename_hoists(text).startswith("NjEQ_entry = ")

    def test_a_read_with_no_name_to_offer_keeps_its_container(self) -> None:
        text = "x_entry = save.PlayerDATABASE[str(save.Names[2])]\nreturn x_entry"
        assert rename_hoists(text).startswith("PlayerDATABASE_entry = ")

    def test_two_reads_wanting_one_name_do_not_both_take_it(self) -> None:
        # Two slots of two containers carrying the same confirmed name. The
        # first takes it; the second keeps the name it had, because one name
        # standing for two different reads is worse than a dull name.
        text = (
            "HolesInfo_entry = CustomLists.HolesInfo[40 = BuildCost][2]\n"
            "Other_entry = CustomLists.Other[40 = BuildCost][3]\n"
            "return HolesInfo_entry + Other_entry"
        )
        out = rename_hoists(text)
        assert out.count("BuildCost_entry") == 2  # one definition, one use
        assert "Other_entry = CustomLists.Other[40 = BuildCost][3]" in out


class TestAGuardOnATemporary:
    """The de-aliaser cannot always substitute the temporary away.

    It refuses when a name is given two different things -- `SushiStuff.UniqueSushi`
    gives `e` the cache and then a loop bound -- and that refusal is what stopped
    twelve branches being emptied, so it stays. But it left the guard reading
    `hasOwnProperty(e, "K")` with nothing able to tell a cache from a save
    attribute, and **9 cache probes came out as membership tests**: the wording
    the wrong reading, because it says *does this key exist* where the game is
    asking *has this been worked out yet*.

    So the guard looks up what the name is holding, which is what a reader does
    with the line above.
    """

    def test_a_guard_on_a_bound_cache_reads_as_a_cache_probe(self) -> None:
        statements, _ = _parse(
            [
                "e = cache.DNSM",
                'if !Object.prototype.hasOwnProperty.call(e, "K"):',
                "    save.X = 1",
            ],
            0,
            0,
        )
        out = "\n".join(_render(property_guards(statements)))
        assert "if cache.DNSM.K is not set:" in out

    def test_a_guard_on_a_bound_save_attribute_reads_as_membership(self) -> None:
        # The other half: on an ordinary container the call really is asking
        # whether a key is present.
        statements, _ = _parse(
            [
                "e = save.Thing",
                'if Object.prototype.hasOwnProperty.call(e, "K"):',
                "    save.X = 1",
            ],
            0,
            0,
        )
        out = "\n".join(_render(property_guards(statements)))
        assert 'if "K" in save.Thing:' in out

    def test_a_rebound_name_is_not_the_container_any_more(self) -> None:
        # `UniqueSushi` gives `e` the cache and then a loop bound. A guard
        # below the second one is not asking about the cache.
        statements, _ = _parse(
            [
                "e = cache.DNSM",
                "e = round(9)",
                'if Object.prototype.hasOwnProperty.call(e, "K"):',
                "    save.X = 1",
            ],
            0,
            0,
        )
        out = "\n".join(_render(property_guards(statements)))
        assert 'if "K" in e:' in out

    def test_a_name_bound_to_nothing_is_left_as_it_is(self) -> None:
        statements, _ = _parse(
            ['if Object.prototype.hasOwnProperty.call(e, "K"):', "    save.X = 1"],
            0,
            0,
        )
        out = "\n".join(_render(property_guards(statements)))
        assert 'if "K" in e:' in out


class TestAGuardWeldedIntoALoopCondition:
    """`for (i < N and (n = i++, keep_going)):` is a counted loop that stops.

    `n` is the `i` loop under a second name. `n = i++` takes the old `i`, so `n`
    runs
    0, 1, 2 … and `i` is only its successor -- two names counting one thing,
    with the loop's real question buried behind them. 8 rules carried one.

    The range is what the counter does; the guard is a separate question asked
    each pass, so it becomes the `if … break` it always was.
    """

    def test_the_two_counters_become_one_range(self) -> None:
        text = _lines(
            "i = 0",
            "for (i < 9 and (n = i++, save.X[n] >= 0)):",
            "    save.Y = n + 1",
        )
        assert simplify(text) == _lines(
            "for index in range(9):",
            "    if save.X[index] < 0:",
            "        break",
            "    save.Y = index + 1",
        )

    def test_statements_before_the_guard_are_kept_in_order(self) -> None:
        # `Breeding.TotalBreedChance` sets a cache field every pass, including
        # the pass that stops it. Only the last element of a comma list is the
        # value it tests -- that is what the comma operator means.
        text = _lines(
            "i = 0",
            "for (i < 9 and (n = i++, save.Z = n, save.X[n] != 0)):",
            "    save.Y = n",
        )
        assert simplify(text) == _lines(
            "for index in range(9):",
            "    save.Z = index",
            "    if save.X[index] == 0:",
            "        break",
            "    save.Y = index",
        )

    def test_a_body_still_reading_the_raw_counter_is_left_alone(self) -> None:
        # Then the two names are not counting one thing after all.
        text = _lines(
            "i = 0",
            "for (i < 9 and (n = i++, save.X[n] >= 0)):",
            "    save.Y = i",
        )
        # It survives as a loop with a condition and no count -- `while` --
        # rather than being turned into a range that drops the `i`.
        assert simplify(text).count("while i < 9 and") == 1

    def test_an_inclusive_bound_adds_one_here_too(self) -> None:
        text = _lines(
            "i = 0",
            "for (i <= 5 and (n = i++, save.X[n] >= 0)):",
            "    save.Y = n",
        )
        assert "for index in range(5 + 1):" in simplify(text)


class TestNegatingACondition:
    """`not X >= 0` is the machine's negation; `X < 0` is the one a person writes.

    The pass that turns a guard welded into a loop condition into an
    `if … break` has to say the opposite of that guard, and
    `if not save.Sushi[5][index] >= 0:` is not what anybody means. A condition
    that **is** one comparison is flipped; anything else still takes a `not`,
    because flipping an operator inside `a < 1 and b` would claim something the
    game never says.
    """

    def test_a_comparison_flips(self) -> None:
        assert negated("save.X[i] >= 0") == "save.X[i] < 0"
        assert negated("save.X[i] != 0") == "save.X[i] == 0"
        assert negated("a <= 1") == "a > 1"

    def test_membership_flips(self) -> None:
        assert negated('"a" in save.X') == '"a" not in save.X'
        assert negated('"a" not in save.X') == '"a" in save.X'

    def test_the_cache_wording_is_still_the_projects_own(self) -> None:
        # `X is not set`, never `not X is set`.
        assert negated("cache.DNSM.K is set") == "cache.DNSM.K is not set"
        assert negated("cache.DNSM.K is not set") == "cache.DNSM.K is set"

    def test_a_compound_condition_takes_a_not(self) -> None:
        # Flipping the `<` here would negate one half and claim the whole.
        assert negated("x < 1 and y") == "not (x < 1 and y)"
        assert negated("a > 5 or b") == "not (a > 5 or b)"

    def test_two_comparisons_are_not_one_question(self) -> None:
        assert negated("a < b < c").startswith("not ")


class TestTheScratchRegisterIsNamed:
    """`_` is worse than ambiguous as a name.

    Every other one-letter name the compiler picks
    says nothing; `_` says something, and the thing it says is false -- **267
    lines across 43 rules** read `_` after assigning it.

    Renamed to `temp`, and not to anything derived from what it holds, because
    it holds a different thing each time the compiler reaches for it:
    `Spelunk.ShopUpgBonus` gives it a cache probe, then `true`, then an empty
    list, then a running total. One register, reused, and `temp` says that.

    Each fixture reads the name twice, so the collapse pass leaves it standing
    and the rename is what is under test.
    """

    def test_the_scratch_register_gets_a_name(self) -> None:
        # Arithmetic rather than a bare container path, or the de-alias pass
        # claims it first and substitutes it away entirely -- which is a better
        # page still, and a different transform.
        assert simplify(
            _lines("_ = max(0, save.A[0])", "return save.B[_] + save.C[_]")
        ) == _lines(
            "temp = max(0, save.A[0])", "return save.B[temp] + save.C[temp]"
        )

    def test_a_member_called_underscore_is_not_the_register(self) -> None:
        # `save.A._` is a field the game named, not the compiler's scratch name,
        # and renaming it would be renaming the game's own data.
        text = _lines("save.B = save.A._", "save.C = save.A._")
        assert simplify(text) == text

    def test_the_rename_runs_last(self) -> None:
        # `temp` is four letters, and the dead-store and collapse passes only
        # rewrite one- and two-letter names. Renaming before them would take the
        # register out of their reach: this is a store nothing ever reads, and
        # it is still dropped.
        assert simplify(
            _lines(
                "_ = str(save.X[0])",
                "_ = str(save.X[1])",
                "return save.A[_] + save.B[_]",
            )
        ) == _lines(
            "temp = str(save.X[1])", "return save.A[temp] + save.B[temp]"
        )


class TestAnAliasThatIsAlsoACounter:
    def test_a_chained_initialiser_stops_a_name_being_an_alias(self) -> None:
        # `Labb.Dist`. `s = cache.DNSM.D = 0` is the counter's initialiser and a
        # cache write in one line, and a walk that reads only simple assignments
        # never sees the `0` -- so `s` looked settled to the one container path
        # it is also given, and the alias went into the counter. The page said
        # `while save.PlayerDATABASE < 7` and `e = save.PlayerDATABASE++`.
        text = (
            "s = save.PlayerDATABASE\n"
            "save.Q = s[t].Lv0[0]\n"
            "s = cache.DNSM.D = 0\n"
            "for (s < 7):\n"
            "    e = s++"
        )
        assert "save.PlayerDATABASE++" not in simplify(text)
        assert "while save.PlayerDATABASE" not in simplify(text)

    def test_a_counter_the_body_writes_keeps_its_letter(self) -> None:
        # `index` is a promise about what the name holds. The compiler reuses a
        # letter inside one loop -- the counter, then the cache four lines on --
        # and renaming there produces `index = cache.DNSM`, which reads as a
        # defect because it says one name means two things under a name that
        # says it means one.
        text = (
            "for s in range(4):\n"
            "    save.X[s] = 1\n"
            "    s = save.Y[0] + 1\n"
            "    save.Z = s + s"
        )
        assert "index" not in simplify(text)

    def test_a_counter_the_body_leaves_alone_is_still_named(self) -> None:
        text = "for s in range(4):\n    save.X[s] = 1"
        assert "for index in range(4):" in simplify(text)


class TestANestedLoopOverTheSameLetter:
    def test_the_inner_loop_gets_its_own_name(self) -> None:
        # The compiler reuses one letter for both loops of a nested pair.
        # Renaming straight through made the inner header read `for index`
        # inside a loop already called `index` -- two counters under one name --
        # and the inner then looked as though it had been named already, so
        # nothing renamed it and the collision stood.
        text = (
            "for s in range(4):\n"
            "    save.A[s] = 1\n"
            "    for s in range(3):\n"
            "        save.B[s] = 2"
        )
        rendered = simplify(text)
        assert "for index in range(4):" in rendered
        assert "for index2 in range(3):" in rendered


class TestAnAliasReachesOnlyWhatComesAfterIt:
    def test_a_use_above_the_assignment_keeps_its_name(self) -> None:
        # `Divinity.Bonus_Minor` read `if cache.DNSM == -1` where the game
        # tests its own input: the compiler reuses `t` as scratch further down,
        # and seeding the map with every name the rule ever aliases put the
        # path at every use, including the ones above the assignment.
        text = "if t == -1:\n    return 0\nt = cache.DNSM\nt.Field = 1"
        assert simplify(text) == "if t == -1:\n    return 0\ncache.DNSM.Field = 1"

    def test_an_alias_set_inside_a_block_still_reaches_after_it(self) -> None:
        # `var` is function-scoped. `e = save.DNSM` set inside an `if` is still
        # the cache below it, and a map copied per block would leave `e` bare
        # there -- four rules read worse for it.
        text = "if save.X > 0:\n    e = save.DNSM\n    e.A = 1\ne.B = 2"
        assert simplify(text) == "if save.X > 0:\n    save.DNSM.A = 1\nsave.DNSM.B = 2"

    def test_an_alias_set_in_a_block_that_returns_stops_there(self) -> None:
        # `Divinity.Bonus_Minor` puts `t = cache.DNSM` inside an `if` that ends
        # in a `return`, so the lines below it run only when that branch did
        # not -- and `t` there is still the rule's own input. Six rules read a
        # whole container compared to a number for this.
        text = (
            "if save.X == -1:\n"
            "    t = cache.DNSM\n"
            "    t.A = 1\n"
            "    return 0\n"
            "return save.Divinity[floor(t + 12)]"
        )
        assert simplify(text).endswith("return save.Divinity[floor(t + 12)]")


class TestWhatAReadIsMadeOf:
    def test_a_read_whose_subscript_the_rule_writes_is_not_named(self) -> None:
        # `save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)]` is a different slot
        # every time the rule writes `RNGdropIDdn2`, and `DungeonCalc.RNGdropID`
        # writes it eleven times. Named and lifted to the top, the page said
        # `while DungUpg_entry == -1` -- a loop whose test can never change,
        # where the game re-reads a fresh slot on every pass.
        text = (
            "cache.DNSM.N = 1\n"
            "save.A = save.DungUpg[0][floor(cache.DNSM.N)]\n"
            "save.B = save.DungUpg[0][floor(cache.DNSM.N)]\n"
            "cache.DNSM.N = 2\n"
            "return save.DungUpg[0][floor(cache.DNSM.N)]"
        )
        assert "_entry" not in simplify(text)

    def test_two_containers_sharing_a_prefix_are_two_containers(self) -> None:
        # `save.AnvilPA` and `save.AnvilPAselect` are different things, and one
        # is not inside the other -- but the first is a prefix of the second as
        # a string. `AFKcode.AnvilPA` writes one and reads the other, so a text
        # comparison refused a name it should have taken.
        assert not _overwritten_path(
            "floor(save.AnvilPAselect[3])", {"save.AnvilPA"}
        )
        assert _overwritten_path("save.AnvilPA[0][1]", {"save.AnvilPA"})
