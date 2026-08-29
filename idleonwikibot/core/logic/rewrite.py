"""Render the game's compiled logic as something a person can read.

The game's formulas survive minification as expressions like::

    return(5*m._customBlock_Summoning("EventShopOwned",42,0)+(1+k._customBlock_
    GetTalentNumber(1,26)/100)*(1+(c.asNumber(a.engine.getGameAttribute("DNSM")
    .h.BoxRewards.h.CrystalSpawn)+p._customBlock_Shrine(6))/100)*...

Most of that is engine plumbing rather than game rules. Stripping it leaves the
formula the wiki actually documents::

    5 * Summoning("EventShopOwned", 42, 0)
      + (1 + Talent(1, 26) / 100)
      * (1 + (BoxRewards.CrystalSpawn + Shrine(6)) / 100)
      * ...

This module walks the parse tree and prints it back with the plumbing removed.
It is deliberately a *rewriter*, not an evaluator: it never guesses at a value,
and anything it does not recognise is printed as it was rather than dropped, so
the output is always a faithful account of the original.

What is left here is the entry point and the one decision that needs the whole
subtree at once: which of the minifier's temporaries are worth substituting away.
The node handlers live in `rewrite_expressions`, `rewrite_statements` and
`rewrite_idioms`, and are mixed into `Rewriter` below -- 729 lines in one class
was the largest file in the codebase and had to be opened whole to change one
rendering. Splitting changed no output; the golden corpus over every rule is
byte-identical across it.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.logic.rewrite_base import (
    MAX_INLINED,
    MAX_READS,
    MAX_TEMPORARY_NAME,
)
from idleonwikibot.core.logic.rewrite_expressions import Expressions
from idleonwikibot.core.logic.rewrite_statements import Statements


@dataclass
class Rewritten:
    """A rewritten expression, plus what it referenced."""

    #: The rewritten expression itself.
    text: str
    #: Rules this one reaches, as ``Function("Key")``. What makes the cross-links
    #: between markdown pages possible.
    calls: set[str] = field(default_factory=set)
    #: Reads of the player's save file, without the ``save.`` prefix. Kept apart
    #: from :attr:`calls` because a save slot has no shipped table behind it, and
    #: annotating one with a table's meaning is the bug the prefix exists to stop.
    state: set[str] = field(default_factory=set)
    #: Names the rewriter could not account for. Reported, never guessed at.
    unknown: set[str] = field(default_factory=set)


@dataclass
class _Uses:
    """How often each name in one subtree is written and read.

    Kept apart from the decision that reads it, because "written more than once?"
    is a question about the parse tree and "worth inlining?" is a question about
    readability, and they were being answered in one pass.
    """

    #: Writes per name. `i++` counts as two, which is what stops a loop counter
    #: being replaced by its initial value -- pinned by a test.
    writes: dict[str, int] = field(default_factory=dict)
    #: The value of each name's *first* write. A second write disqualifies the
    #: name, so nothing later would have a use for its value.
    values: dict[str, Node] = field(default_factory=dict)
    #: Reads per name, counted from every identifier in the subtree.
    reads: dict[str, int] = field(default_factory=dict)


class Rewriter(Expressions, Statements):
    """Prints a parse tree back as readable pseudo-code.

    The node handlers come from the two mixins; what is added here is the entry
    point and the inliner. Construction is :class:`NodeRenderer`'s.
    """

    def rewrite(self, node: Node, inputs: dict[str, str] | None = None) -> Rewritten:
        """Rewrite one expression or statement.

        Args:
            node: The branch body.
            inputs: What to print for this rule's own inputs, minified name to
                shown name. Empty for every rule nobody has named an input of,
                which on 1.20a is 1,050 of the 1,070.
        """
        self.calls, self.state, self.unknown = set(), set(), set()
        self.inputs = inputs or {}
        self._inlined = {}
        self._inlined = self._collect_inlinable(node) if self.inline else {}
        body = self._node(node)
        return Rewritten(body, set(self.calls), set(self.state), set(self.unknown))

    def _collect_inlinable(self, root: Node) -> dict[str, str]:
        """Temporaries worth substituting away.

        The minifier turns `DNSM.BoxRewards.Spawn` into `t = DNSM.BoxRewards`
        followed by `t.Spawn`, which reads as noise. A name assigned exactly once,
        read a few times, and holding a short expression is inlined so the formula
        shows what it is really made of.

        Every threshold here is a guard against inlining something that is not a
        minifier temporary. A long name was written by a person; a name read many
        times is load-bearing; a long value makes the formula worse, not better.
        """
        uses = self._uses(root)
        out: dict[str, str] = {}
        for variable, count in uses.writes.items():
            if count != 1 or len(variable) > MAX_TEMPORARY_NAME:
                continue
            if uses.reads.get(variable, 0) > MAX_READS:
                continue
            rendered = self._node(uses.values[variable])
            if "++" in rendered or "--" in rendered:
                # A value that steps a counter can only be evaluated once.
                # Substituting it at the use moves the increment, and where two
                # temporaries chain onto the same one (`h = t[u++]`, `_ = h`)
                # it would be evaluated twice and step twice. The peephole's
                # own collapse has refused this since Task 06; the inliner
                # never did, and got away with it only because the name it
                # would have carried was usually left behind by the stale map.
                continue
            if len(rendered) <= MAX_INLINED and "\n" not in rendered:
                out[variable] = rendered
        return out

    def _uses(self, root: Node) -> _Uses:
        """How often each name in the subtree is written and read.

        Written *more than once* is the question this exists to answer, and it is
        the one the four node types below disagree about: a declarator and a plain
        assignment each carry the value they store, while `i++` and `x += 1` carry
        none and are counted as two writes so that a loop counter can never be
        mistaken for a temporary. Reads are counted from every identifier,
        including the ones inside those writes -- deliberately, since over-counting
        can only make this decline to inline.
        """
        uses = _Uses()
        stack = [root]
        while stack:
            node = stack.pop()
            if node.type == "variable_declarator":
                self._record_write(
                    uses,
                    node.child_by_field_name("name"),
                    node.child_by_field_name("value"),
                )
            elif node.type == "assignment_expression":
                self._record_write(
                    uses,
                    node.child_by_field_name("left"),
                    node.child_by_field_name("right"),
                )
            elif node.type in ("update_expression", "augmented_assignment_expression"):
                for child in node.named_children:
                    if child.type == "identifier":
                        uses.writes[self.text(child)] = (
                            uses.writes.get(self.text(child), 0) + 2
                        )
            elif node.type == "identifier":
                uses.reads[self.text(node)] = uses.reads.get(self.text(node), 0) + 1
            stack.extend(node.children)
        return uses

    def _record_write(self, uses: _Uses, name: Node | None, value: Node | None) -> None:
        """One name given one value. Only the first value is kept.

        A second write disqualifies the name anyway, so there is nothing for a
        later value to be used for.
        """
        if name is None or value is None or name.type != "identifier":
            return
        variable = self.text(name)
        uses.writes[variable] = uses.writes.get(variable, 0) + 1
        uses.values.setdefault(variable, value)
