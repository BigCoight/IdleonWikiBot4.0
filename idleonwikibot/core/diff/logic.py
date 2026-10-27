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
in :mod:`logic.tokens` -- both self-contained enough, and fiddly enough, to earn
their own module. See either for what they do and why.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field, replace
from difflib import SequenceMatcher, unified_diff
from pathlib import Path

from idleonwikibot.core.diff import reading
from idleonwikibot.core.diff.canonical import mask, normalise, unbracketed
from idleonwikibot.core.diff.structure.edits import edits as structure_edits
from idleonwikibot.core.diff.structure.terms import Context
from idleonwikibot.core.diff.whole import (
    MarkedRow,
    changes,
    flatten,
    marked,
    plain,
    runs,
)
from idleonwikibot.core.logic.rules import load_rules
from idleonwikibot.core.logic.tokens import (
    PUNCTUATION,
    _meaningful,
    _span,
    _tokens,
    balanced,
)


def said(reading: str, places: int) -> str:
    """One reading with its place count, spelled the one way every renderer uses.

    **"in 9 places", never "9 times".** The number counts positions in the rule,
    and the rule printed under the bullet shows every one of them; *times* reads
    as a count of things the game did, which is what makes `BoatUpgCostQty` say
    nine when the game changed three cost branches.

    Assembled in one place because a count is content. Three renderers each
    appending their own wording is how they come to disagree, and the terminal
    was about to say `9 times` under a page saying `in 9 places`.
    """
    return reading if places < 2 else f"{reading}, in {places} places"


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
        edit if counts[edit] == 1 else replace(edit, repeats=counts[edit])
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

    One line, because :func:`diff.canonical.mask` is where the masking lives and
    all three comparison paths reach it: two maskers that disagree hide a rename
    between them.
    """
    return mask(token)


#: A run made only of brackets and commas. Two builds bracket one sum
#: differently, so a run of nothing else is the build talking, not the game.
_JUNK = "".join(PUNCTUATION) + " "


def _runs(before: str, after: str, punctuation: bool = False) -> list[tuple[str, str]]:
    """Where two pieces of a rule differ, as the text on each side of each run.

    Matched on the meaningful tokens only by default. Brackets and commas are
    where two builds differ without anything changing, and leaving them in
    produces edits that are pure punctuation and splits real edits in two.

    ``punctuation`` is the retry, and it exists for one shape. Dropping the
    punctuation lets ``difflib`` join two insertions that have nothing but a
    ``)`` between them: ``+ CompLV2(153)`` and ``* (1 + 0.15 * CompLV2(54))``
    come back as the single unbalanced run ``+ CompLV2(153)) * (1 + 0.15 *
    CompLV2(54)``. Kept, the two close their own brackets. It is a retry rather
    than the rule because over a whole rule it is the punctuation edits that
    dominate.
    """
    was, now = _tokens(before), _tokens(after)
    if punctuation:
        left = [(token, index) for index, token in enumerate(was)]
        right = [(token, index) for index, token in enumerate(now)]
    else:
        left, right = _meaningful(was), _meaningful(now)
    matcher = SequenceMatcher(
        None,
        [_matched(token) for token, _ in left],
        [_matched(token) for token, _ in right],
        autojunk=False,
    )
    found = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        pair = (_span(was, left, i1, i2), _span(now, right, j1, j2))
        if not pair[0].strip(_JUNK) and not pair[1].strip(_JUNK):
            continue
        found.append(pair)
    return found


def _line_edits(before: str, after: str) -> list[TermEdit]:
    """What changed between two lines that are nearly the same line.

    The token matcher again, over one pair rather than over the rule. That is
    the whole of Part E: the same matcher that cuts through the middle of a
    ternary lands cleanly here, because within one line the compiler has not
    repeated the product and ``difflib`` has one place to put the run.
    """
    runs = _runs(before, after)
    if not all(balanced(was) and balanced(now) for was, now in runs):
        wider = _runs(before, after, punctuation=True)
        if all(balanced(was) and balanced(now) for was, now in wider):
            runs = wider
    found: list[TermEdit] = []
    for was, now in runs:
        if not was:
            found += _split("added", now)
        elif not now:
            found += _split("removed", was)
        else:
            found.append(TermEdit("retuned", was, now))
    return found


#: Why a rule is shown whole rather than term by term. Said out loud wherever
#: it happens: silence here is what let `* (1 +)` be printed in bold as though
#: it were a finding.
NOT_ISOLATED = "the change could not be isolated to a term, so the rule is shown whole"


@dataclass
class Tally:
    """Where a patch's term changes ended up, so the counts can be added up."""

    #: Changes that came out as a sentence.
    read: int = 0
    #: Changes printed as the fragment they are, having no settled reading.
    raw: int = 0
    #: Changes inside a rule shown whole, so not printed as term lines at all.
    whole: int = 0

    @property
    def total(self) -> int:
        return self.read + self.raw + self.whole

    def describe(self) -> str:
        said = f"{self.read} of {self.total} changes read as prose"
        if self.whole:
            said += f", {self.whole} in rules shown whole"
        return said


def _split(kind: str, fragment: str) -> list[TermEdit]:
    """One run of changed tokens as one edit per mathematical object.

    A fragment that does not parse, or that parses into a single term, comes
    back as the one edit it already was. A fragment whose brackets do not close
    is not a term at all and is left whole: it is about to make its rule show
    itself entire, and slicing it further would only make more nonsense.
    """
    pieces = reading.terms(fragment) if balanced(fragment) else None
    if not pieces:
        return [TermEdit(kind, before=fragment) if kind == "removed"
                else TermEdit(kind, after=fragment)]
    return [
        TermEdit(kind, before=piece) if kind == "removed" else TermEdit(kind, after=piece)
        for piece in pieces
    ]


def _paired(edits: list[TermEdit]) -> list[TermEdit]:
    """An add and a remove of the same term, reported as the one move it is.

    `CardBonus 14` was reported added and removed in the same rule between 1.19
    and 1.20, and it was neither: it left its own multiplier and joined the
    crystal-spawn pool. Read as two findings the two contradict, and a reader
    takes "Removed" as *this card no longer helps crystal spawn*, which is
    false.

    Same term means naming exactly the same game calls -- see
    :func:`reading.named`. The move takes the removed edit's position, because
    that is where a reader following the old rule expects to find it.
    """
    calls = {
        index: reading.named(edit.before if edit.kind == "removed" else edit.after)
        for index, edit in enumerate(edits)
        if edit.kind in ("added", "removed")
    }
    taken: set[int] = set()
    moves: dict[int, TermEdit] = {}
    for gone, edit in enumerate(edits):
        if edit.kind != "removed" or calls.get(gone) is None:
            continue
        for fresh, other in enumerate(edits):
            if other.kind != "added" or fresh in taken:
                continue
            if calls.get(fresh) != calls[gone]:
                continue
            moves[gone] = TermEdit("moved", edit.before, other.after)
            taken.add(fresh)
            taken.add(gone)
            break
    return [
        moves.get(index, edit)
        for index, edit in enumerate(edits)
        if index not in taken or index in moves
    ]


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

    #: ``added``, ``removed``, ``retuned`` or ``moved``.
    kind: str
    before: str = ""
    after: str = ""
    #: How many places in the rule this same edit was found in. A conditional
    #: bonus is written into both arms of a ternary, so the compiler produces
    #: it twice and the two are one event.
    repeats: int = 1
    #: The reading, where the structural route worked it out from the edit's
    #: place in the rule (a branch, a gate, a factor) rather than from the
    #: fragment alone. Empty for the token route's edits.
    told: str = ""

    @property
    def isolated(self) -> bool:
        """Whether both sides of this edit are whole terms.

        A run of changed tokens can be a slice through the middle of an
        expression, and a fragment whose brackets do not close is not a term --
        see :func:`tokens.balanced`.

        **Bracket balance is not enough once the fragment holds a keyword.**
        `if Spelunk("ShopUpgBonus", 51, 0) >= 1 then 1000000000000000000000
        else` closes every bracket it opens and is plainly half a statement.
        Measured over the archive's 48 adjacent pairs: 70 balanced fragments
        hold one of the rewriter's own words, and **52 of them are a slice
        through a branch** -- so a fragment holding a word is a term only when
        it parses as a whole conditional clause (:func:`reading.parse`).
        """
        return all(
            balanced(side)
            and not reading.bare_arithmetic(side)
            and (not reading.holds_word(side) or reading.parse(side) is not None)
            for side in (self.before, self.after)
            if side
        )

    @property
    def times(self) -> str:
        """How this edit's own repeat count would read. **Nothing prints it.**

        `repeats` is the term matcher's count and the pages print
        :func:`said`'s, which is counted off the marked rule a reader can check
        it against. The two agree wherever the marking has a run that is this
        fragment, and ``tests/test_diffs.py`` holds them to it -- which is why
        this is kept rather than deleted: a second opinion nobody prints is
        exactly what a cross-check is.
        """
        if self.repeats < 2:
            return ""
        return ", twice" if self.repeats == 2 else f", {self.repeats} times"

    def describe(self) -> str:
        if self.kind == "added":
            return f"added    {self.after}"
        if self.kind == "removed":
            return f"removed  {self.before}"
        if self.kind == "moved":
            return f"moved    {self.before}  ->  {self.after}"
        return f"retuned  {self.before}  ->  {self.after}"

    @property
    def maths(self) -> str:
        """The fragment itself, spaced the way the game's own text is written."""
        if self.kind in ("retuned", "moved"):
            return f"{reading.tidy(self.before)}  ->  {reading.tidy(self.after)}"
        return reading.tidy(self.after or self.before)

    def read(self) -> str | None:
        """What this edit did, in a sentence, or None if it has no settled one.

        None is a result, not a failure: the caller prints the fragment as it
        stands and counts it. A rule restructured wholesale comes out of the
        term matcher as a run of broken slices, and there is no honest sentence
        for half of an expression.
        """
        if self.told:
            return self.told
        if self.kind == "retuned":
            said = reading.retuned(self.before, self.after)
        elif self.kind == "moved":
            said = reading.moved(self.before, self.after)
        else:
            said = reading.read(self.after or self.before)
        # No count here. A fragment does not know its neighbours; the rule
        # printed under the bullet does. The number is counted off the marking
        # in `changelog._rule_line`, so it and the marks a reader counts are one
        # computation.
        return said

    @property
    def beneath(self) -> tuple[str, ...]:
        """Lines that go under the reading, one read of the game each.

        Filled for a conditional clause, which is a branch rather than a term
        and has no one-line maths to print. Empty for everything else.
        """
        return reading.beneath(self.after or self.before)

    def lines(self, places: int = 0) -> list[str]:
        """This edit as it is printed: the reading, then the maths under it.

        The maths is printed either way. A reading is a way into the fragment
        and not a replacement for it: a reader checking the page against the
        bundle needs the expression.

        Args:
            places: How many places in the rule this fragment sits in, counted
                off the marking by :meth:`RuleChange.occurrences`. Passed in
                rather than read off ``repeats`` so that this and a changelog
                page cannot print two different numbers for one edit.
        """
        sentence = self.read()
        if sentence is None:
            return [f"{self.kind.title():8} {self.maths}"]
        sentence = said(sentence, places)
        under = self.beneath
        if under:
            return [f"{self.kind.title():8} {sentence}"] + [
                f"             {line}" for line in under
            ]
        return [f"{self.kind.title():8} {sentence}", f"           {self.maths}"]


@dataclass(frozen=True, slots=True)
class RuleChange:
    """One rule whose body changed."""

    function: str
    rule: str
    before: str
    after: str
    #: The rest of the patch, which a reading needs: the new build's rules
    #: (whether a call is a switch) and which of them are new.
    context: Context | None = field(default=None, compare=False, repr=False)

    @property
    def name(self) -> str:
        return f"{self.function}.{self.rule}"

    def edits(self) -> list[TermEdit]:
        """What changed, term by term, rather than line by line.

        A formula is one long line, so a line diff can only say that it moved.
        Comparing the token sequences instead says *what* moved: a term added, a
        constant retuned. Bracket-only edits are dropped -- two builds bracket
        the same sum differently, and that is not a change to report.

        Three passes over the runs the matcher finds:

        * **Split.** A run that parses into a sum or a product becomes one edit
          per term. Two objects on one line cannot say that one of them moved,
          which is how a companion the patch added and a card bonus that only
          changed shape came out as a single *Added*.
        * **Dedupe.** A two-branch rule produces every edit twice, and the two
          branches are the same event.
        * **Pair.** An add and a remove naming exactly the same game calls are
          one *Moved*, not two contradicting findings.

        The order matters: splitting first is what makes the pairing possible,
        and deduping before pairing stops a branch's duplicate being matched as
        a second move.
        """
        found: list[TermEdit] = []
        for was, now in _runs(self.before, self.after):
            if not was:
                found.extend(_split("added", now))
            elif not now:
                found.extend(_split("removed", was))
            else:
                # A retune has one term on each side by construction, and none
                # in this corpus has more: measured on 1.19 -> 1.20, zero of the
                # twelve retunes parses into more than one term.
                found.append(TermEdit("retuned", was, now))
        return _paired(_dedupe(found))

    def line_edits(self) -> list[TermEdit]:
        """The same question asked of the wrapped line diff, line pair by pair.

        The fallback from the fallback. A rule shown whole is one the token
        matcher cut through,
        and it cuts because the compiler repeats a whole product in both
        branches of a ternary -- but the *line* diff over the wrapped rule lands
        on whole factors, and within one line pair the matcher has one place to
        put the run rather than several.

        `ArbitraryCode.KillPerKill` and `Summoning.RooCatchFishQTY` are the
        shape: a single added factor each, and each of them otherwise opens its
        page with "the change could not be isolated to a term".
        """
        found: list[TermEdit] = []
        for was, now in changes(self.before, self.after):
            if not was:
                found += _split("added", now)
            elif not now:
                found += _split("removed", was)
            else:
                found += _line_edits(was, now)
        return _paired(_dedupe(found))

    def readable(self) -> list[TermEdit] | None:
        """The edits to print, or None when the rule must be shown whole.

        Two routes and one gate. The term matcher first, because it is the one
        that sees a move across a rule; then the line diff, and **only if every
        edit it finds reads as a sentence**. The line route is a fallback from
        the fallback and it earns its place by producing something better than
        the rule, not merely something shorter -- `AllMasterclassCostRedux`
        replaces a whole ternary with a call, and reporting that as a Removed
        line carrying four terms is the wall this exists to remove.

        Measured on 1.19 -> 1.20: 9 rules shown whole become **3**.

        **The structural route goes first** (:mod:`diff.structure`): both
        builds parsed into statements and expression trees, compared term by
        term whatever their brackets. The two token routes are the fallback for
        a rule the parser cannot read.
        """
        context = self.context or Context(rule=self.name)
        tree = structure_edits(self.before, self.after, context)
        if tree:
            return _paired(_dedupe(tree))
        edits = self.edits()
        if all(edit.isolated for edit in edits):
            return edits
        lines = self.line_edits()
        if lines and all(
            edit.isolated and edit.read() is not None for edit in lines
        ):
            return lines
        return None

    def isolated(self) -> bool:
        """Whether this rule's change can be printed term by term at all.

        False means the rule is a procedure both routes cut through, and it is
        shown whole. Per rule and not per edit: a page that printed four good
        term lines and then a whole rule for the fifth would be saying the same
        change twice.
        """
        return self.readable() is not None

    def marked(self) -> tuple[MarkedRow, ...]:
        """The rule whole, with every changed part marked where it sits.

        Filled for **every** changed rule, not only the ones the term matcher
        cut through. The rule is the address: a bullet saying an edit was found
        in nine places is a claim, and nine marks in the rule underneath it are
        something a reader can count.
        """
        return marked(self.before, self.after)

    def occurrences(self) -> dict[str, int]:
        """How many places each changed run sits in, counted off the marking.

        The number a bullet prints. Counted here rather than by
        :func:`_dedupe`, so that the count and the marks a reader counts are one
        computation and cannot come apart -- see :func:`whole.runs`.
        """
        found: dict[str, int] = {}
        for span in runs(self.marked()):
            key = flatten(span.text)
            found[key] = found.get(key, 0) + 1
        return found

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

    def readings(self) -> Tally:
        """Where every term change ends up: read, kept raw, or in a whole rule.

        Reported beside the count of changed rules, because the other two
        numbers are the honest half of the first: a fragment with no reading is
        one this cannot say anything about, and silence there would leave no way
        to tell a finished pass from one the next patch has outgrown.

        **Three buckets and not two.** A rule the term matcher cut through has
        its term lines dropped in favour of the whole rule, and
        those changes are neither read nor printed as maths -- counting them in
        either would stop the arithmetic closing.
        """
        tally = Tally()
        for change in self.changed:
            edits = change.readable()
            if edits is None:
                tally.whole += len(change.edits())
                continue
            for edit in edits:
                if edit.read() is None:
                    tally.raw += 1
                else:
                    tally.read += 1
        return tally

    def render(
        self,
        limit: int = 30,
        context: int = 2,
        bodies: bool = True,
        full: bool = False,
        colour: bool = False,
    ) -> str:
        """This comparison as a terminal report.

        Args:
            limit: Rows of each block before the rest become a count.
            context: Lines of context in the unified diff ``full`` prints.
            bodies: Print what changed inside each rule, not only its name.
            full: Also print the unified diff of every changed rule.
            colour: Draw a marked rule's marks in ANSI. Off by default: this
                body is embedded in ``changelog.md`` as well as printed, and
                escape codes in a document are noise nobody can read.
        """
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

        tally = self.readings()
        note = ""
        if bodies and tally.total:
            note = f"  -- {tally.describe()}"
        lines.append(f"CHANGED rules ({len(self.changed)}){note}")
        if not self.changed:
            lines.append("    none")
        for change in self.changed[:limit]:
            lines.append(f"    {change.name}")
            readable = change.readable() if bodies else None
            if readable is not None:
                places = change.occurrences()
                for edit in readable:
                    where = places.get(flatten(edit.after or edit.before), 0)
                    lines.extend(f"        {line}" for line in edit.lines(where))
            elif bodies:
                lines.append(f"        ({NOT_ISOLATED})")
                lines.extend(
                    f"        {line}" for line in plain(change.marked(), colour)
                )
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

    fresh_rules = frozenset(set(new) - set(old))
    for name in sorted(set(old) & set(new)):
        if normalise(old[name]) == normalise(new[name]):
            result.unchanged += 1
            continue
        function, _, rule = name.partition(".")
        change = RuleChange(
            function, rule, old[name], new[name],
            context=Context(rules=new, fresh=fresh_rules, rule=name),
        )
        if unbracketed(old[name]) == unbracketed(new[name]):
            result.rebracketed.append(change)
        else:
            result.changed.append(change)
    return result


def diff_logic_versions(
    old_version: str, new_version: str, exported_root: Path
) -> LogicDiff:
    """Load both versions' saved rules and compare them.

    Only the formula is compared. Uses/Reads/Inputs are the rule browser's
    concern, not this notation and structural diff's.
    """
    old = {name: r.formula for name, r in load_rules(old_version, exported_root).items()}
    new = {name: r.formula for name, r in load_rules(new_version, exported_root).items()}
    return diff_rules(old, new, old_version=old_version, new_version=new_version)
