"""What a random roll in the game's code can hand out, and on what conditions.

The game rolls a box or a pack in code, not in a table. A roll draws a number
into ``DummyNumber``, walks a chain of thresholds on it, and on each arm sets
the item (``DummyText2``) and the quantity (``DummyNumber`` again), sometimes
through a temporary, sometimes as one of a family
(``"CardsA"+Math.round(c.randomInt(0,15))``), sometimes behind a second roll
(``1==c.randomInt(1,3)``) or a test of the player's state
(``500<OptionsListAccount[25]``)::

    t = c.randomFloatBetween(1,100), DummyNumber = t,
    20 > DummyNumber ? (DummyText2 = "PremiumGem", ...) :
    55 > DummyNumber ? (DummyText2 = "GfoodcouponS", t = c.randomInt(5,50), DummyNumber = t) : ...

**This reads such a branch into leaves**: each leaf is one outcome -- the item
and quantity the branch ends with -- and the conditions on the path to it.
A condition is one of three kinds, and the kind is what makes a chance
computable:

- a **draw range**: ``from <= DummyNumber < below`` on a draw whose bounds the
  code states;
- a **random pick**: a comparison with ``c.randomInt(a,b)`` or
  ``c.randomFloat()``, whose chance follows from the literals;
- a **state test**: anything else, kept as the code's text. A leaf behind one
  has no unconditional chance, and says so.

``a || b`` and ``a && b`` as a condition are split into the cases they are, so
a compound guard does not turn a whole arm into a state test. A test of the
branch's own trigger (``"OpenGiftmasGold24"==this._TRIGGERtext``) is settled,
because inside the branch it is known.

**An item's own use** (``uses=True``) is read the same way, with three
more outcomes: a loop's count (``for(i=0;10>i;)`` runs its drops ten times, and
``for(i=0,m=c.randomInt(2,4);i<m;)`` a random number of times), a drop the code
names (``DropSomething("PremiumGem",1,…)``) where nothing set the item, and an
account slot raised (``OptionsListAccount[383] += 1``), kept as its slot. A
box's branch hands those out as extras; an item's use hands them out as its
outcome.

**What this refuses.** A value it cannot read -- an item that is neither a
literal nor a family, a draw with computed bounds -- is kept as the code's text
under ``computed``, never guessed. A leaf is only as good as the reads on its
path, and a path that reads something computed says so.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.account_tests import account_setting, account_test
from idleonwikibot.core.extract.code_literals import (
    account_slot,
    literal,
    matches,
    raised_by,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import FactNotFound

#: The engine attributes a roll draws into, and hands its result out through.
DRAW, ITEM = "DummyNumber", "DummyText2"
#: Where a summoning box names the monster it spawns. The dialogue box writes
#: its text here too, so only a literal counts.
MONSTER = "DummyText"
#: The call that spawns a monster.
SPAWN = "_customBlock_CreateMonster"

#: The engine's random calls.
RANDOM_INT, RANDOM_FLOAT, RANDOM_BETWEEN = "randomInt", "randomFloat", "randomFloatBetween"

#: The calls that hand something over, kept as effects where a branch makes one
#: beyond its item and quantity.
GRANTS = ("_customBlock_GiveItem", "_customBlock_DropSomething", "_customBlock_CreateMonster")


@dataclass
class Path:
    """The state of one path through a branch."""

    conditions: list[dict[str, Any]] = field(default_factory=list)
    item: Any = None
    quantity: Any = None
    #: The draw the next threshold tests: its bounds, and whether it is whole.
    draw: dict[str, Any] | None = None
    effects: list[str] = field(default_factory=list)
    env: dict[str, Node] = field(default_factory=dict)
    monster: Any = None
    spawns: bool = False
    #: How many times the outcome is handed out, where a loop repeats it.
    times: Any = None
    #: The account slot the outcome raises, where it is one.
    slot: int | None = None
    #: Account slots the path sets to a literal: ``{"slot", "value"}``.
    settings: list[dict[str, Any]] = field(default_factory=list)
    #: How many monsters a loop spawns, each through its own pass.
    spawn_count: Any = None

    def fork(self, *added: dict[str, Any]) -> Path:
        return Path(
            [*self.conditions, *added],
            self.item,
            self.quantity,
            self.draw,
            list(self.effects),
            dict(self.env),
            self.monster,
            self.spawns,
            self.times,
            self.slot,
            list(self.settings),
            self.spawn_count,
        )


class RollReader:
    """Reads one branch's statements into leaves.

    Args:
        source: The bundle.
        known: What the code being read was selected by: the source text of an
            expression, and the value it holds there. A test of that expression
            against a literal -- ``"OpenGiftmasGold24"==this._TRIGGERtext``,
            ``"CardPack3"==""+h.string(InventoryOrder[slot])`` -- is settled.
        uses: Read an item's own use: loop counts, named drops and account
            slots raised are outcomes, and each leaf says ``times`` and ``slot``.
    """

    def __init__(
        self, source: bytes, known: dict[str, str] | None = None, uses: bool = False
    ) -> None:
        self.source = source
        self.known = known or {}
        self.uses = uses
        self._affecting: dict[tuple[int, int, bool], bool] = {}

    def leaves(self, body: Node) -> list[dict[str, Any]]:
        """Every outcome of ``body``, each with the conditions on its path.

        Two leaves with the same outcome whose conditions differ only by one
        state test and its negation are one leaf without that test: the test
        does not decide the outcome. Merging repeats until nothing merges.
        """
        return self.leaves_of([body])

    def leaves_of(self, steps: list[Any]) -> list[dict[str, Any]]:
        """Every outcome of ``steps`` run in order, merged as :meth:`leaves` does."""
        leaves = [
            self._leaf(path)
            for path in self._run(steps, Path())
            if path.item is not None or path.monster is not None or path.slot is not None
        ]
        merged = _merged(leaves)
        for leaf in merged:
            # Read once the tests that decide nothing are merged away, so a
            # leaf's structured tests are exactly its remaining states'.
            tests = leaf.pop("tests_by_state")
            leaf["account_tests"] = [tests[state] for state in leaf["states"] if state in tests]
        return merged

    # ------------------------------------------------------------------
    # Statements and expressions, as one list of steps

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

    # ------------------------------------------------------------------
    # Conditions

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
            *prelude, last = _flattened(condition)
            return self._run([*prelude, _Pending(last, yes, no)], path)
        found: list[Path] = []
        for forked, holds in self._cases(condition, path):
            found += self._run(yes if holds else no, forked)
        return found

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

    # ------------------------------------------------------------------
    # Values

    def _value(self, node: Node, path: Path) -> Any:
        """An item or a quantity as the code writes it."""
        node = unwrapped(node)
        if node.type == "identifier" and text_of(node, self.source) in path.env:
            return self._value(path.env[text_of(node, self.source)], path)
        if node.type in ("string", "number"):
            return literal(node, self.source)
        if node.type == "string" or node.type == "template_string":
            return {"computed": text_of(node, self.source)}
        random = self._random_call(node)
        if random is not None:
            kind, low, high = random
            return {"random": kind, "low": low, "high": high}
        if node.type == "binary_expression" and self._operator(node) == "+":
            left, right = unwrapped(self._field(node, "left")), unwrapped(self._field(node, "right"))
            member = self._random_call(_rounded(right))
            if left.type == "string" and member is not None and member[0] == RANDOM_INT:
                return {"family": literal(left, self.source), "low": member[1], "high": member[2]}
        return {"computed": text_of(node, self.source)}

    def _random_call(self, node: Node) -> tuple[str, float, float] | None:
        """``c.randomInt(a,b)``, ``c.randomFloatBetween(a,b)`` or ``c.randomFloat()``."""
        node = unwrapped(node)
        if node.type != "call_expression":
            return None
        callee = self._field(node, "function")
        if callee.type != "member_expression":
            return None
        name = text_of(self._field(callee, "property"), self.source)
        arguments = self._field(node, "arguments").named_children
        if name == RANDOM_FLOAT and not arguments:
            return (RANDOM_FLOAT, 0.0, 1.0)
        if name in (RANDOM_INT, RANDOM_BETWEEN) and len(arguments) == 2:
            try:
                low, high = (literal(one, self.source) for one in arguments)
            except FactNotFound:
                return None
            if isinstance(low, str) or isinstance(high, str):
                return None
            return (name, float(low), float(high))
        return None

    def _is_draw(self, value: Any) -> bool:
        return isinstance(value, dict) and value.get("random") in (RANDOM_INT, RANDOM_BETWEEN)

    def _next_tests_draw(self, rest: list[Node]) -> bool:
        """Whether the next step is a test that reads the draw.

        A second roll may come between the draw and its thresholds
        (``71<c.randomInt(1,100) ? 45>DummyNumber ? … : … : 25>DummyNumber ? …``);
        the tests on both of its arms are then the next ones.
        """
        for step in rest:
            step = unwrapped(step)
            while step.type in ("expression_statement", "sequence_expression") and step.named_children:
                step = unwrapped(step.named_children[0])
            if step.type in ("ternary_expression", "if_statement"):
                condition = self._field(step, "condition")
                if self._reads_draw_anywhere(condition):
                    return True
                if not self._draws_anywhere(condition):
                    return False
                arms = [step.child_by_field_name(name) for name in ("consequence", "alternative")]
                return any(
                    self._next_tests_draw([arm.named_children[0] if arm.type == "else_clause" else arm])
                    for arm in arms
                    if arm is not None and (arm.type != "else_clause" or arm.named_children)
                )
            if step.type == _Pending.type:
                return self._reads_draw_anywhere(step.test)  # type: ignore[attr-defined]
            return False
        return False

    def _draws_anywhere(self, node: Node) -> bool:
        """Whether ``node`` makes a random call of its own."""
        node = unwrapped(node)
        if self._random_call(node) is not None:
            return True
        return any(self._draws_anywhere(child) for child in node.named_children)

    def _reads_draw(self, node: Node) -> bool:
        """Whether ``node`` is a read of the draw, ``getGameAttribute("DummyNumber")``."""
        return self._reads_attribute(node, DRAW)

    def _reads_attribute(self, node: Node, name: str) -> bool:
        """Whether ``node`` is ``getGameAttribute(name)``."""
        node = unwrapped(node)
        if node.type != "call_expression":
            return False
        arguments = self._field(node, "arguments").named_children
        callee = self._field(node, "function")
        method = callee.child_by_field_name("property")
        return (
            method is not None
            and text_of(method, self.source) == "getGameAttribute"
            and len(arguments) == 1
            and arguments[0].type == "string"
            and literal(arguments[0], self.source) == name
        )

    def _reads_draw_anywhere(self, node: Node) -> bool:
        node = unwrapped(node)
        if self._reads_draw(node):
            return True
        return any(self._reads_draw_anywhere(child) for child in node.named_children)

    # ------------------------------------------------------------------

    def _leaf(self, path: Path) -> dict[str, Any]:
        """A finished path as its outcome, its ranges and its chance."""
        ranges: dict[str, dict[str, Any]] = {}
        picks: list[dict[str, Any]] = []
        states: list[str] = []
        tests: dict[str, dict[str, Any]] = {}
        for condition in path.conditions:
            if "draw" in condition:
                draw = condition["draw"] or {}
                key = repr(sorted(draw.items()))
                span = ranges.setdefault(key, {"draw": draw, "from": draw.get("low"), "below": None})
                if "below" in condition:
                    below = condition["below"]
                    span["below"] = below if span["below"] is None else min(span["below"], below)
                if "from" in condition:
                    start = condition["from"]
                    span["from"] = start if span["from"] is None else max(span["from"], start)
            elif "pick" in condition:
                picks.append(condition)
            elif condition["state"] not in states:
                states.append(condition["state"])
                if "account_test" in condition:
                    tests[condition["state"]] = condition["account_test"]
        chance: float | None = 1.0
        for span in ranges.values():
            share = _share(span)
            chance = None if share is None or chance is None else chance * share
        for pick in picks:
            chance = None if chance is None else chance * pick["chance"]
        return {
            "item": path.item,
            "monster": path.monster,
            "spawns": path.spawns,
            "quantity": path.quantity,
            "ranges": list(ranges.values()),
            "picks": [pick["pick"] for pick in picks],
            "states": states,
            "tests_by_state": tests,
            "chance": chance,
            "effects": path.effects,
            "account_settings": path.settings,
            **({"times": path.times, "slot": path.slot} if self.uses else {}),
            **({"spawn_count": path.spawn_count} if path.spawn_count is not None else {}),
        }

    def _field(self, node: Node, name: str) -> Node:
        child = node.child_by_field_name(name)
        if child is None:
            raise FactNotFound(f"a {node.type} with no {name}")
        return child

    def _operator(self, node: Node) -> str:
        operator = node.child_by_field_name("operator")
        return text_of(operator, self.source) if operator is not None else ""


def tested_statements(body: Node, source: bytes, subject: str, value: str) -> list[Node]:
    """The statements of ``body`` whose test selects ``subject == value``.

    Each is the ``if`` or conditional whose condition holds the test -- on
    either side of an ``&&`` or ``||``, or as the last element of a condition
    the minifier folded statements into -- or the ``&&`` chain the test is
    part of. A statement nested in one already listed is not listed twice, and
    the statements come in the order the code holds them, so a later override
    of an outcome runs after the roll it overrides.
    """
    tests: list[Node] = []
    stack = [body]
    while stack:
        node = stack.pop()
        if node.type == "binary_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            operator = node.child_by_field_name("operator")
            if (
                operator is not None
                and text_of(operator, source) == "=="
                and left is not None
                and unwrapped(left).type == "string"
                and right is not None
                and text_of(right, source) == subject
                and literal(left, source) == value
            ):
                tests.append(node)
        stack.extend(node.named_children)
    found: list[Node] = []
    for test in sorted(tests, key=lambda one: one.start_byte):
        node = test
        while node.parent is not None and (
            node.parent.type == "parenthesized_expression"
            or _is_logical(node.parent, source)
            or (
                node.parent.type == "sequence_expression"
                and node.parent.named_children[-1] == node
            )
        ):
            node = node.parent
        owner = node.parent
        if owner is not None and owner.type in ("if_statement", "ternary_expression"):
            condition = owner.child_by_field_name("condition")
            if condition is not None and condition.start_byte == node.start_byte:
                node = owner
        if any(one.start_byte <= node.start_byte and node.end_byte <= one.end_byte for one in found):
            continue
        found = [
            one
            for one in found
            if not (node.start_byte <= one.start_byte and one.end_byte <= node.end_byte)
        ]
        found.append(node)
    return sorted(found, key=lambda one: one.start_byte)


def _is_logical(node: Node, source: bytes) -> bool:
    """Whether ``node`` is an ``&&`` or ``||``."""
    operator = node.child_by_field_name("operator")
    return (
        node.type == "binary_expression"
        and operator is not None
        and text_of(operator, source) in ("&&", "||")
    )


class _Pending:
    """The test left over from a condition whose statements have run.

    Stands in as a step so the statements before it run on the path in order,
    and the draw they make is recognised by the test that reads it.
    """

    type = "pending_test"

    def __init__(self, test: Node, yes: list[Node], no: list[Node]) -> None:
        self.test = test
        self.yes = yes
        self.no = no
        self.named_children: list[Node] = []


def _flattened(sequence: Node) -> list[Node]:
    """A comma sequence's elements, however the parser nested them."""
    found: list[Node] = []
    for child in sequence.named_children:
        if unwrapped(child).type == "sequence_expression":
            found += _flattened(unwrapped(child))
        else:
            found.append(child)
    return found


class _Assignment:
    """An assignment the reader makes up for one side of a chosen value.

    ``target = test ? a : b`` is read as two paths, one assigning ``a`` and one
    ``b``; this stands in for each as a step, with the attributes the reader
    asks of an assignment node.
    """

    type = "assignment_expression"

    def __init__(self, target: Node, value: Node) -> None:
        self.fields = {"left": target, "right": value}
        self.named_children: list[Node] = []

    def child_by_field_name(self, name: str) -> Node | None:
        return self.fields.get(name)


def _outside_family(wanted: Any, item: Any) -> bool:
    """Whether a literal cannot be any member of a family the path picked."""
    if not isinstance(item, dict) or "family" not in item or not isinstance(wanted, str):
        return False
    prefix = str(item["family"])
    if not wanted.startswith(prefix):
        return True
    suffix = wanted[len(prefix) :]
    if not suffix.isdigit():
        return True
    return not item["low"] <= int(suffix) <= item["high"]


def _merged(leaves: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Leaves with the state tests that decide nothing taken out."""
    changed = True
    while changed:
        changed = False
        seen: dict[str, int] = {}
        out: list[dict[str, Any]] = []
        for leaf in leaves:
            states = leaf["states"]
            merged = False
            for index, state in enumerate(states):
                rest = states[:index] + states[index + 1 :]
                partner = _key(leaf, rest, _negated(state))
                if partner in seen:
                    other = out[seen[partner]]
                    other["states"] = rest
                    seen = {_key(one, one["states"]): at for at, one in enumerate(out)}
                    merged = changed = True
                    break
            if merged:
                continue
            key = _key(leaf, states)
            if key in seen:
                changed = True
                continue
            seen[key] = len(out)
            out.append(leaf)
        leaves = out
    return leaves


def _key(leaf: dict[str, Any], states: list[str], extra: str | None = None) -> str:
    """A leaf's identity: its outcome and the rest of its conditions."""
    shown = sorted({*states, extra} if extra is not None else set(states))
    return repr(
        (
            leaf["item"],
            leaf["monster"],
            leaf["spawns"],
            leaf["quantity"],
            leaf["ranges"],
            sorted(leaf["picks"]),
            leaf["effects"],
            leaf["account_settings"],
            leaf.get("times"),
            leaf.get("slot"),
            leaf.get("spawn_count"),
            shown,
        )
    )


def _negated(state: str) -> str:
    """``!(x)`` for ``x``, and ``x`` for ``!(x)``."""
    if state.startswith("!(") and state.endswith(")"):
        return state[2:-1]
    return f"!({state})"


def _is_number(node: Node) -> bool:
    """A number literal, negative ones included."""
    node = unwrapped(node)
    if node.type == "number":
        return True
    return (
        node.type == "unary_expression"
        and node.named_children != []
        and unwrapped(node.named_children[-1]).type == "number"
        and node.text is not None
        and node.text.startswith(b"-")
    )


def _rounded(node: Node) -> Node:
    """The argument of ``Math.round(x)``, or ``node`` itself."""
    node = unwrapped(node)
    if node.type == "call_expression":
        arguments = node.child_by_field_name("arguments")
        callee = node.child_by_field_name("function")
        if (
            callee is not None
            and callee.text is not None
            and callee.text.endswith(b".round")
            and arguments is not None
            and len(arguments.named_children) == 1
        ):
            return unwrapped(arguments.named_children[0])
    return node


def _comparison(operator: str, flipped: bool) -> Any:
    """``test(number, value)`` for ``number <op> value`` (or ``value <op> number``)."""
    tests = {
        "==": lambda n, v: n == v,
        "!=": lambda n, v: n != v,
        "<": lambda n, v: n < v,
        ">": lambda n, v: n > v,
        "<=": lambda n, v: n <= v,
        ">=": lambda n, v: n >= v,
    }
    test = tests.get(operator)
    if test is None:
        return None
    return (lambda n, v: test(v, n)) if flipped else test


def _share(span: dict[str, Any]) -> float | None:
    """The chance a draw lands in ``[from, below)``."""
    draw = span["draw"]
    if not draw or draw.get("random") not in (RANDOM_INT, RANDOM_BETWEEN):
        return None
    low, high = float(draw["low"]), float(draw["high"])
    start = low if span["from"] is None else max(low, float(span["from"]))
    stop = span["below"]
    if draw["random"] == RANDOM_INT:
        last = high if stop is None else min(high, stop - 1e-9)
        count = sum(1 for value in range(int(low), int(high) + 1) if start <= value <= last)
        return count / (int(high) - int(low) + 1)
    end = high if stop is None else min(high, stop)
    return max(0.0, end - start) / (high - low)
