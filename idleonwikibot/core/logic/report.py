"""Turn the game's compiled logic into something readable, end to end."""

from __future__ import annotations

from dataclasses import dataclass, field, fields, replace
from pathlib import Path

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.annotate import Annotator
from idleonwikibot.core.logic.dispatch import Branch, dispatch_by_function
from idleonwikibot.core.logic.engine_names import engine_classes
from idleonwikibot.core.logic.inputs import names_for, shown_inputs
from idleonwikibot.core.logic.rewrite import Rewriter
from idleonwikibot.core.logic.simplify import rename_hoists, simplify_counted
from idleonwikibot.core.logic.spans import Spans
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.version import Version


def readable_names() -> dict[str, str]:
    """Identifier renames from ``overrides/names/logic_names.toml``."""
    try:
        table = load("logic_names").get("names", {})
    except FileNotFoundError:
        return {}
    return {str(k): str(v) for k, v in table.items()}


def presentation() -> dict[str, str]:
    """Functions whose rules draw rather than decide, from the overrides.

    A judgement about what a rule is for, so it is a hand-worked fact and lives
    in ``overrides/names/logic_kinds.toml`` with its evidence, not in a set
    here. Returns the function name to what it is for, which is the sentence
    the page prints.
    """
    try:
        table = load("logic_kinds").get("presentation", [])
    except FileNotFoundError:
        return {}
    return {str(one["function"]): str(one["is"]) for one in table}


#: Names that read better shortened. The game's own name is kept in the id
#: lookup table, so renaming here does not break annotation.
#:
#: **A whole-function rule takes its page name from here too**, and has to:
#: `GetTalentNumber` is cited as `Talent` by a hundred rendered rules, and a
#: page under the long name would leave every one of those citations pointing at
#: a name the index does not list. A branch keeps the bundle's own name, which
#: is what it always had.
RENAME = {
    "GetTalentNumber": "Talent",
    "GetTalentNumberNoTalentTome": "TalentNoTome",
    "StampBonusOfTypeX": "StampBonus",
    "CardBonusREAL": "CardBonus",
    "EtcBonuses": "EtcBonus",
}


@dataclass
class Deciphered:
    """One piece of game logic, rewritten."""

    function: str
    key: str
    formula: str
    calls: list[str]
    state: list[str]
    size: int
    #: The inputs this rule actually reads, in the signature's order. The
    #: enclosing function's other parameters are left out: they are declared for
    #: every branch and touched by few, and a header naming a variable that does
    #: not appear explains nothing (see `logic.inputs.shown_inputs`).
    params: list[str] = field(default_factory=list)
    #: Of those, the ones the rule reads and then reuses for something else.
    #: Carried so the header can say so, and not written to `_rules.json`: it is
    #: a fact about the rendering, and the saved record's shape is what the
    #: archive and the logic diff already depend on.
    reused: list[str] = field(default_factory=list)
    #: True where this rule is a whole function rather than one branch of one.
    #: Not written to `_rules.json` and not needed there: such a rule's key is
    #: its function's name, no branch key in the corpus is, and a reader of a
    #: saved record can see it from the key alone.
    whole: bool = False
    #: What this rule draws, where it draws rather than decides, and empty
    #: otherwise. The corpus is defined by shape and drawing code has the same
    #: shape as a bonus, so `GrowImgInstREAL`'s twenty-four easing curves arrive
    #: beside `SkillStats`'s thirty-seven skill bonuses. Saying so is the
    #: alternative to filtering them out, which would leave a reader no way to
    #: find out they were ever there. See `overrides/names/logic_kinds.toml`.
    draws: str = ""

    def input_line(self) -> str:
        """The inputs, with a reused one saying so.

        `DungeonCalc.RNGdropID` branches five ways on `t` and then does `t = 0`
        and loops on it. Both meanings are on the page, so the name has to stay
        listed and has to carry the warning; without it a reader carries the
        input's meaning down past the assignment.
        """
        return ", ".join(
            f"{p} (read, then reused as a counter)" if p in self.reused else p
            for p in self.params
        )

    def render(self, width: int = 96) -> str:
        lines = [f"{self.function}.{self.key}", "=" * (len(self.function) + len(self.key) + 1), ""]
        if self.whole:
            lines += ["the whole function: it dispatches on nothing", ""]
        if self.draws:
            lines += [f"presentation: {self.draws}", ""]
        if self.params:
            lines += [f"inputs: {self.input_line()}", ""]
        lines.append(_wrap(self.formula, width))
        if self.calls:
            lines += ["", "calls: " + ", ".join(self.calls)]
        if self.state:
            lines.append("reads: " + ", ".join(self.state))
        return "\n".join(lines)


def _wrap(text: str, width: int) -> str:
    """Break long formula lines at top-level operators.

    Lines the rewriter already broke -- the bodies of `if` and `for` -- keep their
    own structure and indentation; only an over-long single line is folded.
    """
    return "\n".join(_wrap_line(line, width) for line in text.split("\n"))


def _wrap_line(line: str, width: int) -> str:
    """One long line folded, with every piece still inside its own block.

    **The indent is put back afterwards rather than carried through the loop.**
    Splitting an indented line on a space yields an empty token per space, and
    the accumulator drops those, so the first piece arrives at column zero while
    the continuations are indented -- a statement that has left its block.
    """
    if len(line) <= width:
        return line
    indent = " " * (len(line) - len(line.lstrip()))
    pieces: list[str] = []
    current, depth = "", 0
    for token in line.split(" "):
        depth += token.count("(") - token.count(")")
        breakable = depth == 0 and token in {"+", "*", "-", "/"}
        if current and breakable and len(current) > width // 2:
            pieces.append(current)
            current = f"{indent}    {token}"
        else:
            current = f"{current} {token}" if current else token
    pieces.append(current)
    return "\n".join([f"{indent}{pieces[0]}", *pieces[1:]])


class Decipherer:
    """Reads the bundle once, then answers questions about its logic."""

    def __init__(
        self,
        version: str,
        bundle: bytes | None = None,
        sections_root: Path | None = None,
        with_proposals: bool = False,
    ) -> None:
        """
        Args:
            version: Which extracted version supplies the annotator's names.
            bundle: The ``N.js`` to read. Falls back to the installed game.
            sections_root: Where that version's sections are. Given by
                re-derivation, which rebuilds an archived bundle into a cache
                rather than into the live tree -- writing regenerable data back
                into ``sections/`` would leave a version there that no capture
                ever asked for.
            with_proposals: Print save-slot names nobody has confirmed yet,
                each one marked so it cannot be mistaken for a confirmed name.
                Off by default; every pipeline caller (``store/update.py``,
                ``store/rederive.py``) leaves it off, so an archived capture is
                never affected by it.
        """
        #: What it was built from, so a worker process can build its own.
        self.version, self.sections_root, self.with_proposals = version, sections_root, with_proposals
        self.source = bundle if bundle is not None else load_bundle().data
        self.tree = parse(self.source)
        dispatch = dispatch_by_function(self.tree, self.source)
        self.functions: dict[str, list[Branch]] = {}
        for name, found in dispatch.items():
            if not found.taken:
                continue
            branches = found.taken
            if branches[0].whole and name in RENAME:
                # A whole function is filed under the name its callers print.
                # A branch is not: its function and key are what every saved
                # rule and every archived capture is keyed by. See `RENAME`.
                name = RENAME[name]
                branches = [replace(one, function=name, key=name) for one in branches]
            self.functions[name] = branches
        #: Branches the bundle holds that a guard keeps out of the corpus. Named
        #: rather than counted: each is a rule the game runs conditionally, and
        #: the guard is the only thing that could ever change that.
        self.refused_branches = [
            item for found in dispatch.values() for item in found.refused
        ]
        self.rewriter = Rewriter(
            self.source,
            rename=RENAME,
            names=readable_names(),
            engine=engine_classes(self.tree, self.source),
        )
        self.annotator = Annotator(
            Version(version, sections_root), rename=RENAME, with_proposals=with_proposals
        )
        self.with_proposals = with_proposals
        #: Which functions draw rather than decide, read once for the run.
        self.presentation = presentation()
        #: How many input names this run has printed, by verdict. The save-slot
        #: counts live on the annotator, which is where those names are applied;
        #: these are applied in the rewriter, so they are counted here.
        self.confirmed_input_names = 0
        self.proposed_input_names = 0
        #: Rules with a recorded input name that was refused because the rule
        #: assigns to that letter. Named rather than counted -- there should
        #: never be many, and each one is an override entry to correct.
        self.shadowed_inputs: list[str] = []
        #: Indexed save reads this run turned into a span of slots, and the
        #: three ways one can fail to be provable. Counted rather than left
        #: silent: the refusals are the ceiling, and seven tenths of what looks
        #: like a loop variable is the rule's own input.
        self.spans = Spans()

    def names(self) -> list[tuple[str, int]]:
        """Every logic function and how many named branches it has."""
        return sorted(
            ((name, len(found)) for name, found in self.functions.items()),
            key=lambda pair: -pair[1],
        )

    def keys(self, function: str) -> list[Branch]:
        """Every named branch of one logic function, matched case-insensitively.

        Raises:
            KeyError: If no function has that name, listing eight that do. A
                typed function name is the most likely thing to be wrong here.
        """
        for name, found in self.functions.items():
            if name.lower() == function.lower():
                return found
        raise KeyError(
            f"No logic function named {function!r}. Try: "
            + ", ".join(name for name, _ in self.names()[:8])
        )

    def decipher(self, function: str, key: str) -> Deciphered:
        """Rewrite one named branch.

        Raises:
            KeyError: If the function or branch does not exist.
        """
        for branch in self.keys(function):
            if branch.key.lower() != key.lower():
                continue
            name = f"{branch.function}.{branch.key}"
            inputs = names_for(
                name, branch.params, branch.body, self.with_proposals
            )
            self.confirmed_input_names += inputs.confirmed
            self.proposed_input_names += inputs.proposed
            self.shadowed_inputs.extend(
                f"{name} ({param})" for param in inputs.shadowed
            )
            # The side effects the minifier folded into this branch's guard,
            # rewritten as the statements they were written as and put back in
            # front of the branch. Dropping them would state the branch's
            # arithmetic without the assignment that set up one of its terms;
            # see `logic.dispatch._effects_and_test`.
            prelude = [
                self.rewriter.rewrite(effect, inputs.shown, position="statement")
                for effect in branch.prelude
            ]
            # A ternary arm is an expression, and it is the function's value for
            # this key. Saying `return` puts it in the same shape as every rule
            # the game wrote as `if (...) return ...`, which is what keeps the
            # value check able to run it.
            rewritten = self.rewriter.rewrite(
                branch.body,
                inputs.shown,
                position="returned" if branch.returns_expression else "value",
            )
            text = rewritten.text
            if prelude:
                text = "\n".join([*(piece.text for piece in prelude), text])
            simplified, spans = simplify_counted(text)
            shown = shown_inputs(branch.params, branch.body, simplified)
            for counter in fields(Spans):
                setattr(
                    self.spans,
                    counter.name,
                    getattr(self.spans, counter.name) + getattr(spans, counter.name),
                )
            return Deciphered(
                function=branch.function,
                key=branch.key,
                # Renamed after annotating, not before: the slot names the
                # hoisted locals are named from do not exist until the
                # annotator has put them there.
                formula=rename_hoists(self.annotator.annotate(simplified)),
                # The prelude's own reads count as this rule's: it is one
                # rule on the page and the cross-links come from these.
                calls=sorted(rewritten.calls.union(*(p.calls for p in prelude))),
                state=sorted(rewritten.state.union(*(p.state for p in prelude))),
                size=branch.size,
                params=[inputs.shown.get(p, p) for p in shown.kept],
                reused=[inputs.shown.get(p, p) for p in shown.reused],
                whole=branch.whole,
                draws=self.presentation.get(branch.function, ""),
            )
        available = ", ".join(b.key for b in self.keys(function)[:10])
        raise KeyError(f"{function} has no branch {key!r}. Some it does have: {available}")

    def decipher_all(self, function: str) -> list[Deciphered]:
        return [self.decipher(function, branch.key) for branch in self.keys(function)]
