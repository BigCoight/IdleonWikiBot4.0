"""The terms of the game's stat formulas, read from the bundle's own code.

A stat is a formula, and a formula is built from terms. Three kinds reach a
row of the game's data or a value the player holds:

===== ========================================================================
call  ``_customBlock_StampBonusOfTypeX("BaseMinEff")``: a block called with its
      arguments. Where the arguments are literals they are the key of a row --
      a stamp's effect key, a talent's number, a ballot's index.
table ``getGameAttribute("DNSM").h.AlchBubbles.h.MinEff``: a value the game
      totals elsewhere into its ``DNSM`` table, read by key or by index.
save  ``getGameAttribute("Lv0")[1]``: the player's own save or state.
===== ========================================================================

**A term is read from the parse tree, never from the text.** The bundle is
minified and the same call is ``m._customBlock_X(...)`` in one rule and
``w._customBlock_X(...)`` in the next; the receiver is not part of the term.

**A call to another stat is a reference, not a term.** ``SkillStats("AllEfficiencies")``
inside Mining Efficiency is followed into that stat's own terms
(:meth:`Formulas.leaves`), and the chain it came through is kept, so a bonus
found that way says it was found through All Efficiencies.

**A value the rule writes and then reads is its own working, not a term.** Mining
Efficiency sets ``DNSM.SkillStatsDN`` and reads it back; such reads are dropped.
A local the rule binds to the ``DNSM`` table (``var t=...getGameAttribute("DNSM")``)
is followed, so ``t.h.GfoodBonusMULTI`` is read as the table it is.

What a term's key indexes -- which repository, which field -- is not known here.
That is :mod:`core.bonuses.resolve`'s, from ``overrides/names/bonus_terms.toml``.
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.bonuses.branches import Bound, is_untaken, untaken
from idleonwikibot.core.bonuses.vocabulary import DNSM_NAMES
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import walk

#: A literal argument: a string, a number, or None where the argument is computed.
Argument = str | int | float | None


@dataclass(frozen=True, slots=True)
class Term:
    """One term of one formula."""

    #: ``call``, ``table`` or ``save``.
    kind: str
    #: The block without its prefix, the ``DNSM`` table's field, or the save's name.
    name: str
    #: The call's arguments, the table's key, or the save's literal indexes.
    args: tuple[Argument, ...] = ()

    def block_argument(self, target: str) -> str:
        """The arguments a whole-block rule ``target`` is read with (``TalentEnh(79)`` gives ``79``), "" for a
        keyed rule. A keyed rule's argument is its name (``SkillStats.AllSkillxpz``); a block with no
        dispatch (``TalentEnh.TalentEnh``) branches on its argument inside, and the argument is otherwise lost.
        """
        if target != f"{self.name}.{self.name}" or not self.args:
            return ""
        return ", ".join("" if one is None else f"{one:g}" if isinstance(one, int | float) else str(one)
                         for one in self.args)

    def __str__(self) -> str:
        shown = ", ".join("·" if one is None else repr(one) for one in self.args)
        if self.kind == "call":
            return f"{self.name}({shown})"
        if self.kind == "table":
            return f"DNSM.{self.name}[{shown}]" if self.args else f"DNSM.{self.name}"
        return f"save.{self.name}[{shown}]" if self.args else f"save.{self.name}"


def _literal(node: Node, source: bytes) -> Argument:
    """A literal's value, or None for anything computed."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    if node.type == "string":
        return text_of(node, source)[1:-1]
    if node.type == "number":
        value = float(text_of(node, source))
        return int(value) if value.is_integer() else value
    if node.type == "unary_expression" and text_of(node, source).startswith("-"):
        inner = _literal(node.named_children[0], source)
        return -inner if isinstance(inner, int | float) else None
    return None


def game_attribute(node: Node, source: bytes) -> str | None:
    """``X`` for ``<anything>.getGameAttribute("X")``, else None."""
    if node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    if function is None or arguments is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or text_of(name, source) != "getGameAttribute":
        return None
    values = [_literal(one, source) for one in arguments.named_children]
    return values[0] if len(values) == 1 and isinstance(values[0], str) else None


def _table_field(node: Node, source: bytes, aliases: frozenset[str]) -> tuple[str, Node] | None:
    """``(field, node)`` where ``node`` reads ``DNSM.h.<field>``, else None."""
    if node.type != "member_expression":
        return None
    name = node.child_by_field_name("property")
    holder = node.child_by_field_name("object")
    if name is None or holder is None or text_of(name, source) == "h":
        return None
    if holder.type != "member_expression":
        return None
    h = holder.child_by_field_name("property")
    table = holder.child_by_field_name("object")
    if h is None or table is None or text_of(h, source) != "h":
        return None
    is_table = game_attribute(table, source) in DNSM_NAMES or (
        table.type == "identifier" and text_of(table, source) in aliases
    )
    return (text_of(name, source), node) if is_table else None


def _key_after(node: Node, source: bytes) -> tuple[Argument, ...]:
    """The key read off a table field: ``.h.Key``, ``.h[3]`` (None where the
    index is computed), or no part at all; then each literal index read off the
    value at that key (``.h[42][9]`` is ``(42, 9)``), up to the first computed one."""
    parent = node.parent
    if parent is not None and parent.type == "member_expression" and parent.child_by_field_name("object") == node:
        h = parent.child_by_field_name("property")
        if h is None or text_of(h, source) != "h" or parent.parent is None:
            return ()
        node, parent = parent, parent.parent
        if parent.type == "member_expression" and parent.child_by_field_name("object") == node:
            key = parent.child_by_field_name("property")
            return (text_of(key, source) if key is not None else None, *_indexes_after(parent, source))
    if parent is not None and parent.type == "subscript_expression" and parent.child_by_field_name("object") == node:
        index = parent.child_by_field_name("index")
        return (_literal(index, source) if index is not None else None, *_indexes_after(parent, source))
    return ()


def _indexes_after(node: Node, source: bytes) -> tuple[Argument, ...]:
    """The literal subscripts read off ``node``'s value, in order, up to the first computed one."""
    found: list[Argument] = []
    while (parent := node.parent) is not None and parent.type == "subscript_expression"             and parent.child_by_field_name("object") == node:
        index = parent.child_by_field_name("index")
        value = _literal(index, source) if index is not None else None
        if value is None:
            break
        found.append(value)
        node = parent
    return tuple(found)


def _save_indexes(node: Node, source: bytes) -> tuple[Argument, ...]:
    """The literal indexes after a save read, as far as they are literal: a
    subscript's, or a keyed save's field (``BundlesReceived.h.bun_v`` is ``bun_v``)."""
    found: list[Argument] = []
    while node.parent is not None:
        parent = node.parent
        if parent.type == "member_expression" and parent.child_by_field_name("object") == node:
            field = parent.child_by_field_name("property")
            name = text_of(field, source) if field is not None else ""
            if name != "h" or parent.parent is None or parent.parent.type != "member_expression":
                break
            keyed = parent.parent.child_by_field_name("property")
            if keyed is None:
                break
            found.append(text_of(keyed, source))
            node = parent.parent
            continue
        literal = _indexes_after(node, source)[:1]
        if not literal:
            break
        found.extend(literal)
        node = parent
    return tuple(found)



def _is_written(node: Node) -> bool:
    """Whether ``node`` is the target of an assignment."""
    parent = node.parent
    while parent is not None and parent.type in ("member_expression", "subscript_expression"):
        if parent.child_by_field_name("object") != node:
            break
        node, parent = parent, parent.parent
    if parent is None:
        return False
    if parent.type in ("assignment_expression", "augmented_assignment_expression"):
        return parent.child_by_field_name("left") == node
    return False


def _aliases(root: Node, source: bytes) -> frozenset[str]:
    """The locals the code binds to the ``DNSM`` table."""
    names: set[str] = set()
    for node in walk(root):
        if node.type == "variable_declarator":
            target, value = node.child_by_field_name("name"), node.child_by_field_name("value")
        elif node.type == "assignment_expression":
            target, value = node.child_by_field_name("left"), node.child_by_field_name("right")
        else:
            continue
        if (
            target is not None
            and value is not None
            and target.type == "identifier"
            and game_attribute(value, source) in DNSM_NAMES
        ):
            names.add(text_of(target, source))
    return frozenset(names)


def _in_percent(node: Node, source: bytes) -> bool:
    """Whether ``node`` is inside a ``1 + (…)/100`` factor: a percentage the
    stat is multiplied by, not an amount added to it.

    The walk stops at the first product: a term multiplied by something before
    any ``/100`` (``2 * AchieveStatus(380)``) is still the operand of a sum, and
    the walk carries on through that sum; a term that reaches a ``/ 100`` whose
    quotient is added to a literal 1 is a percentage.
    """
    child, parent = node, node.parent
    while parent is not None:
        if parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            right = parent.child_by_field_name("right")
            op = text_of(operator, source) if operator is not None else ""
            if op == "/" and right is not None and text_of(right, source) == "100"                     and parent.child_by_field_name("left") == child:
                above = parent.parent
                while above is not None and above.type == "parenthesized_expression":
                    above = above.parent
                if above is not None and above.type == "binary_expression":
                    other = above.child_by_field_name("left")
                    if other is not None and text_of(other, source) == "1":
                        return True
                return False
        if parent.type in ("statement_block", "program", "function_expression",
                           "function_declaration", "expression_statement"):
            return False
        child, parent = parent, parent.parent
    return False


def code_terms(code: str, bound: Bound = ()) -> list[Term]:
    """Every term of one rule's code, in source order, each once, none in a branch ``bound`` rules out.

    ``code`` is the rule's statements and expression joined as the bundle runs
    them. A table field the code writes is its working, and reads of it are not
    terms.
    """
    source = code.encode()
    terms: list[Term] = []
    seen: set[Term] = set()
    for term, _ in term_nodes(parse(source).root_node, source, bound):
        if term not in seen:
            seen.add(term)
            terms.append(term)
    return terms


def term_nodes(root: Node, source: bytes, bound: Bound = ()) -> Iterator[tuple[Term, Node]]:
    """Every place a term is read in the parsed rule, in source order, outside the branches ``bound`` rules out."""
    aliases, skipped = _aliases(root, source), untaken(root, source, bound)
    written: set[str] = set()
    for node in walk(root):
        found = _table_field(node, source, aliases)
        if found is not None and _is_written(node):
            written.add(found[0])
    for node in (one for one in walk(root) if not is_untaken(one, skipped)):
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            arguments = node.child_by_field_name("arguments")
            name = function.child_by_field_name("property") if function is not None and function.type == "member_expression" else function
            if name is not None and arguments is not None:
                called = text_of(name, source)
                if called.startswith("_customBlock_"):
                    yield (Term("call", called.removeprefix("_customBlock_"),
                                tuple(_literal(one, source) for one in arguments.named_children)), node)
                    continue
            attribute = game_attribute(node, source)
            if attribute is not None and attribute not in DNSM_NAMES and not _is_written(node):
                yield Term("save", attribute, _save_indexes(node, source)), node
            continue
        found = _table_field(node, source, aliases)
        if found is None or found[0] in written or _is_written(node):
            continue
        yield Term("table", found[0], _key_after(found[1], source)), node


def code_percent(code: str) -> frozenset[Term]:
    """The call terms of ``code`` that sit only inside ``1 + (…)/100`` factors."""
    source = code.encode()
    root = parse(source).root_node
    places: dict[Term, set[bool]] = {}
    for node in walk(root):
        if node.type != "call_expression":
            continue
        function = node.child_by_field_name("function")
        arguments = node.child_by_field_name("arguments")
        name = function.child_by_field_name("property") if function is not None and function.type == "member_expression" else function
        if name is None or arguments is None:
            continue
        called = text_of(name, source)
        if not called.startswith("_customBlock_"):
            continue
        term = Term("call", called.removeprefix("_customBlock_"),
                    tuple(_literal(one, source) for one in arguments.named_children))
        places.setdefault(term, set()).add(_in_percent(node, source))
    aliases = _aliases(root, source)
    for node in walk(root):
        found = _table_field(node, source, aliases)
        if found is None or _is_written(node):
            continue
        term = Term("table", found[0], _key_after(found[1], source))
        places.setdefault(term, set()).add(_in_percent(found[1], source))
    return frozenset(term for term, where in places.items() if where == {True})

