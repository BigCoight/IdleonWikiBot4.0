"""A rule read with literal numbers runs only the branches they leave."""

from __future__ import annotations

from idleonwikibot.core.bonuses.branches import bindings, call_bindings
from idleonwikibot.core.bonuses.terms import code_terms

#: The Slab's shape: a chain keyed on its input, its last link also guarded by a call.
CHAIN = ("function _(){return 4==t?_customBlock_A(1):6==t?_customBlock_B(2)"
         ":7==t&&1==_customBlock_C(3)?_customBlock_D(4):0}")


def _names(bound: tuple[tuple[str, float], ...]) -> set[str]:
    return {one.name for one in code_terms(CHAIN, bound)}


def test_a_bound_input_keeps_its_own_link() -> None:
    assert _names((("t", 6.0),)) == {"B"}
    assert _names((("t", 4.0),)) == {"A"}


def test_a_guarded_link_keeps_its_guard() -> None:
    assert _names((("t", 7.0),)) == {"C", "D"}


def test_nothing_bound_reads_every_branch() -> None:
    assert _names(()) == {"A", "B", "C", "D"}


def test_computed_arguments_bind_nothing() -> None:
    assert bindings(["t", "i"], [6, None]) == (("t", 6.0),)
    assert bindings(["t"], [True]) == ()


def test_a_keyed_read_binds_the_arguments_after_its_key() -> None:
    assert call_bindings("S", ("Slab", 6, 0), "S.Slab", ["t", "i"]) == (("t", 6.0), ("i", 0.0))
    assert call_bindings("S", (6,), "S.S", ["t"]) == (("t", 6.0),)
