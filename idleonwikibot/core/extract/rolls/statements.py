"""How a roll's reader walks a branch's statements: assignments, counts, raised slots, grants and nested branches."""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.account_tests import account_setting
from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    matches,
    raised_by,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.pushed import flattened
from idleonwikibot.core.extract.rolls.common import (
    DRAW,
    GRANTS,
    ITEM,
    MONSTER,
    SPAWN,
    Path,
    _Assignment,
    _Pending,
    _rounded,
)
from idleonwikibot.core.extract.rolls.conditions import _Conditions


class _Statements(_Conditions):
    """Walks a branch's statements, forking a path at each arm."""

    def _run(self, steps: list[Any], path: Path) -> list[Path]:
        if not steps:
            return [path]
        head, rest = unwrapped(steps[0]), steps[1:]
        kind = head.type
        if kind == _Pending.type:
            return self._branch(head.test, head.yes, head.no, path)  # type: ignore[attr-defined]
        if kind in ("statement_block", "sequence_expression", "program"):
            return self._run([*head.named_children, *rest], path)
        if kind == "for_statement":
            # The initializer, then one pass of the loop: the fact that reads a
            # looped roll states how many times it runs. The minifier folds the
            # statements before a loop into its initializer.
            parts = [head.child_by_field_name(name) for name in ("initializer", "body")]
            if self.uses:
                path.times = self._count(head, path)
            if self._spawns_in(head):
                # Each pass spawns one monster, rolling which afresh: the
                # count is stated, and the leaf holds one pass's roll.
                path.spawn_count = self._count(head, path, spawning=True)
            return self._run([*(part for part in parts if part is not None), *rest], path)
        if kind in ("expression_statement", "lexical_declaration", "variable_declaration"):
            return self._run([*head.named_children, *rest], path)
        if kind == "variable_declarator":
            name, value = head.child_by_field_name("name"), head.child_by_field_name("value")
            if name is not None and value is not None:
                return self._assign_name(text_of(name, self.source), value, rest, path)
            return self._run(rest, path)
        if kind in ("if_statement", "ternary_expression"):
            if not self._affects(head, path):
                return self._run(rest, path)
            condition = unwrapped(self._field(head, "condition"))
            yes = self._field(head, "consequence")
            no = head.child_by_field_name("alternative")
            if no is not None and no.type == "else_clause":
                no = no.named_children[0] if no.named_children else None
            return self._branch(condition, [yes, *rest], [no, *rest] if no else rest, path)
        if kind == "binary_expression" and self._operator(head) in ("&&", "||"):
            if not self._affects(head, path):
                return self._run(rest, path)
            left, right = self._field(head, "left"), self._field(head, "right")
            if self._operator(head) == "&&":
                return self._branch(unwrapped(left), [right, *rest], rest, path)
            return self._branch(unwrapped(left), rest, [right, *rest], path)
        if kind == "assignment_expression":
            return self._assignment(head, rest, path)
        if kind == "call_expression":
            if self._literal_grant(head) and self.uses and path.item is None and path.slot is None:
                arguments = self._field(head, "arguments").named_children
                path.item = literal(unwrapped(arguments[0]), self.source)
                path.quantity = self._value(arguments[1], path) if len(arguments) > 1 else None
            elif self._literal_grant(head):
                path.effects.append(text_of(head, self.source))
            callee = head.child_by_field_name("function")
            if callee is not None and text_of(callee, self.source).endswith(SPAWN):
                path.spawns = True
            return self._run(rest, path)
        return self._run(rest, path)

    def _affects(self, node: Node, path: Path) -> bool:
        """Whether a conditional can change an outcome on this path.

        **Before the path has drawn**, only a conditional that sets the item,
        makes the draw, or grants a named item can: what else runs there -- the dialogue box, the
        opened counter -- is overwritten by the roll, and the dialogue box
        reuses ``DummyNumber`` for its display time. **After the draw**, one that
        sets the item, the quantity or a temporary feeding them can. Branching
        on any other would multiply the paths without changing a leaf.
        """
        before = path.draw is None and path.item is None
        key = (node.start_byte, node.end_byte, before)
        if key not in self._affecting:
            self._affecting[key] = self._touches(node, before)
        return self._affecting[key]

    def _touches(self, node: Node, before: bool) -> bool:
        if node.type == "assignment_expression":
            target = node.child_by_field_name("left")
            if target is not None and target.type == "identifier" and not before:
                return True
            field = target.child_by_field_name("property") if target is not None else None
            name = text_of(field, self.source) if field is not None else ""
            value = node.child_by_field_name("right")
            if name == ITEM or (name == DRAW and not before):
                return True
            if name == DRAW and value is not None and self._may_draw(value):
                # Before the roll, a conditional can choose the draw itself
                # (one bound for one pack, another for the next); the dialogue
                # box's display time is a literal and is not one.
                return True
            if name == MONSTER and value is not None and unwrapped(value).type == "string":
                return True
            if self.uses and target is not None and account_slot(target, self.source) is not None:
                return True
        if node.type == "call_expression" and self._literal_grant(node):
            return True
        if node.type == "call_expression":
            callee = node.child_by_field_name("function")
            if callee is not None and text_of(callee, self.source).endswith(SPAWN):
                return True
        return any(self._touches(child, before) for child in node.named_children)

    def _spawns_in(self, loop: Node) -> bool:
        """Whether a loop's body spawns a monster."""
        body = loop.child_by_field_name("body")
        return body is not None and any(
            text_of(one["call"], self.source).endswith(SPAWN)
            for one in matches(body, "((call_expression function: (_) @call))")
        )

    def _may_draw(self, value: Node) -> bool:
        """Whether an assigned value can be a draw: a random call, or a temporary."""
        value = unwrapped(value)
        return value.type == "identifier" or self._random_call(value) is not None

    def _literal_grant(self, node: Node) -> bool:
        """A call handing over an item the code names: an extra reward."""
        callee = node.child_by_field_name("function")
        if callee is None or not text_of(callee, self.source).endswith(GRANTS):
            return False
        arguments = node.child_by_field_name("arguments")
        first = arguments.named_children[0] if arguments and arguments.named_children else None
        return first is not None and unwrapped(first).type == "string"

    def _assignment(self, node: Node, rest: list[Node], path: Path) -> list[Path]:
        target = self._field(node, "left")
        value = self._field(node, "right")
        if target.type == "identifier":
            return self._assign_name(text_of(target, self.source), value, rest, path)
        field = target.child_by_field_name("property")
        name = text_of(field, self.source) if field is not None else ""
        slot = account_slot(target, self.source) if self.uses else None
        if slot is not None and path.item is None:
            path.slot = slot
            path.quantity = self._raised(value, slot, path)
            return self._run(rest, path)
        setting = account_setting(target, value, self.source)
        if setting is not None:
            path.settings.append(setting)
            return self._run(rest, path)
        if self.uses and name.startswith(DRAW) and name != DRAW:
            # ``DummyNumber5``: a second attribute an item's use computes an
            # amount into, read back by name.
            path.env[name] = value
            return self._run(rest, path)
        if unwrapped(value).type == "ternary_expression":
            # A value chosen by a test: one path per choice, the assignment
            # made on each.
            choice = unwrapped(value)
            condition = unwrapped(self._field(choice, "condition"))
            yes = self._rebuilt(target, self._field(choice, "consequence"))
            no = self._rebuilt(target, self._field(choice, "alternative"))
            return self._branch(condition, [yes, *rest], [no, *rest], path)
        if name == ITEM:
            path.item = self._value(value, path)
        elif name == MONSTER and unwrapped(value).type == "string":
            path.monster = literal(unwrapped(value), self.source)
        elif name == DRAW:
            read = self._value(value, path)
            if self._is_draw(read) and self._next_tests_draw(rest):
                # Two draws with the same bounds are still two draws.
                path.draw = {**read, "at": node.start_byte}
            elif path.item is not None or path.draw is not None:
                # Before the roll the attribute holds other things -- the
                # dialogue box's display time among them -- and the draw
                # overwrites it; a value set once the roll has begun is the
                # quantity.
                path.quantity = read
        return self._run(rest, path)

    def _raised(self, value: Node, slot: int, path: Path) -> Any:
        """What an assignment adds to an account slot: a literal, or the value it reads."""
        added = raised_by(value, slot, self.source)
        if added is not None:
            return added
        value = _rounded(unwrapped(value))
        if value.type == "binary_expression" and self._operator(value) == "+":
            right = unwrapped(self._field(value, "right"))
            arguments = right.child_by_field_name("arguments") if right.type == "call_expression" else None
            named = arguments.named_children if arguments is not None else []
            if len(named) == 1 and named[0].type == "string":
                name = literal(named[0], self.source)
                if isinstance(name, str) and name in path.env and self._reads_attribute(right, name):
                    return self._value(path.env[name], path)
            return self._value(right, path)
        return {"computed": text_of(value, self.source)}

    def _count(self, loop: Node, path: Path, spawning: bool = False) -> Any:
        """How many times ``for(i=0; N>i;)`` or ``for(i=0,m=draw; i<m;)`` runs.

        A spawning loop may run as many times as the draw attribute holds
        (``for(i=0,m=0|DummyNumber; i<m;)``): that is the quantity the path set.
        """
        condition = loop.child_by_field_name("condition")
        initializer = loop.child_by_field_name("initializer")
        if condition is None:
            return {"computed": text_of(loop, self.source)[:80]}
        if condition.type == "expression_statement" and condition.named_children:
            condition = condition.named_children[0]
        test = unwrapped(condition)
        if test.type != "binary_expression":
            return {"computed": text_of(test, self.source)}
        operator = self._operator(test)
        left, right = unwrapped(self._field(test, "left")), unwrapped(self._field(test, "right"))
        bound = left if operator == ">" else right if operator == "<" else None
        if bound is None:
            return {"computed": text_of(test, self.source)}
        if bound.type == "number":
            return literal(bound, self.source)
        if bound.type == "identifier" and initializer is not None:
            name = text_of(bound, self.source)
            for one in matches(initializer, "((assignment_expression) @set)"):
                target = one["set"].child_by_field_name("left")
                if target is not None and text_of(target, self.source) == name:
                    return self._bound(self._field(one["set"], "right"), path, spawning)
        return self._bound(bound, path, spawning)

    def _bound(self, value: Node, path: Path, spawning: bool) -> Any:
        """A loop's bound; in a spawning loop ``0|DummyNumber`` is the path's quantity."""
        value = unwrapped(value)
        if not spawning:
            return self._value(value, path)
        if value.type == "binary_expression" and self._operator(value) == "|":
            left = unwrapped(self._field(value, "left"))
            if left.type == "number" and literal(left, self.source) == 0:
                value = unwrapped(self._field(value, "right"))
        if self._reads_attribute(value, DRAW) and isinstance(path.quantity, (int, float)):
            return path.quantity
        return self._value(value, path)

    def _assign_name(self, name: str, value: Node, rest: list[Node], path: Path) -> list[Path]:
        path.env[name] = value
        return self._run(rest, path)

    def _rebuilt(self, target: Node, value: Node) -> Node:
        """An assignment of ``value`` to ``target``, as the path's next step."""
        return _Assignment(target, value)  # type: ignore[return-value]

    def _branch(
        self, condition: Node, yes: list[Any], no: list[Any], path: Path
    ) -> list[Path]:
        """Every path through a test: ``yes`` where it holds, ``no`` where not.

        A test the minifier folded statements into -- ``(t = c.randomFloatBetween(1,
        100), DummyNumber = t, 65 > DummyNumber)`` -- runs those statements on the
        path first, then tests its last element.
        """
        condition = unwrapped(condition)
        if condition.type == "sequence_expression":
            *prelude, last = flattened(condition)
            return self._run([*prelude, _Pending(last, yes, no)], path)
        found: list[Path] = []
        for forked, holds in self._cases(condition, path):
            found += self._run(yes if holds else no, forked)
        return found
