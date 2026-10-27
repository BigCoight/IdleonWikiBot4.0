"""A hole on a behaviour's scratch list: ``this._GenINFO[n]`` read as what the
behaviour pushed ``n``-th.

The hole's code is the index, a whole number; :class:`~facts.shapes.pieces.Pieces`
then reads the push in the behaviour holding the match, through
:mod:`core.extract.pushed` (its order, its refusals). So a fact names the list
entry it reads by the code that reads it, never by a position worked out by hand.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    enclosing_behaviour,
    pushed_lists,
    text_of,
)
from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.pushed import push_at, pushed_at, pushes_from
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, Int
from idleonwikibot.facts.shapes.pattern import matches, pattern


@dataclass(frozen=True, slots=True)
class Pushed:
    """The value the behaviour pushed at the index this hole holds.

    By default the pushed literal, or the list of literals a temporary list
    held. ``split`` splits a pushed text on it; ``code`` gives the pushed code
    as the bundle writes it, for a value the game computes; ``shaped`` is a
    pattern that code must match, so a push that moved is a refusal, not
    another entry. ``index`` also gives the index itself, under that name.
    ``skip`` leaves out a pushed list's first entries: the place a list keeps
    before its first real one. ``whole`` reads each pushed number as a whole
    number, as ``1e4`` is written for ``10000``; ``real`` each as a number
    that may have a fraction, as a model of hours or chances holds it. ``onto`` reads the literals
    pushed onto ``_GenINFO[n]`` itself, in order, where the behaviour builds a
    list in place (:func:`core.extract.code_literals.pushed_lists`). ``of``
    names the behaviour whose push it is, where the code reads another
    behaviour's list (``getBehavior("ActorEvents_623")._GenINFO[68]``).
    ``shift`` reads the push that many places after the index: the entry a
    behaviour pushes right after the one its code reads.
    """

    split: str | None = None
    code: bool = False
    shaped: str | None = None
    index: str | None = None
    skip: int = 0
    whole: bool = False
    real: bool = False
    onto: bool = False
    of: str | None = None
    shift: int = 0

    def read(self, node: Canon) -> int:
        return Int(0).read(node)

    def describe(self) -> str:
        return "the index of a pushed scratch-list entry"

    def resolve(self, index: int, at: int, root: Node, source: bytes) -> Any:
        """The push at ``index`` in the behaviour holding byte ``at``.

        Raises:
            FactNotFound: If ``at`` is in no behaviour, the push is not found as
                :mod:`core.extract.pushed` reads pushes, or is not of its shape.
        """
        index += self.shift
        while root.parent is not None:
            # A part read inside one function still reads pushes in the whole bundle.
            root = root.parent
        prototypes = behaviour_prototypes(root, source)
        holder = root.descendant_for_byte_range(at, at)
        if holder is None:
            raise FactNotFound(f"byte {at} is outside the bundle")
        named = self.of if self.of is not None else enclosing_behaviour(prototypes, holder)
        if named not in prototypes:
            raise FactNotFound(f"{named} is no behaviour of this build")
        prototype = prototypes[named]
        if self.onto:
            return pushed_lists(prototype, source, (index,))[index]
        if self.code or self.shaped is not None:
            value = push_at(prototype, index).child_by_field_name("arguments")
            pushed = value.named_children[0] if value is not None and value.named_children else None
            if pushed is None:
                raise FactNotFound(f"_GenINFO[{index}] is pushed with no value")
            if self.shaped is not None and not matches(pattern(self.shaped), canonical_of(pushed)):
                raise FactNotFound(f"_GenINFO[{index}] is pushed `{text_of(pushed, source)[:80]}`, not {self.shaped}")
            if self.code:
                return text_of(pushed, source)
        literal = pushed_at(prototype, source, index)
        if self.skip:
            if not isinstance(literal, list) or len(literal) <= self.skip:
                raise FactNotFound(f"_GenINFO[{index}] is pushed `{literal!r}`, not a list past its first {self.skip}")
            literal = literal[self.skip:]
        if self.whole or self.real:
            return _numbers(literal, index, self.whole)
        if self.split is None:
            return literal
        if not isinstance(literal, str):
            raise FactNotFound(f"_GenINFO[{index}] is pushed `{literal!r}`, not a text to split")
        return literal.split(self.split)


@dataclass(frozen=True, slots=True)
class Pushes:
    """The literals pushed to one list from this push on: the hole is the first
    push's value, ``first``, and the pushes to the same list that follow it
    (:func:`core.extract.pushed.pushes_from`). ``skip`` leaves out the first
    entries; ``words`` takes only a run of words, and refuses any other run, so
    the pattern matches the list the fact wants.
    """

    first: Any
    skip: int = 0
    words: bool = False

    def read(self, node: Canon) -> list[Any]:
        raise HoleRefused("a run of pushes needs the bundle's tree")

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[Any]:
        argument = root.descendant_for_byte_range(node.start, node.end)
        call = argument.parent.parent if argument is not None and argument.parent is not None else None
        if call is None or call.type != "call_expression":
            raise HoleRefused("not the value of a push")
        try:
            pushed = pushes_from(call, source)
        except FactNotFound as error:
            raise HoleRefused(str(error)) from error
        if not pushed or pushed[0] != self.first:
            raise HoleRefused(f"a run that does not start with {self.first!r}")
        if self.words and not (len(pushed) > 1 and all(isinstance(one, str) and one.replace("_", "").isalnum() for one in pushed)):
            raise HoleRefused("a run that is not of words")
        return pushed[self.skip:]

    def describe(self) -> str:
        return f"a run of pushes from {self.first!r}"


def resolved(
    values: Mapping[str, Any],
    spans: Mapping[str, tuple[tuple[int, int], ...]],
    holes: Mapping[str, Any],
    source: bytes,
    root: Node | None,
) -> dict[str, Any]:
    """One match's values, each :class:`Pushed` hole read as its push (each of
    a list, at its own span), and its index kept where the hole names one.

    Raises:
        FactNotFound: If a pushed hole has no bundle tree to read in, or its
            push does not read.
    """
    read = dict(values)
    for name, value in values.items():
        hole = holes.get(name)
        if not isinstance(hole, Pushed):
            continue
        if root is None:
            raise FactNotFound(f"hole {name} reads a push, and no bundle was given")
        read[name] = (
            [hole.resolve(one, span[0], root, source) for one, span in zip(value, spans[name], strict=True)]
            if isinstance(value, list) else hole.resolve(value, spans[name][0][0], root, source)
        )
        if hole.index is not None:
            read[hole.index] = value
    return read


def _numbers(pushed: Any, index: int, whole: bool) -> Any:
    """``pushed``, a number or a list of them, each as a whole number or,
    without ``whole``, as a float.

    Raises:
        FactNotFound: If one is not a number, or with ``whole`` not a whole one.
    """
    listed = pushed if isinstance(pushed, list) else [pushed]
    if not all(isinstance(one, int | float) and not isinstance(one, bool) and (not whole or float(one).is_integer()) for one in listed):
        raise FactNotFound(f"_GenINFO[{index}] is pushed `{pushed!r}`, not {'whole ' if whole else ''}numbers")
    read = [int(one) if whole else float(one) for one in listed]
    return read if isinstance(pushed, list) else read[0]


@dataclass(frozen=True, slots=True)
class PushedAt:
    """The slot of ``list`` the picture ``picture`` is pushed into: how many
    times the function holding this literal pushes onto ``list`` before it. The
    hole's code must be that picture's literal."""

    picture: str
    list: str

    def read(self, node: Canon) -> int:
        raise HoleRefused("a pushed slot needs the bundle's tree")

    def read_in(self, node: Canon, source: bytes, root: Node) -> int:
        if node.kind != "str" or node.value != self.picture:
            raise HoleRefused(f"`{node.label[:60]}` is not {self.picture}")
        at = root.descendant_for_byte_range(node.start, node.end)
        setup = at
        while setup is not None and setup.type not in ("function_expression", "function_declaration", "method_definition"):
            setup = setup.parent
        if at is None or setup is None:
            raise HoleRefused(f"{self.picture} is created outside a function")
        tree = canonical_of(setup)
        return sum(1 for one in tree.walk() if one.start < at.start_byte and one.kind == "method"
                   and one.label == "push" and one.children and text(one.children[0]) == self.list)

    def describe(self) -> str:
        return f"the slot of {self.list} {self.picture} is pushed into"
