"""Compare two versions' deciphered logic.

The rules the game runs on -- ``ArbitraryCode.CrystalSpawn`` and its 996 siblings
-- are where balance changes actually live. A patch note saying "crystal spawn
rate adjusted" is a sentence; the rewritten branch is the number.

Comparison is on the *rewritten* form, not the raw bytes. That is the whole
reason the rewriter exists: two builds of the same rule minify differently but
rewrite identically, so a rename by the compiler is invisible here and a real
change is not. The rewritten form is read from the saved ``_rules.json``
artefact (:mod:`logic.rules`), because old bundles cannot be fetched again.

The notation canonicaliser this module compares through lives in
:mod:`diff.canonical`, and the formula tokeniser its term-level edits use lives
in :mod:`diff.tokens` -- both self-contained enough, and fiddly enough, to earn
their own module. See either for what they do and why.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from difflib import SequenceMatcher, unified_diff
from pathlib import Path

from idleonwikibot.diff import reading
from idleonwikibot.diff.canonical import invented, normalise, unbracketed
from idleonwikibot.diff.tokens import _meaningful, _span, _tokens
from idleonwikibot.logic.rules import load_rules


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


def _matched(token: str) -> str:
    """One token, as the term matcher sees it.

    The rule-level comparison masks compiler-invented names, because the same
    temporary is `pb` in one build and `qb` in the next. The term-level one did
    not, so a rule that changed for a real reason also reported every temporary
    the compiler happened to renumber -- eight such edits between 1.19 and 1.20,
    none of them anything the game did. Masking here is not a way of hiding
    them: it stops them being called edits in the first place.

    Masked for matching only. What a fragment *shows* is whatever the build
    wrote, because a reader checking the page against the bundle needs to find
    the name that is in it.
    """
    return "~" if invented(token) else token


@dataclass(frozen=True, slots=True)
class FunctionChange:
    """A logic function that appeared or vanished wholesale, and how big it is.

    The size is the point. A patch that added `RoyalG` added 73 rules, and the
    report said `NEW functions (1)` and `NEW rules (10)` -- true, and it reads as
    "this patch added ten rules". Grouping the 63 under their function is right,
    because listing them would bury the ten that appeared in code that already
    existed; not saying how many there are is what stops the arithmetic closing.
    """

    name: str
    rules: int
    #: The rule names, so the function's own page can list what it brought or
    #: took away. The count stays a field of its own because it is what the
    #: summary line needs and what makes the arithmetic close.
    names: tuple[str, ...] = ()

    def describe(self) -> str:
        return f"{self.name}  ({self.rules} rules)"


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

    @property
    def maths(self) -> str:
        """The fragment itself, spaced the way the game's own text is written."""
        if self.kind == "retuned":
            return f"{reading.tidy(self.before)}  ->  {reading.tidy(self.after)}"
        return reading.tidy(self.after or self.before)

    def read(self) -> str | None:
        """What this edit did, in a sentence, or None if it has no settled one.

        None is a result, not a failure: the caller prints the fragment as it
        stands and counts it. A rule restructured wholesale comes out of the
        term matcher as a run of broken slices, and there is no honest sentence
        for half of an expression.
        """
        if self.kind == "retuned":
            return reading.retuned(self.before, self.after)
        return reading.read(self.after or self.before)

    def lines(self) -> list[str]:
        """This edit as it is printed: the reading, then the maths under it.

        The maths is printed either way. A reading is a way into the fragment
        and not a replacement for it -- a reader checking the page against the
        bundle needs the expression, and the maintainer asked for it to stay.
        """
        sentence = self.read()
        if sentence is None:
            return [f"{self.kind.title():8} {self.maths}"]
        return [f"{self.kind.title():8} {sentence}", f"           {self.maths}"]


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
            None,
            [_matched(tok) for tok, _ in left],
            [_matched(tok) for tok, _ in right],
            autojunk=False,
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
    #: than any one of their rules moving. Each carries its rule count, so the
    #: total a patch moved can be added up from what is printed.
    added_functions: list[FunctionChange] = field(default_factory=list)
    removed_functions: list[FunctionChange] = field(default_factory=list)

    @property
    def needs_attention(self) -> bool:
        """True when any rule or function appeared, vanished or changed.

        Bracket-only differences are deliberately not here: they are reported in
        their own bucket, because ``(a+b)*c`` and ``a+b*c`` are different sums
        but a rewrapped line is not a changed rule.
        """
        return bool(
            self.added
            or self.removed
            or self.changed
            or self.added_functions
            or self.removed_functions
        )

    def readings(self) -> tuple[int, int]:
        """How many of the term changes have a settled reading, and how many not.

        Reported beside the count of changed rules, because the second number is
        the honest half of the first: a fragment with no reading is one this
        cannot say anything about, and silence there would leave no way to tell a
        finished pass from one the next patch has outgrown. Same reasoning as
        decision 41, applied to the diff rather than to the rewriter.
        """
        read = raw = 0
        for change in self.changed:
            for edit in change.edits():
                if edit.read() is None:
                    raw += 1
                else:
                    read += 1
        return read, raw

    def render(
        self,
        limit: int = 30,
        context: int = 2,
        bodies: bool = True,
        full: bool = False,
    ) -> str:
        lines = [f"Logic: {self.old_version} -> {self.new_version}", ""]

        def block(title: str, rows: list[str], note: str = "") -> None:
            lines.append(f"{title} ({len(rows)}){note}")
            if not rows:
                lines.append("    none")
            for row in rows[:limit]:
                lines.append(f"    {row}")
            if len(rows) > limit:
                lines.append(f"    ... and {len(rows) - limit} more")
            lines.append("")

        # The qualifier is only worth its line when a new function is on the
        # page to be confused with; without one there is no arithmetic to close.
        in_old = "  -- in functions that already existed" if self.added_functions else ""
        in_new = "  -- in functions that still exist" if self.removed_functions else ""

        block("NEW functions", [f.describe() for f in self.added_functions])
        block("REMOVED functions", [f.describe() for f in self.removed_functions])
        block("NEW rules", self.added, in_old)
        block("REMOVED rules", self.removed, in_new)

        read, raw = self.readings()
        note = ""
        if bodies and read + raw:
            note = f"  -- {read} of {read + raw} changes read as prose"
        lines.append(f"CHANGED rules ({len(self.changed)}){note}")
        if not self.changed:
            lines.append("    none")
        for change in self.changed[:limit]:
            lines.append(f"    {change.name}")
            if bodies:
                for edit in change.edits():
                    lines.extend(f"        {line}" for line in edit.lines())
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

    def sized(names: set[str], rules: dict[str, str]) -> list[FunctionChange]:
        counts = Counter(name.split(".", 1)[0] for name in rules)
        held = {
            function: tuple(
                sorted(one for one in rules if one.split(".", 1)[0] == function)
            )
            for function in names
        }
        return [
            FunctionChange(name, counts[name], held[name]) for name in sorted(names)
        ]

    fresh = functions(new) - functions(old)
    gone = functions(old) - functions(new)
    result.added_functions = sized(fresh, new)
    result.removed_functions = sized(gone, old)

    # A rule inside a wholly new function is not news twice over.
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
    """Load both versions' saved rules and compare them.

    Only the formula is compared -- Uses/Reads/Inputs are Task 07's rule
    browser's concern, not this notation/structural diff's.
    """
    old = {name: r.formula for name, r in load_rules(old_version, exported_root).items()}
    new = {name: r.formula for name, r in load_rules(new_version, exported_root).items()}
    return diff_rules(old, new, old_version=old_version, new_version=new_version)
