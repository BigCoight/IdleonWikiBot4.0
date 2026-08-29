"""Find the named branches inside the game's big logic functions.

The game keeps most of its rules in a handful of very large functions that
dispatch on a string. They are not if/else chains -- they are flat sequences of
independent ``if`` statements, one per named piece of logic::

    r._customBlock_ArbitraryCode = function (e) {
        if ("LevelReqPortals" == e) { ... }
        if ("CrystalSpawn" == e) { return ... }
        if ("QuestEXP" == e) { return ... }
    }

Which means each one can be pulled out and read on its own. In 1.19 there are 55
such functions carrying around 700 named branches between them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import Definition, find_definitions


@dataclass
class Branch:
    """One named piece of game logic."""

    key: str
    function: str
    body: Node
    size: int
    #: The inputs the branch reads, in order. These are the enclosing function's
    #: parameters with the first dropped -- that one is the dispatch key (`e`),
    #: already spent selecting this branch, so it is not an input to the formula.
    params: tuple[str, ...] = ()

    def __repr__(self) -> str:
        return f"Branch({self.function}.{self.key}, {self.size} chars)"


def branches_of(definition: Definition, source: bytes) -> list[Branch]:
    """Every ``if ("Name" == param)`` branch of one function, in source order."""
    if not definition.parameters:
        return []
    param = definition.parameters[0]
    pattern = re.compile(
        rf'^\(\s*(?:"([^"]+)"\s*==\s*{re.escape(param)}'
        rf'|{re.escape(param)}\s*==\s*"([^"]+)")\s*\)$'
    )

    found: list[Branch] = []
    for node in definition.body.named_children:
        if node.type != "if_statement":
            continue
        condition = node.child_by_field_name("condition")
        consequence = node.child_by_field_name("consequence")
        if condition is None or consequence is None:
            continue
        text = source[condition.start_byte : condition.end_byte].decode(
            "utf-8", "replace"
        )
        match = pattern.match(text)
        if match:
            found.append(
                Branch(
                    key=match.group(1) or match.group(2),
                    function=definition.name.removeprefix("_customBlock_"),
                    body=consequence,
                    size=consequence.end_byte - consequence.start_byte,
                    params=tuple(definition.parameters[1:]),
                )
            )
    return found


def logic_functions(tree: Tree, source: bytes) -> dict[str, list[Branch]]:
    """Every string-dispatching logic function in the bundle, by short name."""
    result: dict[str, list[Branch]] = {}
    for definition in find_definitions(tree):
        if definition.is_data_function:
            continue
        found = branches_of(definition, source)
        if found:
            result[definition.name.removeprefix("_customBlock_")] = found
    return result


def find_branch(
    tree: Tree, source: bytes, function: str, key: str
) -> Branch | None:
    """One named branch, if it exists."""
    for name, found in logic_functions(tree, source).items():
        if name.lower() != function.lower():
            continue
        for branch in found:
            if branch.key.lower() == key.lower():
                return branch
    return None
