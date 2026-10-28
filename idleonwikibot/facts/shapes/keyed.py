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

:class:`Keyed` is :class:`~facts.shapes.branches.PerBranch` with its arms read
as values, and is declared there.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text


def keyed_arms(chain: Canon) -> tuple[tuple[Canon, ...], list[tuple[list[str], Canon]], Canon]:
    """The terms a chain tests, each arm as ``(its keys, the code it gives)``,
    and the code given for any other key.

    Raises:
        FactNotFound: If the chain is not a run of equality tests on whole
            numbers, or gives nothing for any other key.
    """
    subjects, arms, otherwise = keyed_branches(chain)
    if otherwise is None:
        raise FactNotFound(f"`{text(chain)[:80]}` gives nothing for any other key")
    return subjects, arms, otherwise


def keyed_branches(chain: Canon) -> tuple[tuple[Canon, ...], list[tuple[list[str], Canon]], Canon | None]:
    """:func:`keyed_arms` for any chain of keyed tests: ``k == 0 ? A : ...``,
    ``if (k == 0) A; else if ...``, a last ``k == 9 && (...)``, and a block of
    ``if (k == 0) return A;`` statements whose last statement continues it. Statements
    folded into a test (``(x = 1, k == 0)``) run before it and are not its key.
    The code for any other key is None where the chain ends in a test.

    Raises:
        FactNotFound: If the chain is not a run of equality tests on whole
            numbers.
    """
    subjects: list[Canon] = []
    arms: list[tuple[list[str], Canon]] = []
    node: Canon | None = chain
    while node is not None:
        if node.kind == "block" and len(node.children) == 1 and arms:
            node = node.children[0]
            continue
        if node.kind == "return" and len(node.children) == 1 and arms:
            node = node.children[0]
            continue
        if node.kind == "block" and len(node.children) > 1:
            # A run of ``if (k == n) return ...;`` statements, the last statement
            # the rest of the chain.
            run = node.children
            for one in run[:-1]:
                if one.kind != "if" or _else(one) is not None:
                    break
                found = _tested(_last(one.children[0]), subjects, bool(arms))
                if found is None:
                    break
                arms.append((found, one.children[1]))
            else:
                node = run[-1]
                continue
            if not arms:
                raise FactNotFound(f"`{text(node)[:80]}` tests nothing against a whole number")
            break
        parts = _arm(node)
        if parts is None:
            break
        test, arm, rest = parts
        found = _tested(test, subjects, bool(arms))
        if found is None:
            if not arms:
                raise FactNotFound(f"`{text(test)[:80]}` is not a test of a term against whole numbers")
            break
        arms.append((found, arm))
        node = rest
    if not arms:
        raise FactNotFound(f"`{text(chain)[:80]}` tests nothing against a whole number")
    return tuple(subjects), arms, node


def _arm(node: Canon) -> tuple[Canon, Canon, Canon | None] | None:
    """A chain link's test, the code it gives, and the rest of the chain."""
    if node.kind == "ternary" and len(node.children) == 3:
        test, arm, rest = node.children
        return _last(test), arm, rest
    if node.kind == "if" and len(node.children) in {2, 3}:
        test, arm = node.children[:2]
        return _last(test), arm, _else(node)
    if node.kind == "binary" and node.label == "&&" and len(node.children) == 2:
        return _last(node.children[0]), node.children[1], None
    return None


def _else(node: Canon) -> Canon | None:
    """An ``if``'s else, None where it has none."""
    rest = node.children[2] if len(node.children) == 3 else None
    return None if rest is None or rest.kind == "empty" else rest


def _last(test: Canon) -> Canon:
    """A test's value: the last of a sequence, the rest run before it."""
    return test.children[-1] if test.kind == "seq" and test.children else test


def is_keyed_test(test: Canon) -> bool:
    """Whether ``test`` is a key test: terms against whole numbers."""
    return _tested(_last(test), [], False) is not None


def read_keyed(chain: Canon) -> tuple[tuple[str, ...], dict[str, Json], Json]:
    """The terms a chain tests, the value by key, and the value for any other.

    Raises:
        FactNotFound: If the chain is not a run of equality tests on whole
            numbers giving numbers or strings.
    """
    subjects, arms, otherwise = keyed_arms(chain)
    keys: dict[str, Json] = {}
    for found, arm in arms:
        value = _value(arm)
        for key in found:
            if key in keys:
                raise FactNotFound(f"the chain tests {key} twice")
            keys[key] = value
    return tuple(text(one) for one in subjects), keys, _value(otherwise)


def _value(node: Canon) -> Json:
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


__all__ = ["is_keyed_test", "keyed_arms", "keyed_branches", "read_keyed"]
