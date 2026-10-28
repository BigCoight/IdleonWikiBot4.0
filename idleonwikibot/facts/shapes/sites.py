"""Every call of one name across the bundle, each read by holes on its arguments.

A call the game makes in hundreds of places (the dialogue box, a list's
``push``) is found from the syntax tree, not by building every function holding
it: only each call's own arguments and receiver are read, on their canonical
trees, by the holes the shape declares. So a fact reads every site of a call at
the cost of the calls, not of the functions they sit in.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.inside import in_bundle, read_hole

#: A call of ``name`` on any receiver, with its receiver and its arguments.
CALL = (
    "((call_expression function: (member_expression object: (_) @receiver property: (property_identifier) @name)"
    ' arguments: (arguments) @arguments) @call (#eq? @name "{name}"))'
)


@dataclass(frozen=True, eq=False)
class CallSites:
    """Every call ``receiver.name(...)`` in the bundle, in the code's order, with
    at least as many arguments as ``arguments`` names: each a row of its
    arguments read by ``holes`` (by the names ``arguments`` gives them, in
    order), and its receiver by ``receiver`` where one is given. A call whose
    holes refuse is no row. Compared and hashed as itself."""

    name: str
    arguments: tuple[str, ...]
    holes: Mapping[str, HoleType]
    receiver: HoleType | None = None
    #: The fewest rows before the shape refuses.
    least: int = 0
    _query: str = field(init=False, repr=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "_query", CALL.replace("{name}", self.name))

    def __call__(self, node: Node, source: bytes) -> Json:
        rows: list[Json] = []
        with in_bundle(node):
            for one in sorted(matches(node, self._query), key=lambda one: one["call"].start_byte):
                given = one["arguments"].named_children
                if len(given) < len(self.arguments):
                    continue
                try:
                    row: dict[str, Json] = {"receiver": read_hole(self.receiver, canonical_of(one["receiver"]), source)} \
                        if self.receiver is not None else {}
                    row.update({name: read_hole(self.holes[name], canonical_of(code), source)
                                for name, code in zip(self.arguments, given, strict=False)})
                except HoleRefused:
                    continue
                rows.append(row)
        if len(rows) < self.least:
            raise FactNotFound(f"{len(rows)} calls of {self.name}, fewer than {self.least}")
        return rows
