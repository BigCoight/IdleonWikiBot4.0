"""Canonicalise a rule's notation, so a reformat cannot masquerade as a change.

Own module for the same reason :mod:`logic.tokens` is: self-contained, fiddly,
and it is what keeps :mod:`diff.logic` under the package's 250-line limit.

The rewriter flips `9 > i` to `i < 9`, writes `and` for `&&`, turns
`-1 != x.indexOf(y)` into `y in x`. That touched 254 of 997 rules in 1.19;
comparing two builds raw would report all 254 as changed, the "510 of 994
changed, 13 really did" failure this project has been bitten by before. So
both sides are canonicalised first (decision 40): a comparison's literal
always lands on the right, `&&`/`||` become words, `indexOf` becomes
membership -- whichever way a build wrote it, the two reduce to one form.

Reaches every single-line rule, not the multi-statement ones -- their reformat
is structural (a loop rewritten as a range, an alias folded away) and needs the
parse tree the rewriter had, which archived text no longer carries. Of 514
reformatted rules on 1.19, 254 converge here, 260 only once both sides are
captured by the current pipeline (decision 52).
"""

from __future__ import annotations

import re

from idleonwikibot.core.logic.tokens import _render, _tokens

#: A name the compiler invented. These are reshuffled on every build -- the same
#: temporary is `A` in one and `R` in the next -- so comparing them reports half
#: the rules as changed and hides the few that are. Masked for the comparison
#: only; the bodies shown in the diff keep whatever the build called them.
#: `index`, `index2` … are masked with them. Task 33 renames a compiler letter
#: used as a loop counter, and every archived capture holds the letter; masking
#: both to one thing is what stops `for _ in` against `for index in` reading as
#: a change the game made. Decision 40, again. `temp`, the name the scratch
#: register `_` now carries, is masked with them for the same reason.
MINIFIED = re.compile(r"\b(?:[A-Za-z_]{1,2}\d*|index\d*|temp\d*)\b")

#: The words the rewritten output uses, which the shape above would otherwise
#: take for temporaries -- `if`, `in`, `or`, `is` are all two letters.
KEYWORDS = frozenset(
    {"if", "in", "is", "or", "and", "not", "then", "else", "elif", "for", "while",
     "do", "return"}
)


def invented(token: str) -> bool:
    """Whether one whole token is a name the compiler made up.

    Narrower than :data:`MINIFIED`, and deliberately so. That pattern is a
    substring match used to canonicalise a whole rule, and it swallows `Lv0`,
    `C2` and `W6`, which are the game's own names. Here a token is judged whole
    and only when it carries no digits, which covers every temporary the corpus
    actually holds -- the single letters the compiler numbers its locals with,
    and the two-letter class names `__cast` takes -- and spares the three that
    mean something.
    """
    return (
        len(token) <= 2
        and token.isidentifier()
        and not any(character.isdigit() for character in token)
        and token not in KEYWORDS
    )


def mask(token: str) -> str:
    """One token as any comparison here sees it: an invented name blanked.

    The single place a compiler temporary is masked, and deliberately so.
    Decision 150 masked them for the term matcher after the rule-level
    comparison had done it for years; the whole-rule path arrived later and did
    neither. Three maskers that could disagree is a worse bug than one path
    missing it, because a rename falling between two of them is invisible.
    """
    return "~" if invented(token) else token


def masked_line(text: str) -> str:
    """One line as a line diff should see it, with invented names blanked.

    What a line *shows* is still whatever the build wrote -- a reader checking
    the page against the bundle needs the name that is in it. This is only the
    key two lines are matched on.
    """
    return _render([mask(part) for part in _tokens(text)])


def normalise(body: str) -> str:
    """The form two versions of a rule are compared in.

    Both the notation (`9 > i` versus `i < 9`, `&&` versus `and`) and the
    compiler-invented names are canonicalised, so a rule only reworded between
    builds compares equal.
    """
    return MINIFIED.sub("~", _canonical(body))


def unbracketed(body: str) -> str:
    """:func:`normalise`, and with brackets dropped as well.

    Two builds bracket the same expression differently without the value
    changing -- comparing 1.18 to 1.19 reports 421 rules changed with brackets
    counted, 13 without. Not *all* noise though: `(a + b) * c` and `a + b * c`
    differ only in brackets and are different sums, so a rule that differs only
    this way gets its own bucket rather than being called unchanged.

    The bracket is dropped as a **token** and the line re-rendered, rather than
    deleted from the text. Deleting it welded the tokens on each side together:
    `elif (t == 1):` reduced to `elif~ == 1:` while the unbracketed spelling of
    the same branch gave `elif ~ == 1:`, so two rules differing by exactly one
    bracket were reported as a real change -- decision 40's failure, in the
    function written to prevent it. It also let `floor(x)` reduce to `floorx`,
    which a different rule could spell for real. Substituting a space instead
    fails the other way, splitting `x):` into `x :` where the bracketless side
    has `x:`. Only re-rendering gives both sides the one spelling.
    """
    return "\n".join(_unbracketed_line(line) for line in normalise(body).split("\n"))


def _unbracketed_line(line: str) -> str:
    indent = len(line) - len(line.lstrip(" "))
    kept = [token for token in _tokens(line.strip()) if token not in ("(", ")")]
    return " " * indent + _render(kept)


_CTOKEN = re.compile(
    r'"[^"]*"'                 # a quoted string
    r"|[A-Za-z_]\w*"           # a bare identifier (dots stay their own token)
    r"|\d+(?:\.\d+)?"          # a number
    r"|<=|>=|==|!=|&&|\|\||\+\+|--"  # two-character operators
    r"|\S"                     # anything else, one character
)

_FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!="}
_COMPARISONS = frozenset(_FLIP)
_WORDS = frozenset({"and", "or", "not", "in", "then", "else", "if", "return", "while"})
#: Where a comparison's right operand ends -- the lower-precedence boundaries.
_BOUNDARY = frozenset({"and", "or", ",", "?", ":", ")", "]", "then", "else"})
#: A `-` is a sign on the following number, not a subtraction, after one of
#: these. Arithmetic operators included: in `a * -1` the `-` signs the `1`.
_UNARY_AFTER = _COMPARISONS | {
    "(", "[", ",", "=", "return", "then", "else", "if", "while", "?", ":",
    "and", "or", "not", "+", "-", "*", "/", "%", "<", ">",
}

#: Where a literal is the *whole* left operand, so moving it is a real yoda
#: flip. Excludes the arithmetic operators: a literal after `%` or `+` (as in
#: `x % 2 == 1`) belongs to that sum, and flipping it would turn `x % 2 == 1`
#: into the different claim `x % 1 == 2`.
_LEFT_OK = _COMPARISONS | {
    "(", "[", ",", "=", "return", "then", "else", "if", "while", "?", ":",
    "and", "or", "not",
}


def _canonical(body: str) -> str:
    return "\n".join(_canonical_line(line) for line in body.split("\n"))


def _canonical_line(line: str) -> str:
    indent = len(line) - len(line.lstrip(" "))
    tokens = _CTOKEN.findall(line.strip())
    tokens = ["and" if t == "&&" else "or" if t == "||" else t for t in tokens]
    tokens = _fuse_signs(tokens)
    tokens = _engine_noise(tokens)
    tokens = _flip_comparisons(tokens)
    tokens = _membership(tokens)
    return " " * indent + _join(tokens)


def _fuse_signs(tokens: list[str]) -> list[str]:
    """Join a unary minus to its number, so `-1` is one literal, not `- 1`."""
    out: list[str] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        previous = out[-1] if out else None
        if (
            token == "-"
            and index + 1 < len(tokens)
            and re.fullmatch(r"\d+(?:\.\d+)?", tokens[index + 1])
            and (previous is None or previous in _UNARY_AFTER)
        ):
            out.append("-" + tokens[index + 1])
            index += 2
        else:
            out.append(token)
            index += 1
    return out


def _engine_noise(tokens: list[str]) -> list[str]:
    """Drop the Haxe cast and fold a behaviour fetch, as the rewriter now does.

    **The archive is why this is here.** Task 33 taught the rewriter that
    `js.Boot.__cast(x, Pa)` is `x` and that
    `x.behaviors.getBehavior("ActorEvents_713")` is `x.ActorEvents_713`. Every
    one of the archive's 49 captures holds the *old* spelling, so without this a
    comparison across the change reports **136 rules changed and nothing the
    game did** -- decision 40's failure exactly, which is why decision 40 says
    the diff normalises both sides rather than the reformat being staged behind
    a capture.

    Applied to text, so it reaches an archived capture that no parse tree
    survives for.
    """
    out: list[str] = []
    index = 0
    while index < len(tokens):
        if tokens[index] == "__cast" and tokens[index + 1 : index + 2] == ["("]:
            inner, stop = _first_argument(tokens, index + 1)
            if inner is not None:
                # The cast wrapper goes and its value stays, `n .` included:
                # `n . __cast ( x , Pa )` leaves just `x`.
                while out and out[-1] in (".", "n"):
                    out.pop()
                out.extend(_engine_noise(inner))
                index = stop
                continue
        if (
            tokens[index : index + 2] == [".", "getBehavior"]
            and tokens[index + 2 : index + 3] == ["("]
        ):
            inner, stop = _first_argument(tokens, index + 2)
            if inner is not None and len(inner) == 1 and inner[0].startswith('"'):
                if out[-2:] == [".", "behaviors"]:
                    del out[-2:]
                out.extend([".", inner[0].strip('"')])
                index = stop
                continue
        out.append(tokens[index])
        index += 1
    return out


def _first_argument(
    tokens: list[str], opener: int
) -> tuple[list[str] | None, int]:
    """The tokens of the first argument of the call opening at ``opener``.

    Returns them and the index just past the closing bracket, or ``(None, 0)``
    if the brackets do not close -- an archived rule can be a fragment.
    """
    depth = 0
    first: list[str] = []
    index = opener
    while index < len(tokens):
        token = tokens[index]
        if token in "([":
            depth += 1
            if depth == 1:
                index += 1
                continue
        elif token in ")]":
            depth -= 1
            if depth == 0:
                return first, index + 1
        elif token == "," and depth == 1:
            # Everything after the first argument is the cast's type or the
            # behaviour's spare arguments, and neither is shown.
            depth_after = depth
            while index < len(tokens):
                if tokens[index] in "([":
                    depth_after += 1
                elif tokens[index] in ")]":
                    depth_after -= 1
                    if depth_after == 0:
                        return first, index + 1
                index += 1
            return None, 0
        if depth >= 1:
            first.append(token)
        index += 1
    return None, 0


def _flip_comparisons(tokens: list[str]) -> list[str]:
    """Move a literal to the right of its comparison, wherever it sits.

    `9 > i` and `i < 9` both become `i < 9`. Only a literal that is the *whole*
    left operand is moved -- a number inside `a + 9 > i` belongs to the sum.
    """
    out: list[str] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        previous = out[-1] if out else None
        is_literal = re.fullmatch(r"-?\d+(?:\.\d+)?", token) is not None
        if (
            is_literal
            and index + 1 < len(tokens)
            and tokens[index + 1] in _COMPARISONS
            and (previous is None or previous in _LEFT_OK)
        ):
            operator = tokens[index + 1]
            right, stop = _right_operand(tokens, index + 2)
            if right:
                out.extend(right)
                out.append(_FLIP[operator])
                out.append(token)
                index = stop
                continue
        out.append(token)
        index += 1
    return out


def _right_operand(tokens: list[str], start: int) -> tuple[list[str], int]:
    """The tokens of a comparison's right operand, and where it ends."""
    depth = 0
    operand: list[str] = []
    index = start
    while index < len(tokens):
        token = tokens[index]
        if depth == 0 and token in _BOUNDARY:
            break
        if token in "([":
            depth += 1
        elif token in ")]":
            if depth == 0:
                break
            depth -= 1
        operand.append(token)
        index += 1
    return operand, index


def _membership(tokens: list[str]) -> list[str]:
    """`OBJ.indexOf(ARG) != -1` becomes `ARG in OBJ` (and `== -1`, `not in`)."""
    for i, token in enumerate(tokens):
        if token != "indexOf" or i == 0 or tokens[i - 1] != ".":
            continue
        if i + 1 >= len(tokens) or tokens[i + 1] != "(":
            continue
        depth, j = 0, i + 1
        while j < len(tokens):
            if tokens[j] == "(":
                depth += 1
            elif tokens[j] == ")":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        if j + 2 >= len(tokens) or tokens[j + 1] not in ("!=", "==") or tokens[j + 2] != "-1":
            continue
        start = _primary_start(tokens, i - 2)
        obj = tokens[start : i - 1]
        arg = tokens[i + 2 : j]
        verb = ["in"] if tokens[j + 1] == "!=" else ["not", "in"]
        return _membership(tokens[:start] + arg + verb + obj + tokens[j + 3 :])
    return tokens


def _primary_start(tokens: list[str], end: int) -> int:
    """Index where the primary expression ending at ``end`` begins.

    Walks back over path tokens and whole balanced groups, so both
    ``c.getCurrentSceneName()`` and ``("" + save.Gaming[12])`` come back entire --
    but not across a keyword, so ``if (x).indexOf`` keeps the `if` out of it.
    """
    j = end
    while j >= 0:
        token = tokens[j]
        if token in ")]":
            depth = 0
            while j >= 0:
                if tokens[j] in ")]":
                    depth += 1
                elif tokens[j] in "([":
                    depth -= 1
                    if depth == 0:
                        break
                j -= 1
            j -= 1
        elif token not in _WORDS and (
            token == "." or re.fullmatch(r"[A-Za-z_]\w*|\d+(?:\.\d+)?", token)
        ):
            j -= 1
        else:
            break
    return j + 1


def _join(tokens: list[str]) -> str:
    """Reassemble tokens with canonical spacing.

    Only used for comparison, never shown, so the spacing need not match any
    original -- it only has to be the same for two inputs that mean the same.
    """
    out = ""
    previous = ""
    for token in tokens:
        glued = (
            not out
            or token in ").],:"
            or out[-1] in "([."
            or token == "."
            or out[-1] == "."
            or (
                token in "(["
                and previous not in _WORDS
                and (out[-1].isalnum() or out[-1] in "_)]\"'")
            )
        )
        out += token if glued else " " + token
        previous = token
    return out
