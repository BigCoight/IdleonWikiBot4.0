"""Collapse the minifier's scaffolding out of the rewritten logic.

The rewriter prints a faithful statement-by-statement account of the game's
compiled logic, but the compiler's scaffolding survives it. A container is parked
in a one-or-two-letter alias (``e = save.DNSM`` ... ``e.AtomBonCalc1 = s``); a value
is parked in a temporary and read on the very next line; a counted loop is spelled
``for (i = 0; i < 9)`` with ``s = i++`` as its first act. None of that is game
logic; all of it is the shape minified JavaScript takes, and all of it is
intermediate maths on the way to a final value.

This is a *positional peephole*. It reads the rewriter's rendered text -- its own
output, which the standards let it work on with ordinary string tools rather than
the parse tree -- parses it back into a tree of statements by indentation, and
rewrites each block by looking at a statement and the ones beside it. It never
consults the parse tree: the tree's questions were all answered by the rewriter,
and the questions here -- does the next line use this temporary, what does this
alias currently point at -- are about the statement *stream*, which a peephole
sees and the tree does not.

**This module is the order the passes run in.** :func:`simplify_counted` is that
order written out, each step carrying the reason it sits where it does, and the
order is the thing most easily got wrong: naming earlier than the shape is
settled gives two different values one name. The passes themselves live
elsewhere -- :mod:`logic.simplify_scaffolding` removes what the compiler put in,
and :mod:`logic.simplify_hoists` names a read the rule repeats. What stays here
besides the order is the naming that has to happen last: the scratch register,
the hoisted locals renamed once the annotator has been past, and the uncounted
loop header.

Nothing here widens a transform to make one awkward rule fit: a shape a pass does
not recognise is left exactly as it was, to be counted as residue (see
:mod:`logic.residue`), not bent into a plausible-looking shape.

The tree these passes walk, and the text primitives they use to pick a statement
apart, live in :mod:`logic.blocks`. The statement *shorthands* -- augmented
assignment, redundant brackets, `elif` -- live in :mod:`logic.shorthand`: they
rewrite a statement into a shorter form of itself, where everything here is
removing scaffolding the compiler put in.
"""

from __future__ import annotations

import re

from idleonwikibot.core.logic.blocks import (
    NAMES,
    Block,
    Leaf,
    Statement,
    _parse,
    _render,
    split_top,
)
from idleonwikibot.core.logic.guards import property_guards
from idleonwikibot.core.logic.shorthand import shorten
from idleonwikibot.core.logic.simplify_collapse import (
    collapse,
    drop_repeats,
    drop_self_assign,
)
from idleonwikibot.core.logic.simplify_hoists import (
    _name_repeats,
    _named_by,
)
from idleonwikibot.core.logic.simplify_loops import loop_idiom, named_counters
from idleonwikibot.core.logic.simplify_scaffolding import (
    dealias,
    drop_dead_stores,
    split_chains,
)
from idleonwikibot.core.logic.spans import Spans, resolve_spans
from idleonwikibot.core.logic.values import name_repeated_values

# -- entry point -------------------------------------------------------------


def simplify(text: str) -> str:
    """Run every peephole pass over one rewritten rule and return the result.

    A rule with nothing to collapse comes back unchanged, character for character;
    that is what keeps the pass off the 726 rules that were already clean.
    """
    return simplify_counted(text)[0]


#: A hoisted line, so a local can be renamed once its read has been annotated.
_HOISTED = re.compile(r"^([ \t]*)([?\w]+_entry\d*) = (.+)$", re.MULTILINE)


def rename_hoists(text: str) -> str:
    """Give a hoisted local the name its own read gained when it was annotated.

    **The slot names arrive after this module has run.**
    :meth:`logic.annotate.Annotator.annotate` turns
    `CustomLists.RANDOlist[54]` into `CustomLists.RANDOlist[54 = BaseBreedChance]`,
    and it does that to text :func:`simplify` has already finished with -- so
    the pass that chose `RANDOlist_entry` could not have known the atlas had a
    better name for the slot. This is that choice made again with the
    annotated read in hand, and it is the only reason it is a separate step.

    A name the read states is read, not guessed at, so this is not inference:
    `[54 = BaseBreedChance]` says what slot 54 is. A proposal keeps its `?` --
    `?dreamUpg_entry` -- because a local spelled `dreamUpg_entry` is
    indistinguishable from one the atlas confirmed, and the `?` is the whole
    of what says nobody has agreed to the name.

    Returns:
        The text with each hoisted local renamed where its read offers
        better, and unchanged where it does not.
    """
    renames: dict[str, str] = {}
    taken = {match.group(2) for match in _HOISTED.finditer(text)}
    for match in _HOISTED.finditer(text):
        current, read = match.group(2), match.group(3)
        wanted = f"{_named_by(read)}_entry"
        if wanted == current or wanted in taken:
            continue
        renames[current] = wanted
        taken.discard(current)
        taken.add(wanted)
    for current, wanted in renames.items():
        text = re.sub(rf"(?<![\w?]){re.escape(current)}(?![\w])", wanted, text)
    return text


#: What the compiler's scratch register is called once `_` has gone. `_` means
#: "I am not used" to everyone who has ever written Python, and this one is
#: used -- read on the next line, and often several lines further down. It is
#: not named after what it holds, because it holds a different thing each time
#: the compiler reaches for it; `temp` is what it is.
SCRATCH = "temp"

#: The compiler's scratch register as it arrives: a bare underscore, never part
#: of a longer name and never a member.
_SCRATCH_USE = re.compile(r"(?<![\w.])_(?![\w])")


def _named_scratch(statements: list[Statement]) -> list[Statement]:
    """Rename the bare `_` the compiler uses as a scratch register.

    **`_` is worse than ambiguous as a name.** Every other one-letter name the
    compiler picks says nothing; `_` says *this value is discarded*, and the
    thing it says is false -- 267 lines across 43 rules read `_` after assigning
    it.

    Renamed to `temp`, and not to anything derived from what it holds, because
    it holds a different thing each time the compiler reaches for it:
    `Spelunk.ShopUpgBonus` gives it a cache probe, then `true`, then an empty
    list, then a running total. One register, reused, and `temp` says exactly
    that. Numbered only if the rule already has a `temp` of its own.
    """
    if not any(_SCRATCH_USE.search(one) for one in _render(statements)):
        return statements
    taken = {
        name
        for line in _render(statements)
        for name in NAMES.findall(line)
    }
    name, suffix = SCRATCH, 2
    while name in taken:
        name, suffix = f"{SCRATCH}{suffix}", suffix + 1
    return _rescratched(statements, name)


def _rescratched(statements: list[Statement], name: str) -> list[Statement]:
    return [
        Block(
            _SCRATCH_USE.sub(name, one.header), _rescratched(one.body, name)
        )
        if isinstance(one, Block)
        else Leaf(_SCRATCH_USE.sub(name, one.text))
        for one in statements
    ]

#: A loop the range idiom could not count, as the rewriter spells it. The
#: compiler's own header survives every pass that might have turned it into a
#: `range`, and what is left over runs while a condition holds.
_UNCOUNTED_LOOP = re.compile(r"^for \((.*)\):$")


def _while_loops(statements: list[Statement]) -> list[Statement]:
    """`for (cond):` as `while cond:`, once nothing can count it any more.

    Runs after every pass that reads a `for (` header, because those passes are
    what turn the countable ones into `for x in range(n):`. What reaches here is
    a loop with a condition and no counter -- the compiler writes
    `for(setup; cond; )` and the initialiser was hoisted above the loop long
    before this -- so `while cond:` is what it does.

    The page claims to be Python-shaped and `for (cond):` is not: it names no
    variable, walks no sequence, and leaves a reader to work out that the
    bound is the condition. It also could not be read back. 31 rules on 1.20b
    carry one, and the page-against-bundle check could run none of them.
    """
    out: list[Statement] = []
    for statement in statements:
        if isinstance(statement, Leaf):
            out.append(statement)
            continue
        body = _while_loops(statement.body)
        out.append(Block(_while_header(statement.header), body))
    return out


def _while_header(header: str) -> str:
    """One loop header, as a `while` when that is all it is.

    A header still carrying a `;` holds a clause the initialiser hoist could
    not lift, and a `while` cannot say what it does. Nothing in this corpus
    reaches here with one -- the hoist takes every initialiser -- and a header
    that did would be left in the compiler's own spelling, where it is visible,
    rather than reworded into a claim about a loop this cannot make.
    """
    found = _UNCOUNTED_LOOP.fullmatch(header)
    if found is None or len(split_top(found.group(1), ";")) != 1:
        return header
    return f"while {found.group(1)}:"


def simplify_counted(text: str) -> tuple[str, Spans]:
    """:func:`simplify`, plus what the span pass wrote and what it refused.

    The counts are the honest ceiling of the span work and are reported per run,
    so a caller that wants them does not have to re-derive them from the text.
    """
    lines = text.split("\n")
    statements, _ = _parse(lines, 0, 0)
    statements = drop_dead_stores(statements)
    statements = dealias(statements)
    statements = property_guards(statements)
    # Again, because the guard pass resolves a temporary into the container
    # it holds and the binding above it is then read by nothing. The first
    # sweep could not know that: it ran while the guard still named `e`.
    statements = drop_dead_stores(statements)
    statements = loop_idiom(statements)
    statements = split_chains(statements)
    statements = collapse(statements)
    statements = drop_self_assign(statements)
    statements = drop_repeats(statements)
    # After every pass that moves a statement, for the same reason the spans
    # below are. Renaming earlier changed what the collapse was willing to fold:
    # in `Breeding.ShinyBonusS` the inner loop's bound `o = len(...)` no longer
    # folded into its own header once both it and the outer counter were called
    # `index`, so the fold was refused and the rule came out with two different
    # values under one name. The shape is settled first; the naming is the last
    # thing that happens to it.
    statements = named_counters(statements)
    statements = _named_scratch(statements)
    # After the counters, so a hoisted read cannot be given a name the
    # counter pass is about to hand to a loop.
    statements = _name_repeats(statements)
    # After the reads, because naming a read shortens the value a repeated
    # computation is spelled in, and two passes competing for the same text
    # would each take half of it.
    statements = name_repeated_values(statements)
    # After the collapse, because that is what puts the loop's real bound into
    # the `range(...)` header -- before it the bound is often still a temporary,
    # and `range(o)` says nothing a reader can use.
    statements, spans = resolve_spans(statements)
    # After every pass that reads a `for (` header, and after the span pass,
    # which asks the same question of the same spelling.
    statements = _while_loops(statements)
    # Last, because a shorthand is only safe once the statement is final: the
    # collapse above brackets what it folds in, and those brackets are exactly
    # what the bracket pass then has grounds to remove.
    return "\n".join(_render(shorten(statements))), spans
