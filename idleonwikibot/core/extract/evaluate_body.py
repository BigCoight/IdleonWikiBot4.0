"""Running a function body of the data subset: its statements in order, assignments into the scope, and the value it returns."""

from __future__ import annotations

from typing import TYPE_CHECKING

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.extract.errors import UnsupportedConstruct
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.extract.values import HaxeMap


class _Body:
    """Runs statement bodies against the scope."""

    scope: dict[str, Evaluated]

    if TYPE_CHECKING:

        def evaluate(self, node: Node) -> Evaluated: ...

        def _unsupported(self, node: Node) -> UnsupportedConstruct: ...

        def _field(self, node: Node, name: str) -> Node: ...


    def run_body(self, block: Node) -> Evaluated:
        """Execute a function body and return whatever it returns.

        Handles the declaration/assignment/return subset used by the ``new l()``
        sections and the ``make`` functions. Reference semantics come from Python,
        which matters for the item definitions: they alias one map into another and
        then rebind the variable to a fresh map.
        """
        for statement in block.named_children:
            outcome = self._exec(statement)
            if not isinstance(outcome, _NoReturn):
                return outcome
        return None

    def _exec(self, node: Node) -> Evaluated | _NoReturn:
        if node.type in {"variable_declaration", "lexical_declaration"}:
            for declarator in node.named_children:
                if declarator.type != "variable_declarator":
                    raise self._unsupported(declarator)
                value_node = declarator.child_by_field_name("value")
                self.scope[nodes.own_text(self._field(declarator, "name"))] = (
                    self.evaluate(value_node) if value_node is not None else None
                )
            return _NO_RETURN
        if node.type == "expression_statement":
            self._exec_expression(node.named_children[0])
            return _NO_RETURN
        if node.type == "return_statement":
            if not node.named_children:
                return None
            return self.evaluate(node.named_children[0])
        if node.type == "empty_statement":
            return _NO_RETURN
        if node.type == "comment":
            return _NO_RETURN
        raise self._unsupported(node)

    def _exec_expression(self, node: Node) -> None:
        if node.type == "assignment_expression":
            self._assign(self._field(node, "left"), self.evaluate(self._field(node, "right")))
            return
        if node.type == "sequence_expression":
            for child in node.named_children:
                self._exec_expression(child)
            return
        if node.type == "parenthesized_expression":
            # Older bundles write whole `make` bodies as one comma-expression of
            # parenthesised assignments:
            #     (t.h.displayName = "ERROR"), (t.h.sellPrice = 0), ...
            # rather than as separate statements. Same meaning, different shape.
            self._exec_expression(node.named_children[0])
            return
        # A bare call, e.g. `G.addNewMonster("ForgeA", {...})`.
        self.evaluate(node)

    def _assign(self, target: Node, value: Evaluated) -> None:
        if target.type == "identifier":
            self.scope[nodes.own_text(target)] = value
            return
        if target.type in {"member_expression", "subscript_expression"}:
            is_member = target.type == "member_expression"
            key_node = self._field(target, "property" if is_member else "index")
            key = nodes.own_text(key_node) if is_member else self.evaluate(key_node)
            container = self.evaluate(self._field(target, "object"))
            if isinstance(container, HaxeMap):
                # Entries go through the `.h` backing object; a Haxe map has no
                # other assignable properties.
                raise self._unsupported(target)
            if isinstance(container, dict):
                container[str(key)] = value
                return
            if isinstance(container, list):
                index = whole(key)
                while len(container) <= index:
                    container.append(None)
                container[index] = value
                return
        raise self._unsupported(target)


class _NoReturn:
    """Sentinel meaning "this statement did not return"."""

    __slots__ = ()

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return "<no return>"


_NO_RETURN = _NoReturn()


#: What a statement gives when it does not return: a subclass running its own statements compares to it.
NO_RETURN = _NO_RETURN


#: The type of :data:`NO_RETURN`, for a statement runner that may return it.
Unreturned = _NoReturn
