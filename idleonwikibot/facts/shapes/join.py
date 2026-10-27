"""The join shape: several readers' records composed into one.

A fact often holds more than one reading: a rule and the labels the screen
writes beside it (``tiny_cog_bonus``), five rules about monsters
(``enemy_rules``). ``Join`` runs each named part on the node the fact is
pointed at and puts each part's record under its name; ``record`` reshapes the
whole where a fact's record is laid out otherwise.

**Any part refusing refuses the fact**, naming the part: a record missing one
of its readings would be published as whole.

A part pointed elsewhere than the fact is wrapped in :class:`InBlock` or
:class:`InBranch`.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import function_body
from idleonwikibot.core.extract.facts import FactNotFound, Reader, Record
from idleonwikibot.core.extract.rule_expressions import find_branch


@dataclass(frozen=True, eq=False)
class InBlock:
    """A part read on the body of ``_customBlock_<block>``, found from the whole
    bundle the fact is pointed at."""

    block: str
    read: Reader

    def __call__(self, node: Node, source: bytes) -> Record:
        return self.read(self.body(node, source), source)

    def body(self, node: Node, source: bytes) -> Node:
        """The block's body.

        Raises:
            FactNotFound: If the block is not defined.
        """
        return function_body(node, source, self.block)


@dataclass(frozen=True, eq=False)
class InBranch:
    """A part read on the branch ``key`` of ``_customBlock_<block>``: the
    expression it returns, or its statements where it runs more than a
    return. Found from the whole bundle the fact is pointed at."""

    block: str
    key: str
    read: Reader
    #: The expression the branch returns as the dispatch scan finds it
    #: (:func:`core.extract.code_literals.branch_value`), a branch the scan
    #: refuses refused.
    returned: bool = False

    def __call__(self, node: Node, source: bytes) -> Record:
        if self.returned:
            # Imported here: the dispatch scan reads the logic corpus's names.
            from idleonwikibot.core.extract.code_literals import branch_value

            return self.read(branch_value(function_body(node, source, self.block), source, self.key), source)
        return self.read(self.body(node, source), source)

    def body(self, node: Node, source: bytes) -> Node:
        """The branch's expression, or its statements.

        Raises:
            FactNotFound: If the block or the branch is missing.
        """
        branch = find_branch(function_body(node, source, self.block), source, self.key).body
        while branch.type == "statement_block" and len(branch.named_children) == 1:
            branch = branch.named_children[0]
        if branch.type == "return_statement" and branch.named_children:
            branch = branch.named_children[0]
        return branch


@dataclass(frozen=True, eq=False)
class Join:
    """Named parts, each read on the fact's node, as one record. Compared and
    hashed as itself."""

    parts: Mapping[str, Reader]
    #: The record from each part's record, by name; None is that itself.
    record: Callable[[dict[str, Any]], Record] | None = field(default=None)
    #: The parts' records as one, in the parts' order; a key two parts give refuses.
    flat: bool = False
    #: Parts whose record is laid into the record in the part's place.
    spread: tuple[str, ...] = ()
    #: Where given, the refusal when every part reads empty.
    some: str | None = None

    def __call__(self, node: Node, source: bytes) -> Record:
        read: dict[str, Any] = {}
        for name, part in self.parts.items():
            try:
                read[name] = part(node, source)
            except FactNotFound as error:
                raise FactNotFound(f"{name}: {error}") from error
        if self.some is not None and not any(read.values()):
            raise FactNotFound(self.some)
        if self.spread:
            read = {key: value for name, part in read.items()
                    for key, value in (part.items() if name in self.spread else [(name, part)])}
        if self.flat:
            merged: dict[str, Any] = {}
            for name, part in read.items():
                twice = sorted(set(merged) & set(part))
                if twice:
                    raise FactNotFound(f"{name} gives {twice}, which an earlier part gives")
                merged.update(part)
            read = merged
        return self.record(read) if self.record is not None else read


@dataclass(frozen=True, eq=False)
class Present:
    """``read``'s record where ``gate`` finds the code at all, else None: a
    screen a build may not have, read whole where it does. Compared and hashed
    as itself.

    Raises:
        FactNotFound: If the gate finds the code and ``read`` refuses it.
    """

    gate: Any
    read: Reader

    def __call__(self, node: Node, source: bytes) -> Any:
        return self.read(node, source) if self.gate.entries(node, source) else None


@dataclass(frozen=True, eq=False)
class Either:
    """``first``'s record, or where it refuses, ``second``'s: one value a build
    writes one way or, before a patch, another. Compared and hashed as itself.

    Raises:
        FactNotFound: If both refuse, naming both.
    """

    first: Reader
    second: Reader

    def __call__(self, node: Node, source: bytes) -> Record:
        try:
            return self.first(node, source)
        except FactNotFound as error:
            try:
                return self.second(node, source)
            except FactNotFound as other:
                raise FactNotFound(f"{error}; and {other}") from other


@dataclass(frozen=True, eq=False)
class Read:
    """The node the part is pointed at, read whole by ``hole``: a branch's
    expression that is one value. Compared and hashed as itself.

    Raises:
        FactNotFound: If the hole refuses the code.
    """

    hole: Any

    def __call__(self, node: Node, source: bytes) -> Any:
        # Imported here: anchors and holes import the join's neighbours.
        from idleonwikibot.facts.shapes.anchors import canonical_of
        from idleonwikibot.facts.shapes.holes import HoleRefused
        from idleonwikibot.facts.shapes.inside import in_bundle, read_hole
        from idleonwikibot.facts.shapes.pattern import one_reading

        try:
            with one_reading(), in_bundle(node):
                return read_hole(self.hole, canonical_of(node), source)
        except HoleRefused as error:
            raise FactNotFound(str(error)) from error


@dataclass(frozen=True, eq=False)
class Following:
    """``read``'s values on the statements after ``fills``' start
    (:meth:`facts.shapes.fills.Fills.following`): a chain a screen draws once it
    has filled its first value. Compared and hashed as itself."""

    fills: Any
    read: Any

    def __call__(self, node: Node, source: bytes) -> Record:
        # Imported here: the pieces and fills read holes the join's neighbours declare.
        from idleonwikibot.facts.shapes.inside import in_bundle
        from idleonwikibot.facts.shapes.pattern import one_reading
        from idleonwikibot.facts.shapes.pieces import scopes_of

        with one_reading(), in_bundle(node):
            return dict(self.read.values(self.fills.following(scopes_of(node, source, self.fills.anchor), source), source))
