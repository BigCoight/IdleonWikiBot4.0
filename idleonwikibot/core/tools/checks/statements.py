"""Run a rule that is more than one expression, on either side of the check.

:mod:`core.tools.checks.against_bare_values` can only compare rules that are a single
returned expression, and 402 of 1,070 are not. 202 of those run statements: they
assign, branch and loop, and the loops are why a random environment cannot run
them -- ``for index in range(len(save.Compass[3]))`` walks a made-up number of
slots that do not exist.

So this adds two things. A **statement language** small enough to be
implemented twice without the two agreeing about a mistake -- assignment,
``if``/``elif``/``else``, a counted loop, ``break`` and ``return`` -- and a
**store** that can answer a read from a real cloud save, which is what makes a
loop terminate where the game's does.

**The store is the interesting half.** Reads are keyed by a *resolved*
signature: ``save.Spelunk[9][r]`` becomes ``save.Spelunk[9][3]`` once ``r`` is
3, so the same slot read twice reads the same value and two different slots do
not collide. An unknown key draws a number, once, from a source both sides
share -- so the page and the bundle always see the same environment without
either having to enumerate what the other will ask for.

Three keys are answered rather than drawn, and each is a bound something would
otherwise run away on:

- ``len(...)`` draws a small integer, because a list of 300 random entries turns
  a loop into a stall and no list in this game is that long.
- ``save....`` is answered from the real save when one is supplied. That is the
  whole point of Part C: a real list makes a real bound.
- ``probe(X)`` -- the page's ``X is set`` -- is false until something assigns to
  ``X`` in this run. The game's caches start empty on the call this models, so
  the memoising branch runs, which is the branch worth checking.
"""

from __future__ import annotations

import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.save.state import SaveState
from idleonwikibot.core.tools.checks.value_eval import (
    Undecidable,
    arith,
    evaluate,
    signature,
)

#: A statement, as both sides produce it. Loose on purpose: the expression trees
#: this holds are the loose tuples :mod:`core.tools.checks.value_eval` evaluates, and giving
#: the statements a stricter type than the expressions buys nothing.
Statement = tuple[Any, ...]
Block = Sequence[Statement]

#: How many statements one rule may run before it is called undecidable. A rule
#: that needs more than this is looping on a bound that is not real, which is a
#: failure to run it rather than a disagreement.
STEPS = 20_000

#: The largest list a drawn `len(...)` may claim. Real lists in this game run to
#: a few hundred; the loops that matter here are over a handful, and a bound this
#: size keeps thirty trials of a nested loop finishing.
MAX_LENGTH = 12

#: How far an alias chain is followed before it is assumed to be a cycle.
#: ``a = b, b = a`` is not something the compiler writes, but a bound loop is
#: cheaper than trusting it never will.
ALIAS_HOPS = 8

#: The augmenting assignments, and what each does to the old value.
AUGMENTED: dict[str, str] = {"+=": "+", "-=": "-", "*=": "*", "/=": "/"}


class Break(Exception):  # noqa: N818 -- control flow, not an error condition
    """A ``break`` reached the runner."""


class Returned(Exception):  # noqa: N818 -- control flow, not an error condition
    """A ``return`` reached the runner, carrying its value."""

    def __init__(self, value: Any) -> None:
        super().__init__(value)
        self.value = value


class Draws:
    """One value per key, drawn once and shared by both sides of a comparison.

    Both implementations of a rule have to see the same environment or a
    difference means nothing. Enumerating the reads up front is what the
    expression checker does and a statement can not: which slot
    ``save.Spelunk[9][r]`` is depends on how far the loop has got. Drawing
    lazily into a shared table gives the same guarantee without the enumeration.
    """

    def __init__(
        self,
        rng: random.Random,
        save: SaveState | None = None,
        answer: Callable[[str], Any] | None = None,
    ) -> None:
        """
        Args:
            rng: Where a value comes from when nothing can answer for it.
            save: A real cloud save, which answers every ``save.`` read it holds.
            answer: Anything else that can answer a key rather than have one
                invented -- the shipped tables, and other rules. Returns
                ``None`` for a key it cannot speak to. :mod:`core.tools.checks.oracle` uses
                it; the page-against-bundle check does not, because there both
                sides only have to see the *same* number.
        """
        self.rng = rng
        self.save = save
        self.answer = answer
        self.values: dict[str, Any] = {}
        #: Keys nothing could answer, so a number was made up. Kept apart from
        #: `Store.asked`, which is every key that was not computed in the run:
        #: for the page-against-bundle check what matters is that both sides ask
        #: the same questions, and for :mod:`core.tools.checks.oracle` what matters is that
        #: nothing was invented at all.
        self.invented: set[str] = set()
        #: Keys the real save answered. A rule that read none of these computes
        #: the same number whenever it is run; one that read some computes a
        #: number about an account at a moment, and two such numbers taken
        #: hours apart may differ without either being wrong.
        self.from_save: set[str] = set()

    def value(self, key: str) -> Any:
        if key not in self.values:
            self.values[key] = self._draw(key)
        return self.values[key]

    def _draw(self, key: str) -> Any:
        if key.startswith("probe("):
            return 0.0
        found = _from_save(self.save, key)
        if found is not None:
            self.from_save.add(key)
            return found
        if self.answer is not None:
            found = self.answer(key)
            if found is not None:
                return found
        self.invented.add(key)
        if key.startswith("len("):
            return float(self.rng.randint(0, MAX_LENGTH))
        return self.rng.choice(
            [
                self.rng.uniform(-50, 50),
                float(self.rng.randint(-20, 20)),
                self.rng.uniform(0, 1),
                float(self.rng.randint(1, 1000)),
            ]
        )


def _from_save(save: SaveState | None, key: str) -> Any:
    """A real value for a resolved read, or ``None`` when the save cannot say.

    Only ``save.`` reads and ``len(save. ...)`` are answered. Everything else --
    a shipped table, a call to another rule, a rule's own parameter -- is not
    the save's to know, and answering it with a plausible number would be the
    invented value the coding style bans.
    """
    if save is None:
        return None
    inside = key[4:-1] if key.startswith("len(") and key.endswith(")") else key
    parsed = _slot(inside)
    if parsed is None:
        return None
    container, path = parsed
    found = save.reach(container, path)
    if not found.reached:
        return None
    if inside is not key:
        return float(len(found.value)) if hasattr(found.value, "__len__") else None
    if isinstance(found.value, bool):
        return float(found.value)
    return float(found.value) if isinstance(found.value, (int, float)) else found.value


def _slot(key: str) -> tuple[str, tuple[int, ...]] | None:
    """``save.Holes[11][37]`` -> ``("Holes", (11, 37))``, or ``None``.

    Reading a resolved key back with a pattern is reading text this module
    wrote, which is the one place the no-regex rule does not reach -- but it is
    written out by hand here anyway, because the key is a handful of characters
    and a pattern for it would be harder to check than the loop.
    """
    if not key.startswith("save."):
        return None
    rest = key[len("save.") :]
    container, _, tail = rest.partition("[")
    if not container.isidentifier():
        return None
    path: list[int] = []
    while tail:
        head, closer, tail = tail.partition("]")
        if not closer:
            return None
        try:
            path.append(int(float(head)))
        except ValueError:
            return None
        if tail.startswith("["):
            tail = tail[1:]
        elif tail:
            return None
    return container, tuple(path)


class Store(dict[str, Any]):
    """One side's view of the environment: shared draws, private writes.

    A ``dict`` on purpose, so :func:`value_eval.evaluate` reads it with no
    change of its own. What is added is :meth:`__missing__`: an unseen key is
    drawn from the shared table rather than raising, and an assignment simply
    puts a value in, shadowing the draw for this side only.
    """

    def __init__(self, draws: Draws) -> None:
        super().__init__()
        self.draws = draws
        #: Locals that hold a container rather than a copy of one. See
        #: :func:`resolver` for why this is needed and what it costs.
        self.aliases: dict[str, str] = {}
        #: Every key this side had to draw a value for rather than compute.
        #: Compared between the two sides afterwards: if they drew different
        #: keys they were not given the same environment, and a difference in
        #: their answers says nothing about the game (see
        #: :mod:`core.tools.checks.against_bare_values`).
        self.asked: set[str] = set()

    def __missing__(self, key: str) -> Any:
        self.asked.add(key)
        return self.draws.value(key)

    def assign(self, key: str, value: Any) -> None:
        self[key] = value
        # `X is set` is a question about whether anything has been put there
        # yet, and this is the moment something has.
        self[f"probe({key})"] = 1.0


def resolver(store: Store) -> Callable[[Any], str]:
    """A signature that evaluates its subscripts against ``store``.

    ``save.Spelunk[9][r]`` is a different slot on every turn of the loop, and
    the plain signature spells all of them the same way. That collapses a whole
    list into one value and hides exactly the bugs a loop is worth running for.
    """

    def resolve(node: Any) -> str:
        kind = node[0]
        if kind == "index":
            base = _rooted(resolve(node[1]), store)
            return f"{base}[{_spell(evaluate(node[2], store, resolve))}]"
        if kind == "member":
            return f"{_rooted(resolve(node[1]), store)}.{node[2]}"
        if kind == "name":
            return _rooted(str(node[1]), store)
        if kind == "probe":
            return f"probe({resolve(node[1])})"
        if kind == "in":
            # Neither side can compute a membership test -- the container is
            # opaque -- so it is a read, and a read has to name the slot it
            # actually reached. Spelled by `signature` it kept the loop
            # variable's own name, so the page's `"Tempest" in
            # save.EquipmentOrder[0][round(5 + 2 * index)]` and the bundle's
            # same read through `_` were two different questions.
            return f"{resolve(node[1])} in {resolve(node[2])}"
        if kind == "call":
            inside = ", ".join(
                _spell(evaluate(one, store, resolve)) for one in node[2]
            )
            return f"{resolve(node[1])}({inside})"
        return signature(node)

    return resolve


def _rooted(base: str, store: Store) -> str:
    """Follow an alias, so a local holding a container names the container.

    The compiler writes ``e = getGameAttribute("DNSM"), e.h.SpelunkyDN = 25``
    where the page writes ``cache.DNSM.SpelunkyDN = 25``. Both assign the same
    field of the same object; keyed by their own spelling they are two different
    slots, and the page's later read of it draws a random number on the bundle's
    side. Following the alias makes the two sides agree about which slot they
    mean, which is the whole basis of the comparison.

    What it costs: an alias is a snapshot, so a local still points at whatever
    its source *was* if the source name is later rebound. Nothing in this
    bundle rebinds ``getGameAttribute("DNSM")``, and the alternative is a
    reference-counting object model for a language this does not otherwise need
    one for.
    """
    seen = base
    for _hop in range(ALIAS_HOPS):
        found = store.aliases.get(seen)
        if found is None or found == seen:
            return seen
        seen = found
    return seen


def _spell(value: Any) -> str:
    """A value as part of a key. Integral floats lose the `.0`.

    A container is spelled by its kind and size rather than its contents. It
    only ever appears as an argument to something neither side can compute
    anyway, and spelling one out puts a thousand numbers in a key that is then
    printed in a report.
    """
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    if isinstance(value, list):
        return f"list[{len(value)}]"
    if isinstance(value, dict):
        return f"map[{len(value)}]"
    return str(value)


@dataclass
class Budget:
    """How many statements are left before a rule is called undecidable."""

    left: int = STEPS

    def spend(self) -> None:
        self.left -= 1
        if self.left <= 0:
            raise Undecidable(f"more than {STEPS} statements")


def run(block: Block, store: Store, budget: Budget | None = None) -> Any:
    """Run a rule's statements and return what it returns.

    Raises:
        Undecidable: If the rule runs off the end without returning, or spends
            its budget. Both are reported as unchecked rather than as an answer,
            because an answer this did not actually compute is the plausible
            wrong value that costs more than an error.
    """
    budget = budget or Budget()
    resolve = resolver(store)
    try:
        _block(block, store, resolve, budget)
    except Returned as done:
        return done.value
    except Break as loose:
        raise Undecidable("break outside a loop") from loose
    raise Undecidable("ran off the end without returning")


def _block(block: Block, store: Store, resolve: Any, budget: Budget) -> None:
    for statement in block:
        budget.spend()
        _statement(statement, store, resolve, budget)


def _statement(statement: Statement, store: Store, resolve: Any, budget: Budget) -> None:
    kind = statement[0]
    if kind == "do":
        evaluate(statement[1], store, resolve)
        return
    if kind == "assign":
        _assign(statement, store, resolve)
        return
    if kind == "return":
        raise Returned(
            None if statement[1] is None else evaluate(statement[1], store, resolve)
        )
    if kind == "break":
        raise Break
    if kind == "if":
        for condition, body in statement[1]:
            if _true(evaluate(condition, store, resolve)):
                _block(body, store, resolve, budget)
                return
        _block(statement[2], store, resolve, budget)
        return
    if kind == "loop":
        _loop(statement, store, resolve, budget)
        return
    raise Undecidable(f"cannot run {kind}")


def _assign(statement: Statement, store: Store, resolve: Any) -> None:
    _, target, operator, value = statement
    key = resolve(target)
    # `e = getGameAttribute("DNSM")` puts a *container* in a local, and the
    # next line reaches through it: `e.h.X = 1` is the page's `cache.DNSM.X = 1`
    # and has to be keyed as that or the page's later read of it draws a number
    # instead. Recorded as an alias and deliberately not evaluated -- reading
    # `cache.DNSM` here would draw a value for something neither side ever asks
    # the value of, and the two would then be reported as unrunnable.
    #
    # Narrow on purpose, and each half of the test is load-bearing. The target
    # must be a bare local: `e.h.X = t` copies a number into a field and is not
    # an alias, and treating it as one made a later write to that field land on
    # `t`. The value must be a member or a subscript: `s = t` copies whatever
    # `t` holds now, and following it later would report the wrong number once
    # `t` moved on.
    if operator == "=" and target[0] == "name" and value[0] in ("member", "index"):
        store.aliases[key] = resolve(value)
        store[f"probe({key})"] = 1.0
        return
    store.aliases.pop(key, None)
    found = evaluate(value, store, resolve)
    if operator in AUGMENTED:
        found = arith(AUGMENTED[operator], store[key], found)
    store.assign(key, found)


def _loop(statement: Statement, store: Store, resolve: Any, budget: Budget) -> None:
    _, setup, condition, step, body = statement
    _block(setup, store, resolve, budget)
    while True:
        budget.spend()
        if not _true(evaluate(condition, store, resolve)):
            return
        try:
            _block(body, store, resolve, budget)
        except Break:
            return
        _block(step, store, resolve, budget)


def _true(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    return bool(value)
