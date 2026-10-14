"""The keyed-chain shape: a chain of equality tests read as ``{key: value}``.

``0==t?2:1==t?4:2==t?7:...:8==t?125:1`` is a table the game wrote as code: the
value for each ``t``, and the one it gives for any other. It is read from the
canonical tree, not run, so the record is the game's own list::

    {"reads": "t", "keys": {"0": 2, "1": 4, ...}, "otherwise": 1}

- **a test is** ``S == n``, ``S == n || S == m`` (one key per member), or tests
  on several terms joined by ``&&`` (``W == 0 && U == 8``), whose key names the
  terms' numbers in the order the first test names them, ``"0:8"``, as
  :mod:`facts.shapes.fills` keys a screen;
- **a value is a number or a string** the code writes. An arm that gives code is
  refused, naming it: the value would be a guess;
- **every test names the same terms**, and no key is tested twice.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Anchor
from idleonwikibot.facts.shapes.chain import find_chain


def keyed_arms(chain: Canon) -> tuple[tuple[Canon, ...], list[tuple[list[str], Canon]], Canon]:
    """The terms a chain tests, each arm as ``(its keys, the code it gives)``,
    and the code given for any other key.

    Raises:
        FactNotFound: If the chain is not a run of equality tests on whole
            numbers.
    """
    subjects: list[Canon] = []
    arms: list[tuple[list[str], Canon]] = []
    node = chain
    while node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        found = _tested(test, subjects, bool(arms))
        if found is None:
            raise FactNotFound(f"`{text(test)[:80]}` is not a test of a term against whole numbers")
        arms.append((found, arm))
        node = rest
    if not arms:
        raise FactNotFound(f"`{text(chain)[:80]}` tests nothing against a whole number")
    return tuple(subjects), arms, node


def read_keyed(chain: Canon) -> tuple[tuple[str, ...], dict[str, Any], Any]:
    """The terms a chain tests, the value by key, and the value for any other.

    Raises:
        FactNotFound: If the chain is not a run of equality tests on whole
            numbers giving numbers or strings.
    """
    subjects, arms, otherwise = keyed_arms(chain)
    keys: dict[str, Any] = {}
    for found, arm in arms:
        value = _value(arm)
        for key in found:
            if key in keys:
                raise FactNotFound(f"the chain tests {key} twice")
            keys[key] = value
    return tuple(text(one) for one in subjects), keys, _value(otherwise)


def _value(node: Canon) -> Any:
    if node.kind in {"num", "str"} and node.value is not None:
        value = node.value
        return int(value) if isinstance(value, float) and value.is_integer() else value
    raise FactNotFound(f"`{text(node)[:80]}` is code, not a value")


def _tested(test: Canon, subjects: list[Canon], fixed: bool) -> list[str] | None:
    """The keys one test selects, or None where it is not a test on the terms.

    The first test names the terms, in the order the code writes them; every
    later one must test those and no others.
    """
    if test.kind == "binary" and test.label == "||":
        parts = [_tested(one, subjects, fixed) for one in test.children]
        if any(one is None for one in parts):
            return None
        return [key for one in parts for key in (one or [])]
    conjuncts = test.children if test.kind == "binary" and test.label == "&&" else (test,)
    pairs: list[tuple[Canon, int]] = []
    for one in conjuncts:
        if one.kind != "binary" or one.label not in {"==", "==="} or len(one.children) != 2:
            return None
        first, second = one.children
        term, number = (second, first) if first.kind == "num" else (first, second)
        if number.kind != "num" or not isinstance(number.value, float) or not number.value.is_integer():
            return None
        if term.kind in {"num", "str"}:
            return None
        pairs.append((term, int(number.value)))
    if not fixed and not subjects:
        subjects.extend(term for term, _number in sorted(pairs, key=lambda pair: pair[0].start))
    digests = [one.digest for one in subjects]
    numbers = {digests.index(term.digest): number for term, number in pairs if term.digest in digests}
    if len(numbers) != len(pairs) or sorted(numbers) != list(range(len(subjects))):
        return None
    return [":".join(str(numbers[i]) for i in range(len(subjects)))]


def _record(keyed: tuple[tuple[str, ...], dict[str, Any], Any]) -> Record:
    reads, keys, otherwise = keyed
    return {"reads": ", ".join(reads), "keys": keys, "otherwise": otherwise}


@dataclass(frozen=True, eq=False)
class Keyed:
    """A keyed chain, read from the code. Compared and hashed as itself.

    With ``holds``, the chain is the one around that string, inside the scopes
    of ``anchor``, as :class:`~facts.shapes.chain.Chain` finds it.
    """

    anchor: Anchor | None = None
    holds: str | float | None = None
    record: Callable[[tuple[tuple[str, ...], dict[str, Any], Any]], Record] = field(default=_record)

    def __call__(self, node: Node, source: bytes) -> Record:
        return self.record(read_keyed(find_chain(node, source, self.anchor, self.holds)))


__all__ = ["Keyed", "keyed_arms", "read_keyed"]
