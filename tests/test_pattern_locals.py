"""A pattern's one- or two-letter names are the minifier's locals, renamed between builds."""

from __future__ import annotations

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import Canon, canonical
from idleonwikibot.facts.shapes.pattern import matches, pattern


def _code(source: str) -> Canon:
    node = parse(source.encode()).root_node.named_children[0]
    return canonical(node.named_children[0] if node.type == "expression_statement" else node)


def test_a_local_matches_whatever_the_build_named_it() -> None:
    # The Chip Repository's reroll counter was `i` and became `n`.
    assert matches(pattern("for (i = 0; 100 > i; ) x(i++)"), _code("for (n = 0; 100 > n; ) x(n++)"))


def test_a_local_is_the_same_local_at_every_place() -> None:
    assert not matches(pattern("a[i] + i"), _code("x[n] + m"))


def test_a_local_keeps_no_value_and_a_long_name_is_matched_as_written() -> None:
    assert matches(pattern("a[i] + $k"), _code("x[n] + 5"))[0].keys() == {"k"}
    assert not matches(pattern("Rift + 1"), _code("Riff + 1"))
