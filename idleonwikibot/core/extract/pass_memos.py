"""What the code readers of a facts pass share, one memo per kind of answer (:class:`~.facts.Memo`)."""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.facts import Memo

#: A sequence's ``__name__`` assignments: each variable's byte offsets and the behaviours set there.
type Names = dict[str, tuple[list[int], list[str]]]

#: Each query's captures, by pattern and node.
QUERIES: Memo[dict[str, list[Node]]] = Memo()
#: Each query's matches, by pattern and node.
MATCHES: Memo[list[dict[str, Node]]] = Memo()
#: A bundle's string literals by their text.
STRINGS: Memo[dict[str, list[Node]]] = Memo()
#: Each sequence's ``__name__`` assignments, by its byte span.
NAMES: Memo[Names] = Memo()
#: Each tree's behaviour prototypes, by its span.
PROTOTYPES: Memo[dict[str, Node]] = Memo()
