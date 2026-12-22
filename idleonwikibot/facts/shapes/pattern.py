"""Patterns: code with holes, matched against the canonical tree.

A pattern is JavaScript in the rule runner's names, parsed and canonicalised
exactly as the bundle is, so ``P<5`` in a pattern meets ``5>P`` in the code:

- ``$name`` is a named hole: it matches any one node, and a name used twice
  must hold the same code both times;
- ``$_`` matches any one node and keeps nothing;
- ``$$$`` matches any number of arguments, operands or statements, including
  none: ``x + $$$`` is ``x`` with any other terms, or ``x`` alone;
- ``$$$name`` matches a run of statements as ``$$$`` does, and holds them as
  one block: ``if (c) { $$$body }`` is a whole branch, however long;
- a block's statements and a block holding one comma sequence of them are
  matched alike, as the minifier writes either between builds;
- a bare name matches an identifier or a game attribute of that name;
- **a name of one or two lower-case letters is the minifier's local** (``i``,
  ``t``, ``d``): it matches any local of one or two characters, the same local
  at every place the pattern writes it. The minifier renames its locals between
  builds, so a pattern that wrote ``i`` refused every build that named it ``n``.
  **A local holds across one reading** (:func:`one_reading`): once a pattern
  the reading accepts binds ``i`` (:func:`hold`), every later pattern's ``i``
  matches only that code local, so ``$n == i`` does not read ``9 == j``.

**Operands canonical order sorted are matched as a set**, so ``a + b`` meets
``b + a``; everything else is matched in order. A sequence ``(x, v)`` met where
the pattern wants a value is matched by its value ``v``: the minifier folds a
loop's step into its condition (``9>d&&(_=d++,.5>c.randomFloat())``), and the
step is not what a fact reads.

:func:`nearest` scores every candidate against a pattern that matched nothing,
so a refusal can show the code that came closest and say what differs.
"""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from functools import cache

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.logic.canonical import (
    SYMMETRIC,
    Canon,
    canonical,
    make,
    stringy,
    text,
)

#: A hole that keeps nothing.
ANY = "$_"
#: A number of list items.
REST = "$$$"

#: What a match holds: each named hole's code.
Binding = dict[str, Canon]

#: A minifier's local as a pattern writes it, and as the code holds it.
_LOWER, _DIGITS = "abcdefghijklmnopqrstuvwxyz", "0123456789"
_WORD = _LOWER + _LOWER.upper() + "_$"
#: How a local is bound while a pattern is matched; dropped from the binding after.
_LOCAL_KEY = "@"
#: The locals the current reading holds, by the pattern's name for each; None outside a reading.
_HELD: ContextVar[dict[str, Canon] | None] = ContextVar("held_locals", default=None)


class Bound(dict[str, Canon]):
    """A match's holes; :attr:`locals` the minifier's locals it bound, by the
    pattern's name for each, which a later pattern of the same reading holds to."""

    locals: dict[str, Canon]


def _is_local(label: str, first: str, second: str) -> bool:
    return 1 <= len(label) <= 2 and label[0] in first and all(one in second for one in label[1:])  # noqa: PLR2004 -- a local's most letters


def is_code_local(label: str) -> bool:
    """Whether a name the code holds is a minifier's local: one or two characters."""
    return _is_local(label, _WORD, _WORD + _DIGITS)


def is_pattern_local(label: str) -> bool:
    """Whether a name a pattern writes stands for any of the minifier's locals."""
    return _is_local(label, _LOWER, _LOWER + _DIGITS)


class PatternError(ValueError):
    """A pattern that cannot be parsed, or is not a pattern of one thing."""


@cache
def pattern(source: str) -> Canon:
    """``source`` as a canonical tree with holes.

    One expression is that expression; several statements are a block, which
    matches a run of statements anywhere in a block of the code.

    Raises:
        PatternError: If ``source`` does not parse, or is a bare hole.
    """
    tree = parse(source.encode())
    root = tree.root_node
    if root.has_error:
        raise PatternError(f"the pattern does not parse: {source!r}")
    statements = [one for one in root.named_children if one.type != "comment"]
    node = statements[0] if len(statements) == 1 else root
    if node.type == "expression_statement" and node.named_children:
        node = node.named_children[0]
    built = canonical(node)
    if is_hole(built):
        raise PatternError(f"a pattern must be more than a hole: {source!r}")
    return built


def is_hole(node: Canon) -> bool:
    return node.kind == "name" and node.label.startswith("$")


def hole_name(label: str) -> str:
    """A hole's name: ``$name``'s, or a named run's (``$$$name``)."""
    return label[3:] if _is_run(label) else label[1:]


def _is_run(label: str) -> bool:
    return label.startswith(REST) and len(label) > len(REST)


def holes_in(node: Canon) -> list[str]:
    """The named holes of ``node``, in order, each once."""
    found: list[str] = []
    for one in node.walk():
        if is_hole(one) and one.label not in {ANY, REST} and hole_name(one.label) not in found:
            found.append(hole_name(one.label))
    return found


@contextmanager
def one_reading() -> Iterator[None]:
    """One reading of the code: a local a pattern of it binds, once accepted
    (:func:`hold`), holds for every later pattern. A reading inside another is
    part of it."""
    if _HELD.get() is not None:
        yield
        return
    token = _HELD.set({})
    try:
        yield
    finally:
        _HELD.reset(token)


def hold(binding: Binding) -> None:
    """Keep the locals of a match the reading accepted, for its later patterns;
    a binding made without matching (a lone hole's) binds none."""
    held = _HELD.get()
    if held is not None and isinstance(binding, Bound):
        held.update(binding.locals)


def matches(p: Canon, t: Canon) -> list[Bound]:
    """Every distinct way ``p`` matches ``t`` at ``t`` itself; a local the
    reading holds (:func:`hold`) matches only the code it holds."""
    seed: Binding = {f"{_LOCAL_KEY}{name}": code for name, code in (_HELD.get() or {}).items()}
    if p.kind in {"block", "seq"} and t.kind in {"block", "seq"}:
        # A pattern of several statements matches a run of them, in a block or
        # a comma sequence alike: both run in the order written.
        bindings = _list([_rest(p), *p.children, _rest(p)], list(t.children), seed)
    else:
        bindings = _match(p, t, seed)
    unique: dict[tuple[tuple[str, bytes], ...], Bound] = {}
    for found in bindings:
        one = Bound({key: code for key, code in found.items() if not key.startswith(_LOCAL_KEY)})
        one.locals = {key.removeprefix(_LOCAL_KEY): code for key, code in found.items() if key.startswith(_LOCAL_KEY)}
        unique.setdefault(tuple(sorted((k, v.digest) for k, v in one.items())), one)
    written = sorted(
        {hole_name(one.label): one.start for one in p.walk() if is_hole(one) and one.label not in {ANY, REST}}.items(),
        key=lambda item: item[1],
    )
    return _in_code_order(list(unique.values()), [name for name, _at in written])


def _in_code_order(bindings: list[Bound], order: list[str]) -> list[Bound]:
    """Where holes in a sorted sum could bind either way round, the way that
    reads them in the code's order: ``Dreamstuff("CloudBonus", $first) +
    Dreamstuff("CloudBonus", $second)`` reads the first-written as ``first``.

    Args:
        order: The holes in the order the pattern's text writes them.
    """
    if len(bindings) < 2:
        return bindings
    keys = {name for one in bindings for name in one}
    if any(set(one) != keys for one in bindings):
        return bindings
    same_values = {tuple(sorted(v.digest for v in one.values())) for one in bindings}
    if len(same_values) != 1:
        return bindings
    named = [name for name in order if name in keys]
    ordered = [one for one in bindings if [one[n].start for n in named] == sorted(one[n].start for n in named)]
    return ordered[:1] or bindings


def _rest(at: Canon) -> Canon:
    return Canon("name", REST, (), at.start, at.start, None, b"rest")


def _match(p: Canon, t: Canon, bound: Binding) -> Iterator[Binding]:
    if is_hole(p):
        yield from _hole(p.label, t, bound)
        return
    if p.kind == "name" and t.kind == "attr" and p.label == t.label:
        yield bound
        return
    if p.kind == "name" and is_pattern_local(p.label):
        if t.kind == "name" and is_code_local(t.label):
            yield from _hole(f"${_LOCAL_KEY}{p.label}", t, bound)
        return
    if p.kind == "block" and t.kind == "empty" and all(one.kind == "name" and one.label == REST for one in p.children):
        # `else { $$$ }` is any else, or none.
        yield bound
        return
    if p.kind != t.kind or p.label != t.label:
        if t.kind == "seq" and p.kind != "seq" and t.children:
            yield from _match(p, t.children[-1], bound)
        alone = lone_term(p)
        if alone is not None:
            yield from _match(alone, t, bound)
        return
    if _unordered(t):
        yield from _bag(list(p.children), list(t.children), bound)
    elif p.kind == "block":
        yield from _list(_items(p), _items(t), bound)
    else:
        yield from _list(list(p.children), list(t.children), bound)


def _items(block: Canon) -> list[Canon]:
    """A block's statements; a block holding one comma sequence, the sequence's
    items: the minifier writes a loop's body either way between builds."""
    if len(block.children) == 1 and block.children[0].kind == "seq":
        return list(block.children[0].children)
    return list(block.children)


def lone_term(p: Canon) -> Canon | None:
    """The one term of a sum or product written ``term + $$$``: with no other
    terms, the code is that term alone."""
    if p.kind != "binary" or p.label not in {"+", "*"}:
        return None
    terms = [one for one in p.children if not (one.kind == "name" and one.label == REST)]
    return terms[0] if len(terms) == 1 and len(p.children) > 1 else None


def _hole(name: str, t: Canon, bound: Binding) -> Iterator[Binding]:
    if name in {ANY, REST}:
        yield bound
        return
    key = hole_name(name)
    if key in bound:
        if bound[key].digest == t.digest:
            yield bound
        return
    yield {**bound, key: t}


def _unordered(t: Canon) -> bool:
    """Whether canonical order sorted ``t``'s operands."""
    if t.kind != "binary":
        return False
    return t.label == "*" or t.label in SYMMETRIC or (t.label == "+" and not stringy(t.children))


def _list(ps: list[Canon], ts: list[Canon], bound: Binding) -> Iterator[Binding]:
    if not ps:
        if not ts:
            yield bound
        return
    first, others = ps[0], ps[1:]
    if first.kind == "name" and first.label == REST:
        for skipped in range(len(ts) + 1):
            yield from _list(others, ts[skipped:], bound)
        return
    if first.kind == "name" and _is_run(first.label):
        for taken in range(len(ts) + 1):
            run = ts[:taken]
            block = make("block", "", run, run[0].start if run else first.start, run[-1].end if run else first.start)
            for after in _hole(first.label, block, bound):
                yield from _list(others, ts[taken:], after)
        return
    if not ts:
        return
    for after in _match(first, ts[0], bound):
        yield from _list(others, ts[1:], after)


def _bag(ps: list[Canon], ts: list[Canon], bound: Binding) -> Iterator[Binding]:
    rest = any(one.kind == "name" and one.label == REST for one in ps)
    wanted = [one for one in ps if not (one.kind == "name" and one.label == REST)]
    if not wanted:
        if rest or not ts:
            yield bound
        return
    first, others = wanted[0], wanted[1:]
    tail = [*others, *([_rest(first)] if rest else [])]
    for position, candidate in enumerate(ts):
        for after in _match(first, candidate, bound):
            yield from _bag(tail, ts[:position] + ts[position + 1 :], after)


@dataclass(frozen=True, slots=True)
class Near:
    """The candidate that came closest to a pattern, and how it differs."""

    node: Canon
    #: The share of the pattern's nodes the candidate has.
    score: float
    #: ``(pattern part, the code in its place or None)``, outermost first.
    differences: tuple[tuple[Canon, Canon | None], ...]

    def holes_missed(self) -> list[str]:
        """The named holes inside a part of the pattern the candidate lacks."""
        missed: list[str] = []
        for part, _found in self.differences:
            missed.extend(one for one in holes_in(part) if one not in missed)
        return missed

    def describe(self) -> str:
        parts = []
        for part, found in self.differences[:4]:
            where = f"`{text(found)[:80]}`" if found is not None else "nothing"
            parts.append(f"`{text(part)[:80]}` where the code has {where}")
        return "; ".join(parts)


def nearest(p: Canon, scopes: Sequence[Canon]) -> Near | None:
    """The node in ``scopes`` that matches the most of ``p``, or None where no
    node is even of ``p``'s kind."""
    best: Near | None = None
    for scope in scopes:
        for candidate in scope.walk():
            if candidate.kind != p.kind:
                continue
            got, total, differences = _score(p, candidate)
            score = got / total if total else 0.0
            if best is None or score > best.score:
                best = Near(candidate, score, tuple(differences))
    return best


def _score(p: Canon, t: Canon | None) -> tuple[int, int, list[tuple[Canon, Canon | None]]]:
    """``(nodes matched, nodes in p, differences)``, matching leniently."""
    size = sum(1 for one in p.walk() if not (is_hole(one) and one.label == REST))
    if is_hole(p):
        return (0, 0, []) if p.label == REST else (1, 1, [] if t is not None else [(p, None)])
    if t is None or p.kind != t.kind or p.label != t.label:
        if p.kind == "name" and t is not None and t.kind == "attr" and p.label == t.label:
            return 1, 1, []
        if t is not None and p.kind == "binary" and p.label in {"+", "*"}:
            # A sum that lost terms down to one is that term: the others are
            # what is missing, not the whole sum.
            one_term = Canon("binary", p.label, (t,), t.start, t.end, None, b"")
            got, total, differences = _score(p, one_term)
            return got - 1, total, differences
        return 0, size, [(p, t)]
    got, total, differences = 1, 1, []
    for part, found in _paired(p, t):
        one_got, one_total, one_differences = _score(part, found)
        got, total = got + one_got, total + one_total
        differences.extend(one_differences)
    return got, total, differences


def _paired(p: Canon, t: Canon) -> list[tuple[Canon, Canon | None]]:
    """Each child of ``p`` with the child of ``t`` it is compared against."""
    wanted = [one for one in p.children if not (is_hole(one) and one.label == REST)]
    if not _unordered(t):
        offered: list[Canon | None] = list(t.children)
        return [(one, offered[at] if at < len(offered) else None) for at, one in enumerate(wanted)]
    free = list(t.children)
    pairs: list[tuple[Canon, Canon | None]] = []
    for one in wanted:
        scored = [(_score(one, candidate)[0], at) for at, candidate in enumerate(free)]
        if not scored or max(scored)[0] == 0:
            pairs.append((one, None))
            continue
        _got, at = max(scored)
        pairs.append((one, free.pop(at)))
    return pairs
