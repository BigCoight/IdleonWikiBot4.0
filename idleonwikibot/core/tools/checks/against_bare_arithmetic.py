"""Does the page do the same arithmetic the bundle's bytes do?

The third of the three questions. :mod:`core.tools.checks.against_bare` asks whether
anything the game *names* is missing, :mod:`core.tools.checks.against_bare_numbers` whether
any constant is; a `*` rendered as a `+` keeps every call, every read, every
string and every number the branch had, so both of those pass and the page is
still wrong.

Every binary arithmetic operator is counted off the parse tree of a branch and
against the same count taken off that branch's rendered text. Counted, not
merely looked for: one `+` in the wrong place is the whole defect.

What both sides have to agree to ignore
---------------------------------------

**Text being built.** ``"Trophy" + round(x)`` is a string being joined, not a
sum, and the page writes it with the same ``+`` the bundle does. Skipped on
both sides or every rule that builds a chat message comes back unbalanced --
that was 83 spare ``+`` across the corpus when only one side skipped them.

**A span note.** ``# walks save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]`` is
a comment about the loop.

**An inclusive bound.** ``range(N + 1)`` is how the range idiom writes
``i <= N``, and that ``+ 1`` is the renderer's rather than the game's.

**An annotation's prose.** ``EtcBonus("3" = % MONEY)`` carries the game's own
text, and its punctuation is not arithmetic.

What is left, and why
---------------------

13 rules of 1,070 differ, and every one was traced to a decision this project
had already taken. The kinds overlap -- a rule can be in two -- so these do not
sum to 13:

* the **augmented shorthand** (7 rules). ``X[e] = X[e] + Y`` is written
  ``X[e] += Y``, so the subscript is spelled once instead of twice.
  ``Minehead.Button_Bonuses`` indexes on
  ``round(floor(s / 5) - 9 * floor(floor(s / 5) / 9))`` and that is the whole
  of its shortfall: three ``/``, one ``-``, one ``*``.
* **text built where no literal sits beside the operator** (5 rules).
  ``CauldronStats.isBubbleSuperr`` joins ``Number2Letter[t] + (round(i) + ",")``
  -- a string, but the ``"`` is one bracket away from the outer ``+``, so the
  page-side rule above does not see it where the tree-side rule does.
* the **identity fold** ``x / 1`` (4 rules), which goes the way ``x * 1`` does.
* a **hoisted read** (2 rules). ``PetStuff.Trekking`` spells one long subscript
  three times in the bundle and once on the page, so the arithmetic inside it
  is counted three times against one.
* a value **substituted from outside the branch** (1 rule). ``Ninja.door``
  tests an input whose definition is not in this branch's body, and the page
  shows what it really is.

A rule appearing here for any other reason is a candidate defect.
"""

from __future__ import annotations

import collections
import re

from tree_sitter import Node

from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.report import Decipherer

ARITHMETIC = frozenset({"+", "-", "*", "/", "%"})

#: The renderer's own spacing: a space either side of a binary operator, and a
#: unary sign glued to its number, so ``a - 1`` is a subtraction and ``-1`` is
#: a literal.
_OPERATOR = re.compile(r" ([+\-*/%])=? ")

#: `range(N + 1)`, whose `+ 1` belongs to the range idiom.
_RANGE = re.compile(r"range\((?=[^()]*\+ 1\))")

#: An annotation's argument, keeping the number and dropping the prose.
_LABEL = re.compile(r"(?<=[\[(])\s*(-?\d+(?:\.\d+)?|\"[^\"]*\")\s*=\s*[^,)\]]*")


def walk(node: Node):  # type: ignore[no-untyped-def]
    yield node
    for child in node.children:
        yield from walk(child)


def joining_text(node: Node, source: bytes) -> bool:
    """Whether this ``+`` is building a string rather than adding numbers."""
    if node.type in ("string", "template_string"):
        return True
    if node.type == "parenthesized_expression" and node.named_children:
        return joining_text(node.named_children[0], source)
    if node.type != "binary_expression":
        return False
    operator = node.child_by_field_name("operator")
    if operator is None or source[operator.start_byte : operator.end_byte] != b"+":
        return False
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    return bool(
        (left is not None and joining_text(left, source))
        or (right is not None and joining_text(right, source))
    )


def wanted(body: Node, source: bytes) -> collections.Counter[str]:
    """Every binary arithmetic operator one branch really has."""
    found: collections.Counter[str] = collections.Counter()
    for node in walk(body):
        if node.type not in ("binary_expression", "augmented_assignment_expression"):
            continue
        operator = node.child_by_field_name("operator")
        if operator is None:
            continue
        text = source[operator.start_byte : operator.end_byte].decode("utf-8", "replace")
        if len(text) == 2 and text.endswith("="):
            text = text[0]
        if text not in ARITHMETIC or (text == "+" and joining_text(node, source)):
            continue
        found[text] += 1
    return found


def shown(rendered: str) -> collections.Counter[str]:
    """Every binary arithmetic operator the page writes."""
    lines = [line.split(" # ", 1)[0] for line in rendered.split("\n")]
    bare = _LABEL.sub(lambda one: one.group(1), _RANGE.sub("range(", "\n".join(lines)))
    found: collections.Counter[str] = collections.Counter()
    for match in re.finditer(_OPERATOR, bare):
        if match.group(1) == "+" and _beside_a_string(bare, match.start(), match.end()):
            continue
        found[match.group(1)] += 1
    return found


def _beside_a_string(text: str, start: int, end: int) -> bool:
    """Whether either operand of this operator is a string literal."""
    return bool(
        re.search(r'"[^"]*"\s*$', text[max(0, start - 40) : start])
        or re.match(r'\s*"', text[end : end + 40])
    )


def main() -> int:
    source = load_bundle().data
    decipherer = Decipherer("1.20b", source)
    short: collections.Counter[str] = collections.Counter()
    spare: collections.Counter[str] = collections.Counter()
    differing: list[tuple[int, str, str]] = []
    checked = 0
    for function, _count in decipherer.names():
        for branch in decipherer.keys(function):
            rendered = decipherer.decipher(function, branch.key).formula
            checked += 1
            want, have = wanted(branch.body, source), shown(rendered)
            missing, gained = want - have, have - want
            if not missing and not gained:
                continue
            short.update(missing)
            spare.update(gained)
            differing.append(
                (
                    sum(missing.values()) + sum(gained.values()),
                    f"{function}.{branch.key}",
                    f"short {dict(missing) or '{}'} spare {dict(gained) or '{}'}",
                )
            )
    differing.sort(reverse=True)
    print(f"{checked} rules compared against the bundle's own bytes")
    print(f"  operators the page is short: {dict(short) or 'none'}")
    print(f"  operators the page has spare: {dict(spare) or 'none'}")
    print(f"  {len(differing)} rules differ at all")
    for _total, key, detail in differing:
        print(f"           {key}: {detail}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
