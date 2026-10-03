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

from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from typing import Literal

from tree_sitter import Node

from idleonwikibot.core.logic.blocks import _has_top_operator
from idleonwikibot.core.logic.rewrite_base import (
    MAX_INLINED,
    MAX_READS,
    MAX_TEMPORARY_NAME,
    _unwrap,
)
from idleonwikibot.core.logic.rewrite_expressions import Expressions
from idleonwikibot.core.logic.rewrite_statements import Statements

#: Where a node being rewritten stands: see :meth:`Rewriter.rewrite`.
Position = Literal["value", "statement", "returned"]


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

    def rewrite(
        self,
        node: Node,
        inputs: dict[str, str] | None = None,
        *,
        position: Position = "value",
    ) -> Rewritten:
        """Rewrite one expression or statement.

        Args:
            node: The branch body.
            inputs: What to print for this rule's own inputs, minified name to
                shown name. Empty for every rule nobody has named an input of,
                which on 1.20a is 1,050 of the 1,070.
            position: Where the node stands. ``"value"`` prints an expression
                as one; ``"statement"`` prints it as the statements it makes, the
                way a guard's folded-in effects are run; ``"returned"`` prints it
                as the function's value, after whatever it assigns first.
        """
        self.calls, self.state, self.unknown = set(), set(), set()
        self.inputs = inputs or {}
        self._inlined = {}
        self._lifted = {}
        self._block_arguments = set()
        self._root = node
        # One effect of a guard, printed alone, cannot tell which of its
        # temporaries the rest of the rule reads: `s = []` is read two effects
        # later. So nothing in it is substituted away.
        inlining = self.inline and position != "statement"
        self._inlined = self._collect_inlinable(node) if inlining else {}
        if position == "statement":
            body = self._statement(node)
        elif position == "returned":
            body = self._returned_value(node)
        else:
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
        # `var e = this` is how the compiler lets a callback reach the behaviour
        # it was written in. It is the behaviour however often it is read, and
        # `this` is its name -- settled before any other value is rendered,
        # since those values read it: `var n = e._GenINFO[3]`.
        out: dict[str, str] = {
            variable: "this"
            for variable, count in uses.writes.items()
            if count == 1
            and len(variable) <= MAX_TEMPORARY_NAME
            and _unwrap(uses.values[variable]).type == "this"
        }
        self._inlined = dict(out)
        for variable, count in uses.writes.items():
            if count != 1 or len(variable) > MAX_TEMPORARY_NAME or variable in out:
                continue
            if uses.reads.get(variable, 0) > MAX_READS:
                continue
            rendered = self._node(uses.values[variable])
            if "++" in rendered or "--" in rendered:
                # A value that steps a counter can only be evaluated once.
                # Substituting it at the use moves the increment, and where two
                # temporaries chain onto the same one (`h = t[u++]`, `_ = h`)
                # it would be evaluated twice and step twice. The peephole's
                # own collapse refuses this for the same reason.
                continue
            if self._moves(root, variable, uses.values[variable]):
                continue
            if len(rendered) <= MAX_INLINED and "\n" not in rendered:
                # **Bracketed where it could rebind.** `o = 1 + Ninja(…) / 100`
                # dropped into `i * o * (…)` reads
                # `i * 1 + Ninja(…) / 100 * (…)`, which is a different sum --
                # every token kept and the arithmetic changed. The peephole's
                # own collapse brackets what it folds in for the same reason,
                # and `shorten` takes back the brackets that prove unnecessary.
                out[variable] = (
                    f"({rendered})" if _has_top_operator(rendered) else rendered
                )
        return out

    def _moves(self, root: Node, variable: str, value: Node) -> bool:
        """Whether substituting this value would land it where it is no longer true.

        `t = __cast(s.h[_], Array)` in a loop's initialiser is the array, bound
        once. Substituted into `e < t.length` it becomes `len(s[_])`, and the
        loop body's first act is `s = t[e]` -- so from the second iteration the
        page indexes an item where the game indexes the map. Every token
        survives and the loop means something else, which is why no drop check
        can see it.

        **A value is refused only where the substitution crosses a write to one
        of the names it reads.** A value defined and used in the same pass
        through a loop body, with nothing between them touching its bases, is
        as true at the use as at the definition and is inlined as before.
        Refusing those as well is the tempting wider rule and it costs four
        rules a temporary that buys nothing -- `o = o[str(...)] + 1` followed
        by `s[r] = o`.

        **And a use that runs before the assignment reads something else.**
        `createPolygon.MbsWireframe` walks `t` in one loop and sets
        `t = getWidth(s)` in the initialiser of the next, so substituting put
        the second loop's value into the first loop's bound -- a value carried
        backwards in time. Refused unless a loop encloses both, where the
        assignment really does run first on every pass but the first.

        Where this does refuse, the temporary stays and the rule reads
        `t = ...` above the loop, which is what the game wrote. **A
        left-behind temporary is not a defect; a wrong loop is.**
        """
        bases = {self.text(one) for one in _walk(value) if one.type == "identifier"}
        definition = value.parent
        if definition is None:
            return False
        for use in _uses_of(root, variable, self.text):
            if use.end_byte <= definition.start_byte and not _shared_loop(
                use, definition
            ):
                return True
            scope = use.parent
            while scope is not None:
                if scope.type in LOOPS and self._crosses(scope, use, definition, bases):
                    return True
                scope = scope.parent
        return False

    def _crosses(
        self, loop: Node, use: Node, definition: Node, bases: set[str]
    ) -> bool:
        """Whether this loop writes a base between the definition and the use.

        The body and the increment clause are what run again; the initialiser
        runs once, before the first test, so a write there is already behind
        the value by the time it is read.
        """
        for region in (
            loop.child_by_field_name("body"),
            loop.child_by_field_name("increment"),
        ):
            if region is None:
                continue
            for name, written in _writes(region, self.text):
                if name not in bases:
                    continue
                if not _inside(definition, region):
                    # Fixed before the loop, and the loop moves what it was
                    # read from.
                    return True
                if not _inside(use, region):
                    # Read in the header, so every iteration but the first
                    # reads it after the body has written.
                    return True
                if definition.end_byte <= written.start_byte <= use.start_byte:
                    return True
        return False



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
        # A function inside the body that takes a name as its parameter has its
        # own variable of that name: `function(e){ e = 0 }` writes the callback's
        # `e`, not the `var e = this` around it. Its uses are not counted.
        stack: list[tuple[Node, frozenset[str]]] = [(root, frozenset())]
        while stack:
            node, shadowed = stack.pop()
            if node != root and node.type in ("function_expression", "arrow_function"):
                shadowed = shadowed | self._parameter_names(node)
            if node.type == "variable_declarator":
                self._record_write(
                    uses,
                    node.child_by_field_name("name"),
                    node.child_by_field_name("value"),
                    shadowed,
                )
            elif node.type == "assignment_expression":
                self._record_write(
                    uses,
                    node.child_by_field_name("left"),
                    node.child_by_field_name("right"),
                    shadowed,
                )
            elif node.type in ("update_expression", "augmented_assignment_expression"):
                for child in node.named_children:
                    if child.type == "identifier" and self.text(child) not in shadowed:
                        uses.writes[self.text(child)] = (
                            uses.writes.get(self.text(child), 0) + 2
                        )
            elif node.type == "identifier" and self.text(node) not in shadowed:
                uses.reads[self.text(node)] = uses.reads.get(self.text(node), 0) + 1
            stack.extend((child, shadowed) for child in node.children)
        return uses

    def _parameter_names(self, function: Node) -> frozenset[str]:
        parameters = function.child_by_field_name("parameters")
        names = {
            self.text(one)
            for one in (parameters.named_children if parameters is not None else [])
            if one.type == "identifier"
        }
        single = function.child_by_field_name("parameter")
        if single is not None:
            names.add(self.text(single))
        return frozenset(names)

    def _record_write(
        self,
        uses: _Uses,
        name: Node | None,
        value: Node | None,
        shadowed: frozenset[str] = frozenset(),
    ) -> None:
        """One name given one value. Only the first value is kept.

        A second write disqualifies the name anyway, so there is nothing for a
        later value to be used for.
        """
        if name is None or value is None or name.type != "identifier":
            return
        variable = self.text(name)
        if variable in shadowed:
            return
        uses.writes[variable] = uses.writes.get(variable, 0) + 1
        uses.values.setdefault(variable, value)


#: The statements whose body runs more than once. A substitution that is true
#: where it was made can be false one line later only inside one of these.
LOOPS = frozenset(
    {"for_statement", "for_in_statement", "while_statement", "do_statement"}
)


def _walk(node: Node) -> Iterator[Node]:
    yield node
    for child in node.children:
        yield from _walk(child)


def _inside(node: Node, container: Node) -> bool:
    """Whether one node lies within another's span."""
    return (
        container.start_byte <= node.start_byte and node.end_byte <= container.end_byte
    )


def _writes(root: Node, text: Callable[[Node], str]) -> Iterator[tuple[str, Node]]:
    """Every write to a bare name here, as the name and the node that writes it."""
    for node in _walk(root):
        if node.type in ("variable_declarator", "assignment_expression"):
            slot = node.child_by_field_name("name") or node.child_by_field_name("left")
            if slot is not None and slot.type == "identifier":
                yield text(slot), node
        elif node.type in ("update_expression", "augmented_assignment_expression"):
            for child in node.named_children:
                if child.type == "identifier":
                    yield text(child), node


def _uses_of(root: Node, variable: str, text: Callable[[Node], str]) -> list[Node]:
    """Every read of ``variable``, which is every mention but its own target."""
    found: list[Node] = []
    for node in _walk(root):
        if node.type != "identifier" or text(node) != variable:
            continue
        parent = node.parent
        if parent is not None and parent.type in (
            "variable_declarator",
            "assignment_expression",
        ):
            slot = parent.child_by_field_name("name") or parent.child_by_field_name(
                "left"
            )
            if slot is not None and slot.id == node.id:
                continue
        found.append(node)
    return found


def _shared_loop(use: Node, definition: Node) -> bool:
    """Whether one loop encloses both the use and the assignment.

    Inside a loop, a use textually above the assignment still reads what the
    assignment wrote on the previous pass, so the order on the page is not the
    order in time. Outside one, it reads whatever was there before.
    """
    scope = use.parent
    while scope is not None:
        if scope.type in LOOPS and _inside(definition, scope):
            return True
        scope = scope.parent
    return False
