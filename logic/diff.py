"""Compare two versions' deciphered logic.

The rules the game runs on -- ``ArbitraryCode.CrystalSpawn`` and its 996 siblings
-- are where balance changes actually live. A patch note saying "crystal spawn
rate adjusted" is a sentence; the rewritten branch is the number.

Comparison is on the *rewritten* form, not the raw bytes. That is the whole
reason the rewriter exists: two builds of the same rule minify differently but
rewrite identically, so a rename by the compiler is invisible here and a real
change is not.

Deciphering needs the bundle, and old bundles cannot be fetched again -- so
``logic --markdown`` writes ``_rules.json`` beside the pages, and that is what
gets compared. Run it once per version and the comparison stays available
afterwards.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from difflib import SequenceMatcher, unified_diff
from pathlib import Path

from logic.report import Decipherer

#: Written beside the markdown pages, and the only thing the diff needs.
RULES_FILE = "_rules.json"

#: A name the compiler invented. These are reshuffled on every build -- the same
#: temporary is `A` in one and `R` in the next -- so comparing them reports half
#: the rules as changed and hides the few that are. Masked for the comparison
#: only; the bodies shown in the diff keep whatever the build called them.
MINIFIED = re.compile(r"\b[A-Za-z_]{1,2}\d*\b")


def normalise(body: str) -> str:
    """The form two versions of a rule are compared in.

    Both the notation (`9 > i` versus `i < 9`, `&&` versus `and`) and the
    compiler-invented names are canonicalised, so a rule that was only reworded
    between builds compares equal. See :func:`_canonical` for why this matters and
    what it can and cannot reach.
    """
    return MINIFIED.sub("~", _canonical(body))


def unbracketed(body: str) -> str:
    """:func:`normalise`, and with brackets dropped as well.

    Two builds bracket the same expression differently -- `(3 * x) / 100` in one
    and `3 * x / 100` in the next -- without the value changing. Comparing 1.18
    to 1.19 reports 421 rules as changed with brackets counted and 13 without, so
    the brackets are almost all of the noise.

    They are not *all* noise, though: `(a + b) * c` and `a + b * c` differ only in
    brackets and are different sums. So a rule that differs only this way is put
    in its own bucket rather than being called unchanged.
    """
    return normalise(body).replace("(", "").replace(")", "")


# -- notation canonicalisation -----------------------------------------------
#
# The rewriter simplifies its output -- it flips `9 > i` to `i < 9`, writes `and`
# for `&&`, turns `-1 != x.indexOf(y)` into `y in x`. That reformatting touched
# 254 of the 997 rules in 1.19. A version captured before the reformat and one
# after would otherwise report all 254 as changed, which is the exact "510 of 994
# changed, 13 really did" failure this project has been bitten by. So the diff
# canonicalises the *notation* on both sides before comparing (decision 40): the
# literal always lands on the right of a comparison, `&&`/`||` become words, and
# `indexOf` becomes membership. Whichever way a build happened to write it, the two
# reduce to one form.
#
# This reaches every single-line rule. It does *not* reach the multi-statement
# rules, whose reformatting is structural (a loop rewritten as a range, an alias
# folded away) and needs the parse tree the rewriter had -- which an archived text
# no longer carries. Those converge only once both sides are captured by the
# current pipeline, which every future capture is. Measured on 1.19: of 514
# reformatted rules, 254 converge here and 260 are structural.

_CTOKEN = re.compile(
    r'"[^"]*"'                 # a quoted string
    r"|[A-Za-z_]\w*"           # a bare identifier (dots stay their own token)
    r"|\d+(?:\.\d+)?"          # a number
    r"|<=|>=|==|!=|&&|\|\||\+\+|--"  # two-character operators
    r"|\S"                     # anything else, one character
)

_FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!="}
_COMPARISONS = frozenset(_FLIP)
_WORDS = frozenset(
    {"and", "or", "not", "in", "then", "else", "if", "return", "while"}
)
#: Where a comparison's right operand ends -- the lower-precedence boundaries.
_BOUNDARY = frozenset({"and", "or", ",", "?", ":", ")", "]", "then", "else"})
#: A `-` is a sign on the following number, not a subtraction, after one of these.
#: Arithmetic operators are included: in `a * -1` the `-` signs the `1`.
_UNARY_AFTER = _COMPARISONS | {
    "(", "[", ",", "=", "return", "then", "else", "if", "while", "?", ":",
    "and", "or", "not", "+", "-", "*", "/", "%", "<", ">",
}

#: Where a literal is the *whole* left operand of a comparison, so moving it is a
#: real yoda flip. Deliberately excludes the arithmetic operators: a literal after
#: `%` or `+` (as in `x % 2 == 1`) belongs to that sum, and flipping it would turn
#: `x % 2 == 1` into the different claim `x % 1 == 2`.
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


def _flip_comparisons(tokens: list[str]) -> list[str]:
    """Move a literal to the right of its comparison, wherever it sits.

    `9 > i` and `i < 9` both become `i < 9`. Only a literal that is the *whole*
    left operand is moved -- a number inside `a + 9 > i` belongs to the sum, so it
    is left alone.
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


#: One token of a formula: a quoted string, a name, a number, or a symbol.
TOKEN = re.compile(
    r'"[^"]*"'          # a quoted string
    r'|[A-Za-z_][A-Za-z0-9_.]*'   # a name, dotted paths included
    r'|\d+(?:\.\d+)?'    # a number
    r'|==|!=|<=|>=|&&|\|\||\*\*'  # operators that are two characters
    r'|\S'                # anything else, one character at a time
)

#: Tokens that carry no meaning on their own. An edit made only of these is the
#: build bracketing the same sum differently.
PUNCTUATION = frozenset("()[],")


def _tokens(body: str) -> list[str]:
    return TOKEN.findall(body)


def _render(parts: list[str]) -> str:
    """Put tokens back together the way they were written."""
    out = ""
    for part in parts:
        joined = (
            not out
            or part in ")],."
            or out[-1] in "([."
            # `Companions(31)` and `Lv0[16]`, not `Companions (31)`.
            or (part in "([" and (out[-1].isalnum() or out[-1] in "_)]"))
        )
        out += part if joined else " " + part
    return _balance(out)


def _balance(text: str) -> str:
    """Close the brackets an extracted fragment left open.

    A run of changed tokens is a slice out of the middle of an expression, so it
    routinely opens brackets it does not close. Closing them makes the fragment
    readable; dropping the unmatched closers at the front does the same.
    """
    while text[:1] in (")", "]"):
        text = text[1:].lstrip()
    stack: list[str] = []
    for char in text:
        if char in "([":
            stack.append(")" if char == "(" else "]")
        elif char in ")]" and stack and stack[-1] == char:
            stack.pop()
    return text + "".join(reversed(stack))


def _meaningful(parts: list[str]) -> list[tuple[str, int]]:
    """The tokens that carry meaning, with where each sat in the original."""
    return [
        (part, index) for index, part in enumerate(parts) if part not in PUNCTUATION
    ]


def _span(
    parts: list[str], kept: list[tuple[str, int]], start: int, end: int
) -> str:
    """The original text behind a run of meaningful tokens."""
    if start >= end:
        return ""
    return _render(parts[kept[start][1] : kept[end - 1][1] + 1])


def _dedupe(edits: list[TermEdit]) -> list[TermEdit]:
    """Collapse the same edit repeated, which a two-branch rule produces twice."""
    seen: list[TermEdit] = []
    counts: dict[TermEdit, int] = {}
    for edit in edits:
        if edit not in counts:
            seen.append(edit)
            counts[edit] = 0
        counts[edit] += 1
    return [
        edit if counts[edit] == 1 else TermEdit(edit.kind, edit.before, edit.after)
        for edit in seen
    ]


@dataclass(frozen=True, slots=True)
class TermEdit:
    """One thing that actually changed inside a rule."""

    #: ``added``, ``removed`` or ``retuned``.
    kind: str
    before: str = ""
    after: str = ""

    def describe(self) -> str:
        if self.kind == "added":
            return f"added    {self.after}"
        if self.kind == "removed":
            return f"removed  {self.before}"
        return f"retuned  {self.before}  ->  {self.after}"


@dataclass(frozen=True, slots=True)
class RuleChange:
    """One rule whose body changed."""

    function: str
    rule: str
    before: str
    after: str

    @property
    def name(self) -> str:
        return f"{self.function}.{self.rule}"

    def edits(self) -> list[TermEdit]:
        """What changed, term by term, rather than line by line.

        A formula is one long line, so a line diff can only say that it moved.
        Comparing the token sequences instead says *what* moved: a term added, a
        constant retuned. Bracket-only edits are dropped -- two builds bracket
        the same sum differently, and that is not a change to report.
        """
        before, after = _tokens(self.before), _tokens(self.after)
        # Matched on the meaningful tokens only. Brackets and commas are where
        # two builds differ without anything changing, and leaving them in both
        # produces edits that are pure punctuation and splits real edits in two.
        left, right = _meaningful(before), _meaningful(after)

        found: list[TermEdit] = []
        matcher = SequenceMatcher(
            None, [tok for tok, _ in left], [tok for tok, _ in right], autojunk=False
        )
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                continue
            was = _span(before, left, i1, i2)
            now = _span(after, right, j1, j2)
            if not was and not now:
                continue
            if not was:
                found.append(TermEdit("added", after=now))
            elif not now:
                found.append(TermEdit("removed", before=was))
            else:
                found.append(TermEdit("retuned", was, now))
        return _dedupe(found)

    def unified(self, context: int = 2) -> str:
        """The change as a unified diff, ready to print."""
        return "\n".join(
            unified_diff(
                self.before.splitlines(),
                self.after.splitlines(),
                fromfile=f"{self.name} (old)",
                tofile=f"{self.name} (new)",
                lineterm="",
                n=context,
            )
        )


@dataclass
class LogicDiff:
    """What changed between two versions' rules."""

    old_version: str
    new_version: str
    added: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)
    changed: list[RuleChange] = field(default_factory=list)
    #: Rules whose text moved only in its bracketing. Almost always a build
    #: artefact, but kept apart rather than dropped because bracketing can carry
    #: a real change of meaning.
    rebracketed: list[RuleChange] = field(default_factory=list)
    unchanged: int = 0
    #: Functions that appeared or vanished wholesale, which is a bigger event
    #: than any one of their rules moving.
    added_functions: list[str] = field(default_factory=list)
    removed_functions: list[str] = field(default_factory=list)

    @property
    def needs_attention(self) -> bool:
        return bool(
            self.added
            or self.removed
            or self.changed
            or self.added_functions
            or self.removed_functions
        )

    def render(
        self,
        limit: int = 30,
        context: int = 2,
        bodies: bool = True,
        full: bool = False,
    ) -> str:
        lines = [f"Logic: {self.old_version} -> {self.new_version}", ""]

        def block(title: str, rows: list[str]) -> None:
            lines.append(f"{title} ({len(rows)})")
            if not rows:
                lines.append("    none")
            for row in rows[:limit]:
                lines.append(f"    {row}")
            if len(rows) > limit:
                lines.append(f"    ... and {len(rows) - limit} more")
            lines.append("")

        block("NEW functions", self.added_functions)
        block("REMOVED functions", self.removed_functions)
        block("NEW rules", self.added)
        block("REMOVED rules", self.removed)

        lines.append(f"CHANGED rules ({len(self.changed)})")
        if not self.changed:
            lines.append("    none")
        for change in self.changed[:limit]:
            lines.append(f"    {change.name}")
            if bodies:
                for edit in change.edits():
                    lines.append(f"        {edit.describe()}")
            if full:
                # Skip the diff's own two header lines; the name is above.
                lines.extend(
                    f"        | {line}"
                    for line in change.unified(context).splitlines()[2:]
                )
        if len(self.changed) > limit:
            lines.append(f"    ... and {len(self.changed) - limit} more")
        lines.append("")
        lines.append(f"unchanged: {self.unchanged}")
        return "\n".join(lines)


def rules_of(decipherer: Decipherer) -> dict[str, str]:
    """Every rule in one bundle, as ``function.rule -> rewritten body``."""
    rules: dict[str, str] = {}
    for name, _count in decipherer.names():
        for rule in decipherer.decipher_all(name):
            rules[f"{name}.{rule.key}"] = rule.formula
    return rules


def write_rules(rules: dict[str, str], destination: Path) -> Path:
    """Save a version's rules so it can be compared after its bundle is gone."""
    path = destination / RULES_FILE
    path.write_text(
        json.dumps(rules, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8"
    )
    return path


def load_rules(version: str, exported_root: Path) -> dict[str, str]:
    """Read one version's saved rules.

    Raises:
        FileNotFoundError: If that version's logic was never written out. The
            bundle is the only other source and old ones cannot be re-fetched,
            so this says how to produce it rather than guessing.
    """
    path = exported_root / version / "logic" / RULES_FILE
    if not path.is_file():
        raise FileNotFoundError(
            f"No saved logic for version {version}: {path}\n"
            f"Write it while that version's bundle is to hand:\n"
            f"    python -m cli logic --version {version} --markdown"
        )
    rules: dict[str, str] = json.loads(path.read_text(encoding="utf-8"))
    return rules


def diff_rules(
    old: dict[str, str],
    new: dict[str, str],
    old_version: str = "old",
    new_version: str = "new",
) -> LogicDiff:
    """Compare two rule sets."""
    result = LogicDiff(old_version=old_version, new_version=new_version)

    def functions(rules: dict[str, str]) -> set[str]:
        return {name.split(".", 1)[0] for name in rules}

    result.added_functions = sorted(functions(new) - functions(old))
    result.removed_functions = sorted(functions(old) - functions(new))

    # A rule inside a wholly new function is not news twice over.
    fresh, gone = set(result.added_functions), set(result.removed_functions)
    result.added = sorted(
        name for name in set(new) - set(old) if name.split(".", 1)[0] not in fresh
    )
    result.removed = sorted(
        name for name in set(old) - set(new) if name.split(".", 1)[0] not in gone
    )

    for name in sorted(set(old) & set(new)):
        if normalise(old[name]) == normalise(new[name]):
            result.unchanged += 1
            continue
        function, _, rule = name.partition(".")
        change = RuleChange(function, rule, old[name], new[name])
        if unbracketed(old[name]) == unbracketed(new[name]):
            result.rebracketed.append(change)
        else:
            result.changed.append(change)
    return result


def diff_logic_versions(
    old_version: str, new_version: str, exported_root: Path
) -> LogicDiff:
    """Load both versions' saved rules and compare them."""
    return diff_rules(
        load_rules(old_version, exported_root),
        load_rules(new_version, exported_root),
        old_version=old_version,
        new_version=new_version,
    )
