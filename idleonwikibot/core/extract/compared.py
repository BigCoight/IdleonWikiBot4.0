"""The game reading a save slot and calling one of its own blocks at that index.

:mod:`extract.paired` finds ``save.TowerInfo[9 + t]`` read beside
``CustomLists.TowerInfo[9 + t][2]`` and concludes the container is indexed by
that table's rows. There is a second thing on the other side of an index, and it
is not a table. From ``ConstructionRoom``::

    c.asNumber(a.engine.getGameAttribute("TowerInfo")[66 + i])
        >= p._customBlock_WorkbenchStuff("TowerBuildReq", i, 0)

``save.TowerInfo[66 + i]`` is measured against ``TowerBuildReq`` for the same
``i``, in one expression. That says slot ``66 + i`` holds something on the same
scale as the *i*-th tower's build requirement -- a fact about the slot, in the
developer's own word for it.

**This route names nothing and is not allowed to.** ``TowerBuildReq`` is what
the slot is compared against, not what the slot is called: a container of
progress towards a requirement and a container of the requirement itself are
both "measured against TowerBuildReq" and are not the same thing. The route
carries ``names_alone = False`` for the reason the write inference does -- what
it is worth is reaching the slot, and reaching it in a way nothing else does.

## What makes it evidence rather than proximity

**The index has to be the call's own argument, plus or minus a whole number.**
That is the test that does the work, and it is arithmetic rather than judgement.
Measured on 1.20d, **869 sites** reach it -- a save read and a call the game
named, sharing a sub-expression inside one expression. It keeps 739 of them over
114 route pairs, sets 17 aside as strides, and **rejects 113 sites across 20
route pairs, 19 of which it rejects everywhere**. So a form of this route without
the test would report 133 route pairs of which 19 are wrong: **14.3% of the
pairs, 13.0% of the sites.** Every one of the nineteen is indexed by something
else on reading: ``save.StampLevel[e / 1000]`` beside ``StampDetails(e)``,
``save.PetsStored[GenINFO[22][s]]`` beside ``PetStuff("TotalDMG", s)``,
``save.OptionsListAccount[388 + ArcaneUpg[row][3]]`` beside
``ArcaneType("ArcaneUpgCost", row)``. In each the call is indexed by the shared
name and the slot is indexed by what was done to it afterwards. The count is
carried on :attr:`Comparisons.refused` and recomputed every run rather than
recorded here and trusted: a reach printed without its refusals is a number
nobody can weigh.

**The call has to be one the game's author wrote.** ``_customBlock_`` survives
minification and marks it. Without that test the route keeps **535 route pairs
rather than 117**, the difference being engine plumbing -- ``asNumber``,
``round``, ``getGameAttribute`` -- read at the index because everything near an
index is.

**Both reads have to be in one expression**, on :func:`paired.one_expression`'s
test, and **the shared side must not be a literal**. Those two are decision
234's, restated: two things read at ``[0]`` near each other are near each other.
Dropped in turn, the ladder runs 117 route pairs, 535, 596 and 1,689; without
the save-key guard as well it is 2,667 pairs over 35,843 sites.

**A multiplied index is not this route.** ``save.ForgeItemOrder[3 * t]`` beside
``ForgeInterval(t)`` is a true correspondence and a different claim -- every
third slot, not the slot at an offset -- so it is refused here and counted, in
:attr:`Comparisons.strided`. Six route pairs over 17 sites on 1.20d, all of them
the forge.

**117 comparisons over 739 sites across 35 containers** come out of all that:
``save.FarmPlot`` against ``FarmingStuffs("GrowthReq")`` 101 times,
``save.Ninja`` against ``Ninja("KOtime")`` 19, ``save.Boats`` against
``Sailing("BoatSpeed")`` 8.

## What would refute one

A container whose slots at ``offset + i`` are a different thing per *i* from the
call's *i*: the route claims the two are indexed alike and says nothing about
what the slot holds, so what refutes it is the index and never the value. The
offsets are checkable against the runs the loops walk -- 52 of the 125 distinct
offsets on 1.20d fall exactly on the first slot of a run -- and an offset that
falls inside a block rather than on its edge is reported as that.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from dataclasses import dataclass, field

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.index_expressions import Shape, shape_of, unwrap, walk
from idleonwikibot.core.extract.paired import one_expression
from idleonwikibot.core.extract.save_keys import find_save_entries
from idleonwikibot.core.extract.writes import attribute_of, function_name

#: The prefix the game's author's own callable blocks carry. The minifier leaves
#: it alone, so it is the one thing separating a function somebody wrote from a
#: renamed engine helper.
BLOCK = "_customBlock_"

#: How far apart the save read and the call may be before this stops looking.
#: The test that matters is :func:`paired.one_expression`; this only keeps the
#: scan from reading the whole bundle for every one of its 49,536 save reads.
WINDOW = 300


@dataclass(frozen=True, slots=True)
class Site:
    """One place the game reads a slot and calls the block at that index."""

    #: The index expression as the game spells it, with its casts peeled off.
    index: str
    #: The argument the index is built from, likewise.
    argument: str
    #: Byte offset of the save read, so a reviewer can find it.
    offset: int
    #: The function the read sits in, in the developer's own words.
    function: str


@dataclass
class Comparison:
    """One save container measured against one named call, at one offset.

    The offset is part of the key rather than a detail of a site: ``TowerInfo``
    is compared against ``WorkbenchStuff("TowerBuildReq")`` at 66 and against
    ``WorkbenchStuff("CogBuildReq")`` at 62, and those are two facts about two
    different runs of slots. Folding them together would say the container is
    measured against both and lose which part of it is measured against which.
    """

    container: str
    #: The block's name without its ``_customBlock_`` prefix.
    call: str
    #: The block's leading string argument, where it has one. These blocks are
    #: dispatchers -- ``WorkbenchStuff("TowerBuildReq", i, 0)`` -- and the string
    #: is the developer's word for the quantity, so it is the informative half.
    key: str | None
    #: What is added to the call's argument to get the slot number.
    offset: int
    sites: list[Site] = field(default_factory=list)

    @property
    def spelled(self) -> str:
        """``WorkbenchStuff("TowerBuildReq")``, as a reader would cite it."""
        return f'{self.call}("{self.key}")' if self.key else f"{self.call}()"

    @property
    def evidence(self) -> str:
        """What the route saw, quoted closely enough for a reader to check."""
        where = f"`save.{self.container}[{self.offset} + i]`"
        times = "once" if len(self.sites) == 1 else f"{len(self.sites)} times"
        return (
            f"the game reads {where} and calls `{self.spelled}` on `i` in one "
            f"expression, {times}"
        )


@dataclass
class Comparisons:
    """Every comparison found, and the ones refused for being a stride.

    The strided ones are kept rather than dropped because they are true and
    because their shape is the finding: a container walked at ``3 * t`` is three
    interleaved properties of one row, which is what a striped block is with the
    stripes the other way round.
    """

    found: list[Comparison] = field(default_factory=list)
    #: ``(container, call, key, stride)`` and how many sites, for the report.
    strided: dict[tuple[str, str, str | None, int], int] = field(default_factory=dict)
    #: Sites where a saved container's read and a block the game named shared a
    #: sub-expression inside one expression, and the index was **not** that
    #: sub-expression plus or minus a whole number. The false-positive count,
    #: counted every run rather than asserted once: it is the difference between
    #: this route and the loose form of it, and a route whose reach is printed
    #: without it is a reach nobody can weigh.
    refused: int = 0

    @property
    def sites(self) -> int:
        return sum(len(one.sites) for one in self.found)

    @property
    def false_positive_rate(self) -> float:
        """What share of the candidates the arithmetic test threw out.

        The denominator is everything that got as far as the test -- kept,
        strided and refused -- because that is the population the loose form of
        this route would have reported.
        """
        seen = self.sites + sum(self.strided.values()) + self.refused
        return self.refused / seen if seen else 0.0


def find_comparisons(tree: Tree) -> Comparisons:
    """Every save slot the bundle measures against a call at the same index.

    Returns:
        One :class:`Comparison` per ``(container, call, key, offset)``, most
        sites first, and the strided correspondences counted beside them. A
        container compared against two blocks comes back twice: that is a fact
        about two runs of it, not a tie for this to break.
    """
    saved = {entry.attribute for entry in find_save_entries(tree)}
    reads, calls = _both_sides(tree, saved)
    offsets = [where for where, _, _, _ in calls]
    found: dict[tuple[str, str, str | None, int], Comparison] = {}
    strided: dict[tuple[str, str, str | None, int], int] = {}
    refused = 0
    for node, container, index in reads:
        parts = _sub_expressions(index)
        first = bisect_left(offsets, node.start_byte - WINDOW)
        last = bisect_right(offsets, node.start_byte + WINDOW)
        for _, call, name, given in calls[first:last]:
            matched = _shared(given, parts)
            if matched is None or not one_expression(node, call):
                continue
            spelled, argument = matched
            step = _against(index, spelled)
            if step is None:
                refused += 1
                continue
            offset, stride = step
            key = _leading_key(given)
            if stride != 1:
                where = (container, name, key, stride)
                strided[where] = strided.get(where, 0) + 1
                continue
            comparison = found.setdefault(
                (container, name, key, offset),
                Comparison(container, name, key, offset),
            )
            comparison.sites.append(
                Site(
                    index=nodes.own_text(unwrap(index)),
                    argument=spelled,
                    offset=node.start_byte,
                    function=function_name(node),
                )
            )
    ordered = sorted(
        found.values(), key=lambda one: (-len(one.sites), one.container, one.offset)
    )
    return Comparisons(found=ordered, strided=strided, refused=refused)


def _both_sides(
    tree: Tree, saved: frozenset[str] | set[str]
) -> tuple[
    list[tuple[Node, str, Node]], list[tuple[int, Node, str, list[Node]]]
]:
    """The save reads worth pairing, and the calls that could pair with one.

    Collected in one walk because the tree is 25 MB and walking it twice to ask
    two questions of the same nodes is the cost this module could not afford.
    """
    reads: list[tuple[Node, str, Node]] = []
    calls: list[tuple[int, Node, str, list[Node]]] = []
    for node in walk(tree.root_node):
        if node.type == "subscript_expression":
            base = node.child_by_field_name("object")
            index = node.child_by_field_name("index")
            if base is None or index is None:
                continue
            if shape_of(index) is Shape.LITERAL:
                continue
            container = attribute_of(base)
            if container is not None and container in saved:
                reads.append((node, container, index))
        elif node.type == "call_expression":
            name = _block_called(node)
            arguments = node.child_by_field_name("arguments")
            if name is None or arguments is None:
                continue
            given = [
                child for child in arguments.named_children if child.type != "comment"
            ]
            calls.append((node.start_byte, node, name, given))
    calls.sort(key=lambda one: one[0])
    return reads, calls


def _block_called(node: Node) -> str | None:
    """``p._customBlock_WorkbenchStuff(…)`` -> ``WorkbenchStuff``."""
    function = node.child_by_field_name("function")
    if function is None:
        return None
    if function.type == "member_expression":
        name = function.child_by_field_name("property")
        spelled = nodes.own_text(name) if name is not None else ""
    elif function.type == "identifier":
        spelled = nodes.own_text(function)
    else:
        return None
    return spelled[len(BLOCK) :] if spelled.startswith(BLOCK) else None


def _sub_expressions(index: Node) -> dict[str, Node]:
    """Every part of the index expression, by the text it is spelled with."""
    found: dict[str, Node] = {}
    for node in walk(index):
        found.setdefault(nodes.own_text(unwrap(node)), node)
    found.setdefault(nodes.own_text(unwrap(index)), index)
    return found


#: Node types whose whole content is written into the source. A shared side that
#: is one of these is shared with everything: ``f("TerritoryID", …)`` beside
#: ``save.Pets[27 + 4 * Breeding("TerritoryID", …)]`` matches on the string and
#: says nothing, and four of the nineteen measured false positives are that.
LITERALS = frozenset({"number", "string", "true", "false", "null", "undefined"})


def _shared(given: list[Node], parts: dict[str, Node]) -> tuple[str, Node] | None:
    """The first argument of this call that also appears inside the index."""
    for argument in given:
        bare = unwrap(argument)
        if bare.type in LITERALS:
            continue
        spelled = nodes.own_text(bare)
        if spelled in parts:
            return spelled, argument
    return None


def _leading_key(given: list[Node]) -> str | None:
    """The dispatch string a block is called with, where it takes one."""
    if not given or given[0].type != "string":
        return None
    return nodes.own_text(given[0]).strip("\"'")


def _against(index: Node, spelled: str) -> tuple[int, int] | None:
    """``(offset, stride)`` for an index built out of ``spelled``, or ``None``.

    ``66 + i`` against ``i`` is ``(66, 1)``; ``3 * t + 2`` against ``t`` is
    ``(2, 3)``; anything else -- a division, a table read, another call's result
    -- is ``None``, and that ``None`` is the false-positive test this module
    rests on. Only ``+``, ``-`` and ``*`` by a whole number are followed: those
    are the three the game writes, and each keeps a run of the call's arguments
    a run of slots.

    ``k - i`` is refused rather than followed. It walks the slots backwards, so
    an offset recorded for it would describe a block that runs the other way,
    and a block boundary read off it would be wrong at both ends.
    """
    bare = unwrap(index)
    if nodes.own_text(bare) == spelled:
        return 0, 1
    if bare.type != "binary_expression":
        return None
    operator = bare.child_by_field_name("operator")
    left = bare.child_by_field_name("left")
    right = bare.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    written = nodes.own_text(operator)
    first, second = unwrap(left), unwrap(right)
    if written == "*":
        return _multiplied(first, second, spelled)
    if written not in ("+", "-"):
        return None
    if _is_whole(second):
        inner = _against(first, spelled)
        step = int(nodes.own_text(second)) * (-1 if written == "-" else 1)
        return None if inner is None else (inner[0] + step, inner[1])
    if _is_whole(first) and written == "+":
        inner = _against(second, spelled)
        return None if inner is None else (inner[0] + int(nodes.own_text(first)), inner[1])
    return None


def _is_whole(node: Node) -> bool:
    """Whether this operand is a whole number written into the source."""
    return node.type == "number" and nodes.own_text(node).isdigit()


def _multiplied(left: Node, right: Node, spelled: str) -> tuple[int, int] | None:
    """``3 * t`` against ``t``, which is a stride and not an offset."""
    for side, other in ((left, right), (right, left)):
        if nodes.own_text(side) == spelled and _is_whole(other):
            return 0, int(nodes.own_text(other))
    return None
