"""How a roll's reader reads a condition: a draw range, a random pick, a member test, or a state test kept as text."""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.account_tests import account_test
from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.rolls.common import (
    ITEM,
    RANDOM_FLOAT,
    RANDOM_INT,
    Path,
    _comparison,
    _is_number,
    _outside_family,
)
from idleonwikibot.core.extract.rolls.values import _Values


class _Conditions(_Values):
    """Reads the conditions on a branch's arms."""

    def _cases(self, condition: Node, path: Path) -> list[tuple[Path, bool]]:
        """The paths a test splits ``path`` into, each with the test's value.

        ``a && b`` and ``a || b`` are the cases they are -- ``b`` is only
        reached, and only tested, where ``a`` did not decide -- so a compound
        guard adds the tests it runs and no more.
        """
        condition = unwrapped(condition)
        operator = self._operator(condition) if condition.type == "binary_expression" else ""
        if operator in ("&&", "||"):
            left = self._field(condition, "left")
            right = self._field(condition, "right")
            decides = operator == "||"
            found: list[tuple[Path, bool]] = []
            for forked, value in self._cases(left, path):
                if value == decides:
                    found.append((forked, value))
                else:
                    found += self._cases(right, forked)
            return found
        if condition.type == "unary_expression" and text_of(condition, self.source).startswith("!"):
            inner = condition.named_children[-1]
            return [(forked, not value) for forked, value in self._cases(inner, path)]
        settled = self._settled(condition, path)
        if settled is not None:
            return [(path, settled)]
        member = self._member_test(condition, path)
        if member is not None:
            return member
        return [
            (path.fork(self._condition(condition, path, True)), True),
            (path.fork(self._condition(condition, path, False)), False),
        ]

    def _settled(self, condition: Node, path: Path) -> bool | None:
        """A test whose value is known inside the branch.

        A test of what selected the code (see ``known``), and a test of the item
        where the path has already set it to a literal (``"CardsA15"==DummyText2``
        on a path that set ``CardsA15``).
        """
        if condition.type != "binary_expression" or self._operator(condition) not in ("==", "!="):
            return None
        left, right = unwrapped(self._field(condition, "left")), unwrapped(self._field(condition, "right"))
        if left.type != "string":
            left, right = right, left
        if left.type != "string":
            return None
        wanted = literal(left, self.source)
        subject = text_of(right, self.source)
        if subject in self.known:
            known: Any = self.known[subject]
        elif self._reads_attribute(right, ITEM) and isinstance(path.item, str):
            known = path.item
        elif self._reads_attribute(right, ITEM) and _outside_family(wanted, path.item):
            # One of `CardsC1`..`CardsC12` is never `CardsA15`.
            return self._operator(condition) != "=="
        else:
            return None
        same = wanted == known
        return same if self._operator(condition) == "==" else not same

    def _member_test(self, condition: Node, path: Path) -> list[tuple[Path, bool]] | None:
        """A test of the item against one member of the family it was picked from.

        ``"CardsA15"==DummyText2`` on a path that picked one of ``CardsA0`` ..
        ``CardsA15`` holds for one member in sixteen: the path splits into the
        member, with that chance, and the family without it.
        """
        if condition.type != "binary_expression" or self._operator(condition) not in ("==", "!="):
            return None
        left, right = unwrapped(self._field(condition, "left")), unwrapped(self._field(condition, "right"))
        if left.type != "string":
            left, right = right, left
        family = path.item
        if left.type != "string" or not self._reads_attribute(right, ITEM):
            return None
        if not isinstance(family, dict) or "family" not in family:
            return None
        wanted = literal(left, self.source)
        members = int(family["high"]) - int(family["low"]) + 1 - len(family.get("except", []))
        text = text_of(condition, self.source)
        one = path.fork({"pick": text, "chance": 1 / members})
        one.item = wanted
        rest = path.fork({"pick": f"!({text})", "chance": 1 - 1 / members})
        rest.item = {**family, "except": [*family.get("except", []), wanted]}
        equal = self._operator(condition) == "=="
        return [(one, equal), (rest, not equal)]

    def _condition(self, node: Node, path: Path, holds: bool) -> dict[str, Any]:
        """One condition, as a draw range, a random pick, or a state test."""
        if node.type == "binary_expression":
            left, right = unwrapped(self._field(node, "left")), unwrapped(self._field(node, "right"))
            operator = self._operator(node)
            if operator == ">" and _is_number(left) and self._reads_draw(right):
                bound = float(literal(left, self.source))
                return {"draw": path.draw, "below": bound} if holds else {"draw": path.draw, "from": bound}
            if operator == "<" and _is_number(right) and self._reads_draw(left):
                bound = float(literal(right, self.source))
                return {"draw": path.draw, "below": bound} if holds else {"draw": path.draw, "from": bound}
            chance = self._pick_chance(left, operator, right)
            if chance is not None:
                text = text_of(node, self.source)
                return {
                    "pick": text if holds else f"!({text})",
                    "chance": chance if holds else 1 - chance,
                }
        text = text_of(node, self.source)
        found: dict[str, Any] = {"state": text if holds else f"!({text})"}
        test = account_test(node, self.source, holds)
        if test is not None:
            found["account_test"] = test
        return found

    def _pick_chance(self, left: Node, operator: str, right: Node) -> float | None:
        """The chance a comparison of a literal with a random call holds."""
        if left.type == "number" and self._random_call(right) is not None:
            number, call, flipped = float(literal(left, self.source)), self._random_call(right), False
        elif right.type == "number" and self._random_call(left) is not None:
            number, call, flipped = float(literal(right, self.source)), self._random_call(left), True
        else:
            return None
        assert call is not None
        kind, low, high = call
        if kind == RANDOM_INT:
            values = range(int(low), int(high) + 1)
            test = _comparison(operator, flipped)
            if test is None:
                return None
            return sum(1 for value in values if test(number, value)) / len(values)
        if kind == RANDOM_FLOAT and operator in (">", "<"):
            # `n < randomFloat()` holds with chance 1 - n; `n > randomFloat()` n.
            below = (operator == ">") != flipped
            return number if below else 1 - number
        return None
