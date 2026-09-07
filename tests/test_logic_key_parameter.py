"""Which argument a logic function dispatches on, and what runs before a branch.

Two things the extractor took for granted, and each cost it whole functions.

**The dispatch key was assumed to be the first parameter.** On 1.21 that is
wrong for eight functions -- `NotateNumber(number, "Whole")` keys on its second
argument and `GrowImgInstREAL` on its fifth -- and a function whose key is not
where the extractor looked has no branches at all, rather than some.

**A guard the minifier folded a statement into was refused outright.** The comma
operator turns `DummyList2 = i; if ("NPCshop" == e)` into
`if ((DummyList2 = i, "NPCshop" == e))`, and reading the whole sequence as the
test refuses the branch. 33 branches in seven functions were refused that way,
`AFKgains`'s MINING and CHOPPIN among them.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.locate import find_definitions, parse
from idleonwikibot.core.logic.dispatch import Dispatch, scan


def scanned(js: bytes, parameters: bytes = b"e, t, i") -> Dispatch:
    """Scan one whole ``_customBlock_D`` body, with the parameters given."""
    source = b"r._customBlock_D = function (" + parameters + b") {" + js + b"};"
    definition = next(
        d for d in find_definitions(parse(source)) if d.name == "_customBlock_D"
    )
    return scan(definition, source)


def folded(nodes: tuple[Node, ...]) -> list[str]:
    """The source of each statement the minifier folded into a guard."""
    out = []
    for node in nodes:
        raw = node.text
        assert raw is not None
        out.append(raw.decode())
    return out


def keys(js: bytes, parameters: bytes = b"e, t, i") -> list[str]:
    return [branch.key for branch in scanned(js, parameters).taken]


class TestTheKeyIsTheParameterTheBranchesTest:
    """Whichever argument the chain compares against, not whichever is first."""

    def test_a_chain_on_the_second_parameter_is_found(self) -> None:
        # `NotateNumber(number, "Whole")`: the value comes first and the key
        # second. Read `e` as the key and the function has no branches at all.
        assert keys(b'if ("Whole" == t) return 1; if ("Bits" == t) return 2;') == [
            "Whole",
            "Bits",
        ]

    def test_a_chain_on_the_fifth_parameter_is_found(self) -> None:
        # `GrowImgInstREAL(image, w, h, time, curve)` -- 24 easing curves behind
        # four arguments that are not the key.
        assert keys(
            b'if ("Bounce Out" == r) return 1; if ("Back In" == r) return 2;',
            parameters=b"e, i, n, s, r",
        ) == ["Bounce Out", "Back In"]

    def test_the_first_parameter_wins_where_it_explains_as_much(self) -> None:
        # Ties go to the first, so nothing already read moves. This is the
        # `PetStuff` shape, which dispatches on `e` for 29 keys and *also*
        # tests strings against `t` inside those branches' bodies: counting
        # string tests rather than branches moves its key and loses all 29.
        assert keys(
            b'if ("A" == e) { if ("x" == t) return 1; if ("y" == t) return 2; } '
            b'if ("B" == e) { if ("z" == t) return 3; }'
        ) == ["A", "B"]

    def test_a_function_nothing_keys_reports_against_the_first_parameter(self) -> None:
        # Its refusals are still worth having, and a reader looking for them
        # expects them under the argument the function is called with.
        found = scanned(b'if (0 < save.x) { if ("A" == e) return 1; }')
        assert found.taken == []
        assert [str(one) for one in found.refused] == [
            "D.A: guarded by 0 < save.x"
        ]


class TestAFoldedStatementIsKeptRatherThanRefused:
    """A comma-sequence's value is its last element; the rest ran on the way."""

    def test_the_branch_is_taken(self) -> None:
        assert keys(b'if ((cache.x = 1, "A" == e)) return 2;') == ["A"]

    def test_what_ran_first_is_carried_on_the_branch(self) -> None:
        taken = scanned(b'if ((cache.x = 1, "A" == e)) return 2;').taken
        assert folded(taken[0].prelude) == ["cache.x = 1"]

    def test_every_element_before_the_test_is_kept_in_order(self) -> None:
        # The minifier folds a whole run of statements in, and `AFKgains` opens
        # with six. Dropping any of them states the branch's arithmetic without
        # the assignment that set up one of its terms.
        taken = scanned(b'if ((cache.x = 1, cache.y = 2, "A" == e)) return 3;').taken
        assert folded(taken[0].prelude) == [
            "cache.x = 1",
            "cache.y = 2",
        ]

    def test_the_effects_reach_the_next_link_of_the_chain_too(self) -> None:
        # They ran while the condition was worked out, so they have happened
        # whichever arm is taken -- the `else` as much as the `if`.
        taken = scanned(
            b'if ((cache.x = 1, "A" == e)) return 2; else if ("B" == e) return 3;'
        ).taken
        assert [branch.key for branch in taken] == ["A", "B"]
        assert folded(taken[1].prelude) == ["cache.x = 1"]

    def test_a_branch_with_nothing_folded_in_carries_nothing(self) -> None:
        taken = scanned(b'if ("A" == e) return 1;').taken
        assert taken[0].prelude == ()

    def test_a_guard_that_is_not_settled_is_still_refused(self) -> None:
        # Splitting the sequence off must not make an unsettled guard settle:
        # what is taken is decided by the test, which is still `0 < save.x`.
        found = scanned(b'if ((cache.x = 1, 0 < save.x)) { if ("A" == e) return 2; }')
        assert found.taken == []
        assert "guarded by 0 < save.x" in str(found.refused[0])
