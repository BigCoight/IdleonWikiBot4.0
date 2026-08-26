"""The rewritten text, read back as a tree of statements.

The peephole in :mod:`logic.simplify` works on statements and their neighbours,
not on lines, so the first thing it does is read the rewriter's rendered output
back into a shallow tree: a :class:`Leaf` is one statement line and a
:class:`Block` is a header (``if …:``, ``for …:``, ``else:``) with its indented
body. Indentation is the only structure the text carries, and it is enough --
the rewriter wrote it.

Alongside the tree are the text primitives every pass needs: splitting on a
separator that sits outside all brackets, counting standalone uses of a name,
and recognising an assignment or a bare container path. All of them work on text
this project generated itself, which is what makes ordinary string tools the
right tool here rather than the parse tree (decision 46).

Split out of ``simplify.py`` so that the passes and the machinery they stand on
are separately readable; nothing about either changed in the move.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

INDENT = "    "

#: The four containers everything in the game's logic is read out of: the
#: shipped tables, the player's save, and the developer's cache. Anything else
#: at the head of a path is a temporary or an engine object.
_CONTAINER = re.compile(r"(save|cache|CustomLists|CustomMaps)\.")

#: A compiler-invented temporary: one or two letters or underscores and an
#: optional digit. The same alphabet the logic diff masks with
#: (``diff.canonical.MINIFIED``), so the two passes agree on what counts as
#: scaffolding -- the game reuses `_` as a counter and an alias, and dropping it
#: here left those un-folded.
_TEMP = re.compile(r"[A-Za-z_]{1,2}\d*")

#: Operators that, seen at bracket depth zero, mean an expression is a computation
#: rather than a bare container path. Membership and the words come from the
#: rewriter's own output.
_TOP_OPERATORS = frozenset(
    {"+", "-", "*", "/", "%", "<", ">", "<=", ">=", "==", "!=",
     "and", "or", "in", "not", "?", ":", ","}
)

_TOKEN = re.compile(
    r'"[^"]*"'                 # a quoted string
    r"|[A-Za-z_]\w*"           # a bare identifier (dots stay separate)
    r"|\d+(?:\.\d+)?"          # a number
    r"|<=|>=|==|!=|\+\+|--"    # two-character operators
    r"|\S"                     # anything else, one character
)


# -- the statement tree ------------------------------------------------------


@dataclass
class Leaf:
    """A single statement line."""

    text: str


@dataclass
class Block:
    """A header line (``if …:``, ``for …:``, ``else:``) and its indented body."""

    header: str
    body: list[Statement] = field(default_factory=list)


Statement = Leaf | Block


def _indent_of(line: str) -> int:
    return (len(line) - len(line.lstrip(" "))) // len(INDENT)


def _parse(lines: list[str], pos: int, level: int) -> tuple[list[Statement], int]:
    """Read the statements at one indentation level into a tree."""
    out: list[Statement] = []
    while pos < len(lines):
        line = lines[pos]
        if not line.strip():
            pos += 1
            continue
        if _indent_of(line) < level:
            break
        text = line.strip()
        if text.endswith(":"):
            body, pos = _parse(lines, pos + 1, level + 1)
            out.append(Block(text, body))
        else:
            out.append(Leaf(text))
            pos += 1
    return out, pos


def _render(statements: list[Statement], level: int = 0) -> list[str]:
    out: list[str] = []
    for statement in statements:
        if isinstance(statement, Leaf):
            out.append(INDENT * level + statement.text)
        else:
            out.append(INDENT * level + statement.header)
            out.extend(_render(statement.body, level + 1))
    return out


# -- token helpers over our own output ---------------------------------------


def _uses(text: str, name: str) -> int:
    """How many times ``name`` appears as a standalone identifier in ``text``.

    Not preceded by a word character or a dot, so the ``s`` in ``save`` and the
    ``x`` in ``a.x`` are not miscounted as uses of the temporary.
    """
    return len(re.findall(rf"(?<![\w.]){re.escape(name)}(?![\w])", text))


def _substitute(text: str, name: str, replacement: str) -> str:
    """Replace every standalone ``name`` with ``replacement``, spacing untouched."""
    return re.sub(rf"(?<![\w.]){re.escape(name)}(?![\w])", lambda _m: replacement, text)


def _split_top(text: str, separator: str) -> list[str]:
    """Split on ``separator`` only where it sits outside every bracket."""
    parts, depth, last = [], 0, 0
    i = 0
    while i < len(text):
        char = text[i]
        if char in "([":
            depth += 1
        elif char in ")]":
            depth -= 1
        elif depth == 0 and text.startswith(separator, i):
            parts.append(text[last:i])
            i += len(separator)
            last = i
            continue
        i += 1
    parts.append(text[last:])
    return parts


def _assignment(text: str) -> tuple[str, str] | None:
    """``(target, value)`` for a simple ``target = value``, else None.

    Splits on a top-level ``" = "``; the rewriter renders comparisons as ``==``,
    ``!=``, ``<=``, ``>=`` and augmented assignment as ``+=``, so a bare spaced
    ``=`` is only ever an assignment. A chained ``a = b = c`` yields three parts
    and is not simple.
    """
    parts = _split_top(text, " = ")
    if len(parts) != 2:
        return None
    return parts[0].strip(), parts[1].strip()


def _is_temp(name: str) -> bool:
    return bool(_TEMP.fullmatch(name))


def _has_top_operator(text: str) -> bool:
    depth = 0
    for token in _TOKEN.findall(text):
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
        elif depth == 0 and token in _TOP_OPERATORS:
            return True
    return False


def _is_container_path(text: str) -> bool:
    """Whether ``text`` is a bare read of a shipped, save or cache container.

    ``cache.DNSM`` and ``save.AnvilPA[floor(save.AnvilPAselect[s])]`` qualify;
    ``save.X + 1`` does not. Only these are aliased away, because only these are
    the same object however often they are re-read -- so substituting the path
    back in reproduces exactly what the alias stood for. An index expression sits
    inside brackets and is invariant across the alias's life, so recomputing it at
    each use gives the same answer the compiler cached.
    """
    return bool(_CONTAINER.match(text)) and not _has_top_operator(text)


def _apply_aliases(text: str, aliases: dict[str, str]) -> str:
    """Substitute every recorded alias into one line of text."""
    for name, replacement in aliases.items():
        text = _substitute(text, name, replacement)
    return text
