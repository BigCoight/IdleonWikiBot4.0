"""The game reading a save slot and a shipped row at the same index, together.

``save.OptionsListAccount[369]`` is a number nothing explains, and every route
this project has tried reads the *value*: what the game puts there, or what
somebody who parses real saves calls it. There is a third thing to read, and the
maintainer found it rather than the tooling.

From ``AtomCollider``::

    (1 + (asNumber(getGameAttribute("TowerInfo")[9 + t | 0]) - 1)
       * asNumber(getGameAttribute("CustomLists").h.TowerInfo[9 + t | 0][2]) / 100)

``save.TowerInfo[9 + t]`` is a level and ``CustomLists.TowerInfo[9 + t]`` is that
tower's shipped row, column 2 its bonus per level. **The same index expression,
in one expression, ninety times.** The game is saying, in its own code, that the
save container is indexed by that table's rows -- and the table's first column is
the name it draws on screen. That is the bundle's own word: it owes nothing to
Idleon Efficiency and nothing to a ``*Repo.ts``.

## What makes it evidence rather than proximity

**The index must not be a literal, and both reads must be in one expression.**
Loosened to "within 300 bytes, any index" the route finds 51 pairings, and among
them ``save.Research[1]`` against ``Research[1]`` -- the shipped namesake
naming the player's slots, measured putting wrong labels on 13 slots in 14. Two arrays read at ``[0]`` near each other is
proximity, and proximity is the size coincidence in another costume. Tightened,
the route finds **28 alignments over 390 sites and every false positive a reader
can name disappears** -- ``Research[1]``, ``Breeding`` against ``PetStats[1]``,
``GemItemsPurchased`` against ``NinjaInfo[10]``.

**The container must be one the game's own serialiser saves.** Without that the
route pairs the engine's scratch state with whatever is drawn beside it:
``Number2Letter`` is a lookup from 0 to ``"a"``, read at the same index as the
thing being labelled, and it comes out "aligned" to four unrelated tables at
once.

**A shared name is still not evidence.** A name taken because two names match
is refused everywhere in this project; nothing here reads a name at all. Two of the strongest alignments share no
name -- ``save.AnvilPA`` with ``AnvilProductionInfo``, ``save.MapBon`` with
``MapAFKtarget`` -- and a pairing that matched by name and never by a shared
index expression is not found here.

**What would refute one.** A real save shorter than the table it is aligned to,
which refutes the tail; or one container aligned to two tables whose rows
disagree. Both are reported rather than resolved.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from dataclasses import dataclass, field

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.index_expressions import Shape, peel, shape_of, walk
from idleonwikibot.core.extract.save_keys import find_save_entries
from idleonwikibot.core.extract.writes import attribute_of

#: The attribute every shipped table is reached through:
#: ``getGameAttribute("CustomLists").h.TowerInfo``.
SHIPPED = "CustomLists"

#: How far apart the two reads may be before this stops looking. The test that
#: matters is the shared ancestor; this only keeps the pairing from scanning the
#: whole bundle for every one of its save reads.
WINDOW = 300

#: Node types that end an expression. A shared ancestor of one of these kinds
#: means the two reads are in the same *statement* or the same function, which
#: is proximity: the loop body that reads a save container and, forty tokens
#: later, an unrelated table.
STATEMENTS = frozenset(
    {
        "program",
        "statement_block",
        "expression_statement",
        "function_expression",
        "arrow_function",
        "function_declaration",
        "method_definition",
        "class_body",
        "for_statement",
        "if_statement",
        "while_statement",
        "switch_case",
        "return_statement",
    }
)


@dataclass(frozen=True, slots=True)
class Site:
    """One place the game reads both at the same index."""

    #: The index expression, as the game spells it with its casts peeled off.
    index: str
    #: Byte offset of the save read, so a reviewer can find it.
    offset: int


@dataclass
class Alignment:
    """One save container indexed by one shipped table's rows."""

    container: str
    table: str
    sites: list[Site] = field(default_factory=list)

    @property
    def indexes(self) -> tuple[str, ...]:
        """The distinct index expressions, commonest first."""
        counted: dict[str, int] = {}
        for site in self.sites:
            counted[site.index] = counted.get(site.index, 0) + 1
        return tuple(sorted(counted, key=lambda one: (-counted[one], one)))

    @property
    def evidence(self) -> str:
        """What the route saw, quoted closely enough for a reader to check."""
        spelled = ", ".join(f"`{one}`" for one in self.indexes[:3])
        return (
            f"the game reads `save.{self.container}` and "
            f"`CustomLists.{self.table}` at the same index in one expression, "
            f"{len(self.sites)} times, at {spelled}"
        )


def find_alignments(tree: Tree) -> list[Alignment]:
    """Every save container the bundle indexes by a shipped table's rows.

    Returns:
        One alignment per ``(container, table)``, most sites first. A container
        aligned to two tables comes back twice: that is a finding for a reader,
        not a tie for this to break.
    """
    saved = {entry.attribute for entry in find_save_entries(tree)}
    saves: list[tuple[Node, str, str]] = []
    tables: list[tuple[int, Node, str, str]] = []
    for node in walk(tree.root_node):
        if node.type != "subscript_expression":
            continue
        base = node.child_by_field_name("object")
        index = node.child_by_field_name("index")
        if base is None or index is None:
            continue
        if shape_of(index) is Shape.LITERAL:
            # Two arrays read at `[0]` near each other are near each other.
            # This is where the shipped namesake's confusion would enter.
            continue
        spelled = nodes.own_text(peel(index))
        container = attribute_of(base)
        if container is not None and container in saved:
            saves.append((node, container, spelled))
            continue
        table = _shipped_table(base)
        if table is not None:
            tables.append((node.start_byte, node, table, spelled))

    tables.sort(key=lambda one: one[0])
    offsets = [one[0] for one in tables]
    found: dict[tuple[str, str], Alignment] = {}
    for node, container, spelled in saves:
        first = bisect_left(offsets, node.start_byte - WINDOW)
        last = bisect_right(offsets, node.start_byte + WINDOW)
        for _, other, table, written in tables[first:last]:
            if written != spelled or not one_expression(node, other):
                continue
            alignment = found.setdefault(
                (container, table), Alignment(container, table)
            )
            alignment.sites.append(Site(spelled, node.start_byte))
    return sorted(found.values(), key=lambda one: (-len(one.sites), one.container))


def _shipped_table(base: Node) -> str | None:
    """``getGameAttribute("CustomLists").h.TowerInfo`` -> ``TowerInfo``."""
    if base.type != "member_expression":
        return None
    inner = base.child_by_field_name("object")
    name = base.child_by_field_name("property")
    if inner is None or name is None or inner.type != "member_expression":
        return None
    call = inner.child_by_field_name("object")
    haxe = inner.child_by_field_name("property")
    if call is None or haxe is None or nodes.own_text(haxe) != "h":
        return None
    return nodes.own_text(name) if attribute_of(call) == SHIPPED else None


def one_expression(left: Node, right: Node) -> bool:
    """Whether these two reads sit inside one expression.

    The test is the *kind* of their nearest common ancestor. Sharing a statement
    block is sharing a neighbourhood; sharing a binary, a ternary or an argument
    list is being computed together, which is what the claim rests on.

    Public because two routes rest on it and they have to make the same test:
    this one pairs a save read with a shipped row, and :mod:`extract.compared`
    pairs one with a call. A second copy of the test that drifted would let one
    of them accept the proximity the other refuses, with nothing saying which.
    """
    seen = {(node.start_byte, node.end_byte) for node in _ancestors(left)}
    for node in _ancestors(right):
        if (node.start_byte, node.end_byte) in seen:
            return node.type not in STATEMENTS
    return False


def _ancestors(node: Node) -> list[Node]:
    found: list[Node] = []
    current: Node | None = node
    while current is not None:
        found.append(current)
        current = current.parent
    return found
