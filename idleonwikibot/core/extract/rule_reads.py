"""What a rule reads, by kind, and the branches it calls: read from the rule's own code.

A rule the facts pass stores is run against a build (:mod:`core.logic.rule_environment`), and the
runner takes nothing from a caller but the page's inputs. So the fact says where each term the rule
reads comes from, in the same words the runner names terms with (:func:`core.logic.term_names.term_name`):

- **argument**: a parameter of the rule (``t``, ``i``);
- **data**: a section of the build, read as ``CustomLists.h.<section>``;
- **attribute**: any other game attribute (``Holes``, ``OptionsListAccount``, ``DNSM``,
  ``DoOnceREAL``): the player's save, the game's scratch map or a count it keeps, which the runner
  tells apart from the build;
- **engine**: the engine's own state: a call on a module the minifier names
  (``engine.getCurrentSceneName()``), a server variable, a random draw, the actor ``this``;
- **call**: another rule, ``<Block>.<key>`` for a branch of a dispatch and ``<Function>`` for a
  whole function (``Log2``);
- **unknown**: anything else, which the runner refuses by name when it reaches it.

The branches a rule calls are found in the same bundle (:func:`called_branches`) and stored with it.
A dispatch that hands every key it does not hold to another (``_customBlock_Holes`` ends in
``_customBlock_Holes2(e,t,i)``) is followed as the code writes it.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition, Rooted, find_definitions
from idleonwikibot.core.logic.dispatch import Branch, dispatch_by_function
from idleonwikibot.core.logic.rule_math import CONVERSIONS
from idleonwikibot.core.logic.term_names import (
    ATTRIBUTE_CALLS,
    BLOCK,
    MODULE_ALIAS,
    term_name,
)

#: The game attribute whose ``h`` map holds the build's sections.
LISTS = "CustomLists"

#: Calls on a module the minifier names that are the engine's library, not its state.
LIBRARY = frozenset({*CONVERSIONS, "__cast", "contains", "replace"})

#: Names a rule reads that are the language's own.
LANGUAGE = frozenset({"Math", "undefined", "null", "NaN", "Infinity", "Object", "StringTools"})


@dataclass
class Reads:
    """Every term one branch reads, by kind; each kind sorted when stored."""

    arguments: set[str] = field(default_factory=set)
    data: set[str] = field(default_factory=set)
    attributes: set[str] = field(default_factory=set)
    engine: set[str] = field(default_factory=set)
    calls: set[str] = field(default_factory=set)
    unknown: set[str] = field(default_factory=set)
    #: Every term name the branch reads, for checking a declared page input against.
    terms: set[str] = field(default_factory=set)
    #: Each call's term names as the branch writes them (``Holes("GambitPts",777,0)``), by call.
    call_terms: dict[str, set[str]] = field(default_factory=dict)
    #: Each argument that picks a row of a section: the section, and the indices before it (a
    #: number, or an argument picking an outer row): ``i`` in ``HoleFountUPG[t][i]`` is ``("HoleFountUPG", ("t",))``.
    indexes: dict[str, tuple[str, tuple[int | str, ...]]] = field(default_factory=dict)
    #: The save slots read by number, by attribute and the numbers (``Holes[11][9]``; ``Holes[1][t]`` is ``(1,)``).
    slots: set[tuple[str, tuple[int, ...]]] = field(default_factory=set)

    def followed(self, set_by_page: set[str]) -> set[str]:
        """The calls to store: every call but one each of whose uses is a term a page sets."""
        return {call for call in self.calls if not (call in self.call_terms and self.call_terms[call] <= set_by_page)}

    def record(self) -> dict[str, Json]:
        """The kinds as the fact stores them; ``terms`` stays with the reader."""
        kinds = {"arguments": self.arguments, "data": self.data, "attributes": self.attributes,
                 "engine": self.engine, "calls": self.calls, "unknown": self.unknown}
        found: dict[str, Json] = {kind: _listed(held) for kind, held in kinds.items() if held}
        if self.indexes:
            found["indexes"] = {name: {"section": section, "path": [*path]} for name, (section, path) in sorted(self.indexes.items())}
        if self.slots:
            found["slots"] = [{"attribute": attribute, "path": [*path]} for attribute, path in sorted(self.slots)]
        return found


def _listed(held: set[str]) -> list[Json]:
    return [*sorted(held)]


@dataclass(frozen=True, slots=True)
class RootOf:
    """A node's own tree root, as the definition finders read a tree (:class:`core.extract.locate.Rooted`)."""

    root_node: Node


def _walk(node: Node) -> Iterator[Node]:
    stack = [node]
    while stack:
        one = stack.pop()
        yield one
        stack.extend(reversed(one.named_children))


def assigned(node: Node) -> set[str]:
    """The locals a rule declares or assigns (``r=…`` in a comma sequence counts)."""
    found: set[str] = set()
    for one in _walk(node):
        target = None
        if one.type == "variable_declarator":
            target = one.child_by_field_name("name")
        elif one.type in {"assignment_expression", "augmented_assignment_expression", "for_in_statement"}:
            target = one.child_by_field_name("left")
        if target is not None and target.type == "identifier":
            found.add(nodes.own_text(target))
    return found


def _string(node: Node) -> str | None:
    return nodes.own_text(node)[1:-1] if node.type == "string" else None


def _section(node: Node) -> str | None:
    """``CustomLists.h.<section>``'s section, where ``node`` reads ``CustomLists``."""
    holder = node.parent
    if holder is None or holder.type != "member_expression" or nodes.own_text(holder.child_by_field_name("property") or holder) != "h":
        return None
    named = holder.parent
    if named is None or named.type != "member_expression":
        return None
    return nodes.own_text(named.child_by_field_name("property") or named)


def _attribute(node: Node) -> str | None:
    """The game attribute ``node`` reads, by either of the two spellings, or None."""
    if node.type == "call_expression":
        callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
        if callee is not None and callee.type == "member_expression" and arguments is not None:
            method = nodes.own_text(callee.child_by_field_name("property") or callee)
            if method in ATTRIBUTE_CALLS and len(arguments.named_children) == 1:
                return _string(arguments.named_children[0])
        return None
    if node.type == "member_expression":
        target = node.child_by_field_name("object")
        if target is not None and nodes.own_text(target).endswith("gameAttributes.h"):
            return nodes.own_text(node.child_by_field_name("property") or node)
    return None


def _call(node: Node, own: set[str]) -> tuple[str, str] | None:
    """``(kind, name)`` for a call that is a rule or the engine's state; None for arithmetic and the library."""
    callee = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        return None
    method = nodes.own_text(callee.child_by_field_name("property") or callee)
    receiver = callee.child_by_field_name("object")
    if method.startswith(BLOCK):
        block = method[len(BLOCK):]
        args = arguments.named_children
        key = _string(args[0]) if args else None
        return "call", block if key is None else f"{block}.{key}"
    if receiver is None or receiver.type != "identifier" or method in LIBRARY:
        return None
    alias = nodes.own_text(receiver)
    if alias in LANGUAGE or alias in own or len(alias) > MODULE_ALIAS:
        return None
    found = term_name(node)
    return ("engine", found) if found is not None else None


def rule_reads(code: Node, params: tuple[str, ...], also: tuple[Node, ...] = ()) -> Reads:
    """What a branch reads: its body ``code``, and any prelude statements ``also`` that run before it."""
    reads = Reads()
    parts = (*also, code)
    own = set(params) | {name for part in parts for name in assigned(part)}
    for part in parts:
        _read(part, params, own, reads)
    return reads


def _read(code: Node, params: tuple[str, ...], own: set[str], reads: Reads) -> None:
    stack = [code]
    while stack:
        one = stack.pop()
        named = term_name(one) if one.type in {"subscript_expression", "member_expression", "call_expression"} else None
        if named is not None:
            reads.terms.add(named)
        attribute = _attribute(one)
        if attribute is not None:
            section = _section(one) if attribute == LISTS else None
            (reads.data.add(section) if section is not None else reads.attributes.add(attribute))
            path = _numbered(one) if attribute != LISTS else ()
            if path:
                reads.slots.add((attribute, path))
        if one.type == "subscript_expression":
            _row_pick(one, params, reads)
            if one.type == "call_expression":
                continue
        if one.type == "call_expression":
            found = _call(one, own)
            if found is not None:
                kind, name = found
                (reads.calls if kind == "call" else reads.engine).add(name)
                if kind == "call" and named is not None:
                    reads.call_terms.setdefault(name, set()).add(named)
        elif one.type == "this":
            reads.engine.add("this")
        elif one.type == "identifier":
            _identifier(one, params, own, reads)
        stack.extend(one.named_children)


def _index(node: Node) -> Node | None:
    """A subscript's index, without the ``0|`` the minifier writes before a whole number."""
    index = node.child_by_field_name("index")
    if index is not None and index.type == "binary_expression" and nodes.own_text(index).startswith("0|"):
        return index.child_by_field_name("right")
    return index


def _numbered(node: Node) -> tuple[int, ...]:
    """The numbers a read of ``node`` is indexed by next, up to the first index that is not one."""
    path: list[int] = []
    while True:
        holder = node.parent
        while holder is not None and holder.type == "parenthesized_expression":
            node, holder = holder, holder.parent
        if holder is None or holder.type != "subscript_expression" or holder.child_by_field_name("object") != node:
            return tuple(path)
        index = _index(holder)
        if index is None or index.type != "number" or not float(parse_number(nodes.own_text(index))).is_integer():
            return tuple(path)
        path.append(int(parse_number(nodes.own_text(index))))
        node = holder


def _row_pick(node: Node, params: tuple[str, ...], reads: Reads) -> None:
    """Record an argument that picks a row of a section here: ``CustomLists.h.<section>[...][t]``."""
    index = _index(node)
    if index is None or index.type != "identifier" or nodes.own_text(index) not in params:
        return
    path: list[int | str] = []
    target = node.child_by_field_name("object")
    while target is not None and target.type in {"subscript_expression", "parenthesized_expression"}:
        if target.type == "subscript_expression":
            before = _index(target)
            if before is None or before.type not in {"number", "identifier"}:
                return
            text = nodes.own_text(before)
            if before.type == "identifier" and text not in params:
                return
            path.insert(0, int(parse_number(text)) if before.type == "number" else text)
            target = target.child_by_field_name("object")
        else:
            target = target.named_children[0] if target.named_children else None
    holder = target.child_by_field_name("object") if target is not None and target.type == "member_expression" else None
    lists = holder.child_by_field_name("object") if holder is not None and holder.type == "member_expression" else None
    if target is None or lists is None or _attribute(lists) != LISTS:
        return
    section = nodes.own_text(target.child_by_field_name("property") or target)
    reads.indexes.setdefault(nodes.own_text(index), (section, tuple(path)))


def _identifier(node: Node, params: tuple[str, ...], own: set[str], reads: Reads) -> None:
    name = nodes.own_text(node)
    holder = node.parent
    if holder is not None and holder.type == "member_expression" and holder.child_by_field_name("object") == node:
        return
    if name in params:
        reads.arguments.add(name)
    elif name not in own and name not in LANGUAGE:
        reads.unknown.add(name)
        reads.terms.add(name)


@dataclass(frozen=True, slots=True)
class Bundle:
    """Every branch of the bundle by ``<Block>.<key>`` (a whole function by its name), and where a
    dispatch hands the keys it does not hold."""

    branches: dict[str, Branch]
    forwards: dict[str, str]

    def find(self, call: str) -> Branch | None:
        """The branch answering ``call``, following each dispatch's hand-over."""
        seen: set[str] = set()
        while call not in self.branches and call not in seen:
            seen.add(call)
            block, _, key = call.partition(".")
            if not key or block not in self.forwards:
                return None
            call = f"{self.forwards[block]}.{key}"
        return self.branches.get(call)

    def keyed(self, block: str) -> list[str]:
        """Every branch of ``block``'s dispatch by its ``<Block>.<key>``: what a call with a key worked
        out at run time may reach."""
        return sorted(name for name in self.branches if name.partition(".")[0] == block and "." in name)


_BUNDLES: dict[tuple[int, int], Bundle] = {}


def bundle_of(node: Node, source: bytes) -> Bundle:
    """The branches of the bundle ``node`` belongs to, read once per bundle."""
    root = node
    while root.parent is not None:
        root = root.parent
    key = (id(source), len(source))
    if key not in _BUNDLES:
        _BUNDLES.clear()
        tree = RootOf(root)
        branches: dict[str, Branch] = {}
        for name, found in dispatch_by_function(tree, source).items():
            for branch in found.taken:
                branches[name if branch.whole else f"{name}.{branch.key}"] = branch
        _BUNDLES[key] = Bundle(branches, forwards(tree))
    return _BUNDLES[key]


def forwards(tree: Rooted) -> dict[str, str]:
    """Each dispatch whose last arm hands its own key and arguments to another block, by name."""
    found: dict[str, str] = {}
    for definition in find_definitions(tree):
        if definition.name.startswith(BLOCK):
            target = _handed_to(definition)
            if target is not None:
                found[definition.name[len(BLOCK):]] = target
    return found


def _handed_to(definition: Definition) -> str | None:
    last = _last_value(definition.body)
    if last is None or last.type != "call_expression":
        return None
    callee, arguments = last.child_by_field_name("function"), last.child_by_field_name("arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        return None
    method = nodes.own_text(callee.child_by_field_name("property") or callee)
    passed = tuple(nodes.own_text(one) for one in arguments.named_children)
    if method.startswith(BLOCK) and passed == definition.parameters:
        return method[len(BLOCK):]
    return None


def _last_value(body: Node) -> Node | None:
    """What a function returns when no branch matched: its last return, through a ternary's last arm."""
    parts = body.named_children
    if not parts or parts[-1].type != "return_statement" or not parts[-1].named_children:
        return None
    value: Node | None = parts[-1].named_children[0]
    while value is not None and value.type in {"ternary_expression", "parenthesized_expression", "sequence_expression"}:
        if value.type == "ternary_expression":
            value = value.child_by_field_name("alternative")
        else:
            value = value.named_children[-1] if value.named_children else None
    return value


def branch_reads(branch: Branch) -> Reads:
    """:func:`rule_reads` for one branch of the bundle, its prelude included."""
    return rule_reads(branch.body, branch.params, branch.prelude)


def called_branches(
    calls: set[str], bundle: Bundle, rule_of: Callable[[Branch], dict[str, Json]]
) -> tuple[dict[str, Json], list[str]]:
    """Every branch of ``calls``, and those they call, each as ``rule_of(branch)`` gives it.

    Returns:
        The records by the name each call uses, and the calls no branch answers (a block the walker
        refuses, a function returning nothing); the runner refuses those where it reaches one. A call
        whose key is worked out at run time stores every branch of its block's dispatch.
    """
    stored: dict[str, Json] = {}
    missing: list[str] = []
    todo = sorted(calls)
    while todo:
        call = todo.pop()
        if call in stored or call in missing:
            continue
        branch = bundle.find(call)
        if branch is None and "." not in call and bundle.keyed(call):
            todo.extend(bundle.keyed(call))
            continue
        try:
            record = None if branch is None else rule_of(branch)
        except FactNotFound:
            record = None
        if branch is None or record is None:
            missing.append(call)
            continue
        inner = branch_reads(branch)
        stored[call] = {**record, "reads": inner.record()}
        todo.extend(sorted(inner.calls))
    return dict(sorted(stored.items())), sorted(missing)
