"""A hole on a screen's drawing: the expression that writes one line of text,
run as the game runs it.

A screen that writes each line from its own lists (a template, a word put into
it, a replacement for one line) decides every exception inside one expression.
Reading the lists and re-stating the exceptions would copy that expression; the
:class:`Drawing` hole instead finds it and the fact runs it
(:func:`core.extract.code_literals.run_drawing`) once per value it asks for.

**The drawing is found from inside it.** The hole sits on the loop variable of
a read the drawing makes (``this._GenINFO[$templates][$line]``); the drawing is
the outermost conditional of the statement holding that read. Each
``this._GenINFO[n]`` the drawing reads is the list the behaviour pushes onto
``_GenINFO[n]`` (:func:`core.extract.code_literals.pushed_lists`), except those
the fact sets.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    enclosing_behaviour,
    pushed_lists,
    run_drawing,
    text_of,
)
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, canonical
from idleonwikibot.facts.shapes.holes import HoleRefused, Int
from idleonwikibot.facts.shapes.pattern import matches, pattern

#: Where a statement ends: the drawing is the outermost conditional below it.
_STATEMENT = frozenset({"sequence_expression", "expression_statement"})


@dataclass(frozen=True, eq=False)
class Drawn:
    """A drawing expression, the variable it is run over, and its behaviour."""

    node: Node
    variable: str
    prototype: Node
    source: bytes
    #: Each scratch index the drawing reads, read once.
    _pushed: dict[int, Json] = field(default_factory=dict)

    def reads(self) -> list[int]:
        """The ``this._GenINFO[n]`` indexes the drawing reads, from least to most."""
        found = pattern("this._GenINFO[$at]")
        return sorted({Int(0).read(binding["at"]) for one in canonical(self.node).walk() for binding in matches(found, one)})

    def run(self, value: Json, setting: Mapping[int, Json]) -> Json:
        """The drawing's value for the variable at ``value``, with the scratch
        indexes in ``setting`` set and every other it reads as pushed onto.

        Raises:
            FactNotFound: If a read index is not pushed, or the drawing does not run.
        """
        reads = self.reads()
        scratch: list[Json] = [None] * (max([*reads, *setting], default=-1) + 1)
        for index in reads:
            if index not in setting and index not in self._pushed:
                self._pushed.update({at: [*found] for at, found in pushed_lists(self.prototype, self.source, (index,)).items()})
            scratch[index] = setting[index] if index in setting else self._pushed[index]
        drawn: Json = run_drawing(self.node, {"_GenINFO": scratch, "_DummyText": ""}, {self.variable: value})
        return drawn


@dataclass(frozen=True, slots=True)
class Drawing:
    """The drawing around this hole, which is the variable it is run over."""

    def read(self, node: Canon) -> Json:
        raise HoleRefused("a drawing needs the bundle's tree")

    def read_in(self, node: Canon, source: bytes, root: Node) -> Drawn:
        held = root.descendant_for_byte_range(node.start, node.end)
        if held is None or held.type != "identifier":
            raise HoleRefused("not a variable")
        outermost, at = None, held
        while at.parent is not None and at.parent.type not in _STATEMENT:
            at = at.parent
            if at.type == "ternary_expression":
                outermost = at
        if outermost is None:
            raise HoleRefused("a variable in no conditional")
        prototypes = behaviour_prototypes(root, source)
        try:
            prototype = prototypes[enclosing_behaviour(prototypes, held)]
        except FactNotFound as error:
            raise HoleRefused(str(error)) from error
        return Drawn(outermost, text_of(held, source), prototype, source)

    def describe(self) -> str:
        return "the variable a drawing is run over"
