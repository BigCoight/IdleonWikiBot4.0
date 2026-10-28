"""The per-branch shape: one reading of each branch of a dispatch, keyed by the branch.

The game writes many tables as a branch per key, and what a branch gives is
not always one literal: ``"AmpDebuff"==e`` answers each amplifier ``t`` with a
formula of its level, ``0==t?(5e3+800*L)*Math.pow(1.25,L):1==t?...``. A
``PerBranch`` finds the branches and reads each one's code with ``arm``:

- **a chain** (``0==t ? A : 1==t ? B : C``), found as
  :class:`~facts.shapes.keyed.Keyed` finds one: around ``holds``, or the anchor's
  literal. Its keys are the numbers each test names (``"0:8"`` for tests on two
  terms), and the code given for any other key is read too;
- **a dispatch function's branches** (``if ("Key" == e) return ...``), with
  ``dispatch=True`` on a fact pointed at the block: each branch's returned
  expression, keyed by its string, as :mod:`core.logic.dispatch` finds them.

``arm`` is a hole type, read on the arm's canonical code, or a
:class:`~facts.shapes.pieces.Pieces` read inside it. The default reads a
literal, so a keyed chain of values is ``PerBranch()`` with no more said.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import Definition
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.core.logic.dispatch import scan
from idleonwikibot.facts.shapes.anchors import (
    Anchor,
    Literal,
    Prefix,
    canonical_of,
    scopes,
)
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.keyed import is_keyed_test, keyed_branches
from idleonwikibot.facts.shapes.pattern import matches, pattern
from idleonwikibot.facts.shapes.pieces import Pieces


def keyed_chain_around(tree: Canon, start: int, end: int) -> Canon | None:
    """The first link of the keyed chain holding the code at ``start..end``.

    A link is a ternary, an ``if`` or an ``&&`` whose test is a key test; an
    ``if``'s else is a block around the next link. Climbing from the code, the
    chain's first link is the last link before something that is not one, or
    a link the code is the test of.
    """
    path: list[Canon] = []
    node: Canon | None = tree
    while node is not None:
        path.append(node)
        node = next((one for one in node.children if one.start <= start and end <= one.end), None)

    def link(one: Canon) -> bool:
        if one.kind in {"ternary", "if"} and len(one.children) >= 2:
            return is_keyed_test(one.children[0])
        return one.kind == "binary" and one.label == "&&" and len(one.children) == 2 and is_keyed_test(one.children[0])

    links = [at for at, one in enumerate(path) if link(one)]
    if not links:
        return None
    at = links[-1]
    while True:
        above = at - 1
        while above >= 0 and path[above].kind == "block":
            above -= 1
        if above < 0 or not link(path[above]) or path[above + 1] is path[above].children[0]:
            return path[at]
        at = above


@dataclass(frozen=True, slots=True)
class Value:
    """A number or a string the code writes, a whole number as an ``int``: a
    keyed chain's arm, which is a value or is refused."""

    def read(self, node: Canon) -> Json:
        if node.kind in {"num", "str"} and node.value is not None:
            value = node.value
            return int(value) if isinstance(value, float) and value.is_integer() else value
        raise HoleRefused(f"`{text(node)[:80]}` is code, not a value")

    def describe(self) -> str:
        return "a number or a string"


#: How one arm is read: a hole type on its code, or pieces inside it.
type Arm = HoleType | Pieces


@dataclass(frozen=True, slots=True)
class Branches:
    """What a ``PerBranch`` read: the terms tested, each key's reading in the
    code's order, and the reading for any other key (None for a dispatch)."""

    reads: tuple[str, ...]
    keys: dict[str, Json]
    otherwise: Json
    #: Each key's code, and the other key's, for the trace.
    code: dict[str, Canon] = field(default_factory=dict)


def _record(read: Branches) -> Record:
    return {"reads": ", ".join(read.reads), "keys": read.keys, "otherwise": read.otherwise}


def _rows(read: Branches, rows: tuple[str, str]) -> Record:
    """``read`` as rows (:attr:`PerBranch.rows`)."""
    into, name = rows
    def row(key: str | None, value: Json) -> dict[str, Json]:
        number = int(key) if key is not None and key.lstrip("-").isdigit() else key
        return {name: number, **(value if isinstance(value, dict) else {"value": value})}

    listed: list[Json] = [row(key, value) for key, value in read.keys.items()]
    return {into: listed + [row(None, read.otherwise)] if read.otherwise is not None else listed}


@dataclass(frozen=True, eq=False)
class PerBranch:
    """A reading per branch, as one record. Compared and hashed as itself."""

    anchor: Anchor | None = None
    holds: str | float | None = None
    #: Read the branches of the dispatch function the fact is pointed at.
    dispatch: bool = False
    #: A pattern whose ``$chain`` hole is the chain, matched once in the
    #: anchor's scopes: a chain known by the code around it
    #: (``Divinity("BlessingMaxLV", 0, 0) > $_ && $chain``).
    around: str | None = None
    arm: Arm = field(default_factory=Value)
    #: How the code for any other key is read; None reads it as an arm.
    otherwise: Arm | None = None
    record: Callable[[Branches], Record] = field(default=_record)
    #: Of the chains around ``holds``, the one testing this term.
    reads: str | None = None
    #: ``(into, key)``: the branches as ``{into: [{key: k, **reading}]}`` in the
    #: code's order, the other key's last with ``None``; a whole-number key as a
    #: number, a reading that is not a mapping under ``value``.
    rows: tuple[str, str] | None = None
    #: The record is each key's reading alone.
    keys: bool = False

    def __call__(self, node: Node, source: bytes) -> Record:
        read = self.read(node, source)
        if self.keys:
            return read.keys
        return _rows(read, self.rows) if self.rows is not None else self.record(read)

    def read(self, node: Node, source: bytes) -> Branches:
        """Every branch's reading.

        Raises:
            FactNotFound: If there is no chain or dispatch, a key is tested
                twice, or an arm does not read, naming its key.
        """
        arms, otherwise, reads = self._dispatch(node, source) if self.dispatch else self._chain(node, source)
        keys: dict[str, Json] = {}
        code: dict[str, Canon] = {}
        for found, arm in arms:
            value = self._read(arm, source, found, None)
            for key in found:
                if key in keys:
                    raise FactNotFound(f"the branches test {key} twice")
                keys[key] = value
                code[key] = arm
        other = None
        if otherwise is not None:
            other = self._read(otherwise, source, ["any other"], self.otherwise)
            code[""] = otherwise
        return Branches(reads, keys, other, code)

    def _chain(self, node: Node, source: bytes) -> tuple[list[tuple[list[str], Canon]], Canon | None, tuple[str, ...]]:
        subjects, arms, otherwise = keyed_branches(self.chain(node, source))
        return arms, otherwise, tuple(text(one) for one in subjects)

    def chain(self, node: Node, source: bytes) -> Canon:
        """The chain: around ``holds`` (or the anchor's literal) in the anchor's
        scopes, else the scope itself.

        Raises:
            FactNotFound: If the anchor is absent, or the literal sits in no
                keyed chain, or in two.
        """
        trees = scopes(node, source, self.anchor)
        if not trees:
            raise FactNotFound(f"{self.anchor} is not in this build")
        if self.around is not None:
            wanted = pattern(self.around)
            chains = {
                (bound["chain"].start, bound["chain"].end): bound["chain"]
                for tree in trees for one in tree.walk() for bound in matches(wanted, one) if "chain" in bound
            }
            if len(chains) != 1:
                raise FactNotFound(f"{len(chains)} chains sit where `{self.around[:60]}` finds one")
            return next(iter(chains.values()))
        held = self.holds if self.holds is not None else self.anchor.value if isinstance(self.anchor, Literal) else None
        prefix = self.anchor if self.holds is None and isinstance(self.anchor, Prefix) else None
        if held is None and prefix is None:
            return trees[0]
        found: dict[tuple[int, int], Canon] = {}
        for tree in trees:
            for one in tree.walk():
                if one.kind not in {"str", "num"}:
                    continue
                if (one.value == held) if prefix is None else prefix.holds_value(one.value):
                    chain = keyed_chain_around(tree, one.start, one.end)
                    if chain is not None and (self.reads is None or self.reads in {text(t) for t in keyed_branches(chain)[0]}):
                        found[(chain.start, chain.end)] = chain
        if len(found) != 1:
            raise FactNotFound(f"{held if prefix is None else prefix!r} sits in {len(found)} keyed chains, not one")
        return next(iter(found.values()))

    def _dispatch(self, node: Node, source: bytes) -> tuple[list[tuple[list[str], Canon]], None, tuple[str, ...]]:
        function = node.parent
        parameters = function.child_by_field_name("parameters") if function is not None else None
        if parameters is None:
            raise FactNotFound("the block's body is not a function's")
        names = tuple(source[one.start_byte : one.end_byte].decode() for one in parameters.named_children)
        definition = Definition(name="", owner="", body=node, parameters=names, offset=node.start_byte)
        arms: list[tuple[list[str], Canon]] = []
        for branch in scan(definition, source).taken:
            body = branch.body
            while body.type == "statement_block" and len(body.named_children) == 1:
                body = body.named_children[0]
            if body.type == "return_statement" and body.named_children:
                body = body.named_children[0]
            elif not branch.returns_expression:
                continue
            arms.append(([branch.key], canonical_of(body)))
        if not arms:
            raise FactNotFound("the block dispatches on no key")
        return arms, None, (names[0],)

    def _read(self, arm: Canon, source: bytes, keys: list[str], reader: Arm | None) -> Json:
        read = self.arm if reader is None else reader
        try:
            if isinstance(read, Pieces):
                values = read.values([arm], source)
                return read.record(values) if read.record is not None else values
            reading = getattr(read, "read_from", None)
            found: Json = reading(arm, source) if reading is not None else read.read(arm)
            return found
        except (HoleRefused, FactNotFound) as error:
            raise FactNotFound(f"branch {', '.join(keys)}: {error}") from error


@dataclass(frozen=True, eq=False)
class Keyed(PerBranch):
    """A keyed chain of values, ``{"reads", "keys", "otherwise"}``: a
    :class:`PerBranch` whose arms are literals."""
