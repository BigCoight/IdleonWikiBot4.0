"""Flag engine garbage that survives the simplify pass.

The rewriter and :mod:`logic.simplify` turn most of the game's compiled logic into
readable pseudocode, but not all of it. Some rules reach into engine internals the
rewriter has no name for -- a Haxe `__cast`, an actor's `getBehavior`, a
`hasOwnProperty` guard -- and some loops take a shape the range idiom does not
recognise. Those are left exactly as they were rather than bent into a
plausible-looking form, which is the first principle; this module names what was
left so it can be counted and looked at.

Two reasons it is worth counting, both from decision 41. It tells a reader whether
a rule is finished or still carries residue, without their having to eyeball 234
lines. And a jump in the count after a game patch is the signal that the patch
introduced a shape nothing here handles yet -- the pass is not failed by that (a
new pattern is nobody's fault and patch day is the worst time to be blocked), but
it must not pass in silence either.

The patterns match against the rewritten text, which the project generated itself,
so a regular expression is the right tool -- the rule against regex is about the
game's JavaScript, not our own output.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from pathlib import Path

#: Written beside the markdown pages and `_rules.json`. The rule browser in Task
#: 07 reads it to offer the residue as a filter, which is why the flags are here
#: in a machine-readable file and not only in the prose of the pages.
RESIDUE_FILE = "_residue.json"

#: Named patterns of engine garbage. Each is something a wiki reader cannot use
#: and the rewriter could not turn into game logic. Kept deliberately narrow: a
#: pattern here should be unambiguously un-rewritten engine plumbing, not merely
#: verbose game logic, or the count stops meaning anything.
PATTERNS: dict[str, re.Pattern[str]] = {
    #: A Haxe type cast the compiler emits around actor lookups.
    "engine-cast": re.compile(r"__cast\("),
    #: Reads into an actor's behaviour state -- engine internals with no data name.
    "engine-behavior": re.compile(r"\.getBehavior\(|_GenINFO|PixelHelperActor"),
    #: A property-existence guard left unread. Closed by Task 11 -- every guard
    #: is now either a membership test or a cache probe -- and kept here so that
    #: a patch reintroducing the shape is flagged rather than passing in silence.
    "has-own-property": re.compile(r"hasOwnProperty"),
    #: A substring search left as an index test rather than a membership. What
    #: survives is `.indexOf` asking *where* something is rather than whether it
    #: is there at all, which is a real question with no shorter reading.
    "index-search": re.compile(r"\.indexOf\("),
    #: A counter the loop idiom could not absorb, so `i++` survives.
    "post-increment": re.compile(r"\w\+\+|\w--"),
    #: A loop the range idiom did not recognise, so the page states its bound
    #: as a condition -- `while cond:` -- rather than a count.
    "uncounted-loop": re.compile(r"(?m)^\s*while "),
    #: A method called on a one-or-two-character receiver. Either the engine
    #: leaking a minified namespace through -- `c.getCurrentSceneName()` inside
    #: a rule whose inputs are `t`, `i`, `s`, where `c` is scoped to nothing --
    #: or a method on a value the formula computed, which has no name either.
    #: `n.__cast` is excluded because it has its own category and is
    #: deliberately out of scope (decision 61); counting it twice would make
    #: this one's before and after unreadable.
    "engine-namespace": re.compile(r"(?<![\w.])(?!n\.__cast)[A-Za-z_]{1,2}\d?\.\w+\("),
    #: `new l()` -- a class the compiler minified to a letter. A reader is told
    #: an object was made and nothing about what kind.
    "engine-constructor": re.compile(r"\bnew [A-Za-z_]{1,2}\d?\("),
}


def residue(body: str) -> list[str]:
    """The names of the engine-garbage patterns a rewritten rule still contains.

    Empty when the rule is clean. Sorted, so the flag is stable between runs.
    """
    return sorted(name for name, pattern in PATTERNS.items() if pattern.search(body))


def residue_of(rules: dict[str, str]) -> dict[str, list[str]]:
    """The residue flags for every rule that has any, keyed as the rules are.

    Rules with no residue are left out, so the file is a list of the unfinished
    ones rather than a mostly-empty mirror of the whole corpus.
    """
    found = {name: residue(body) for name, body in rules.items()}
    return {name: flags for name, flags in found.items() if flags}


def counts(flags: Mapping[str, list[str]]) -> dict[str, int]:
    """How many rules carry each pattern, **including the patterns at zero**.

    Takes what :func:`residue_of` produced rather than the rules again, so a
    caller that has already written ``_residue.json`` can report from it.

    A category that has been closed has to be observably closed. Reporting only
    what was found would make "no rule writes `hasOwnProperty` any more" and
    "the detector stopped looking for it" read exactly the same, and the second
    is the one worth noticing the morning after a game patch.
    """
    found = dict.fromkeys(PATTERNS, 0)
    for names in flags.values():
        for name in names:
            found[name] += 1
    return found


def write_residue(rules: dict[str, str], destination: Path) -> Path:
    """Save the residue flags beside the pages, and return the file's path."""
    path = destination / RESIDUE_FILE
    path.write_text(
        json.dumps(residue_of(rules), indent=1, ensure_ascii=False, sort_keys=True),
        encoding="utf-8",
    )
    return path
