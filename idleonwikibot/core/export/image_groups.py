"""The folder above a family, when there is one.

Decision 123 put each asset family in its own directory and left 907 of them
side by side. Several obviously belong together -- ``aBrewBar``, ``aBrewBox``,
``aBrewButton`` are one brewing screen; ``HoleBellFill`` and ``HoleBraveryChoice``
are one world. This works out which, so the export reads
``images/<group>/<family>/<file>.png``.

Two sources, and the order between them is the whole design
-----------------------------------------------------------

**Clustering** is automatic and covers most of it: families sharing a leading
camel-case word are one group. Measured on 1.20a, that puts 730 of the 907
directories into about 90 groups, with no input from anybody. It is what makes
``aBrew`` work on the day this lands.

**An override wins wherever a human has written one**, because clustering has a
ceiling it cannot pass. The cards are ``CardsA``-``CardsZ``, ``2CardsA``-``2CardsZ``
and ``Ccards``, and *nothing in those names says they belong together* -- the
leading ``2`` makes them a different word, and no rule that groups them would
avoid grouping things that merely start with a digit. Same for a semantic group
like "enemies", which is not a naming fact at all. Those need the maintainer,
which is what `overrides/asset_groups.toml` is for. Same shape as every other
override here: a tool proposes, a human confirms, and the confirmed answer wins.

A group and a family may share a directory
------------------------------------------

Eight do on 1.20a. ``Dung`` is a family in its own right -- ``Dung0.png`` and
seven siblings -- *and* the head word of ``DungCredits``, ``DungEqs`` and 53
more. Both land in ``Dung/``, so it holds eight pictures beside 54 folders.

That is the reading a person wants: the general pictures of a thing, next to the
specific sets of them. It cannot collide, either -- a family becomes a directory
and a picture keeps its extension, so ``Dung/Fish`` and ``Dung/Fish.png`` are
different names -- but it is pinned by a test rather than left to luck, because
it arises from two unrelated rules meeting and neither of them mentions it.

What is deliberately *not* grouped
----------------------------------

A group whose name comes out one or two characters long is discarded and its
families stay at the top level. ``2CardsA``-``2CardsZ`` cluster under ``2``;
``UIbar`` and ``UIboxUpg`` cluster under ``U``. **A folder called ``2`` is not a
name** -- decision 22, in a new place -- and it is worse than no folder, because
it looks like an answer. Twelve of the hundred clusters go this way, which is
also a fair measure of how much of this genuinely needs a human.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable

from idleonwikibot.repos.overrides import asset_groups

#: Splits a family prefix into words. Three cases beyond plain camel case, each
#: of which produced a wrong group before it was handled: a run of capitals is
#: one word (``UIAnvil`` is ``UI`` + ``Anvil``, not ``U`` + ``I`` + ``Anvil``);
#: digits and punctuation are their own words, so ``sprite-2-`` does not
#: disappear; and everything else falls to the lowercase run.
WORD = re.compile(r"[A-Z]+(?![a-z])|[A-Z][a-z0-9]*|[a-z0-9]+|[^A-Za-z0-9]+")

#: How many families must share a head word before it becomes a folder. One
#: family under a group of its own is a level of nesting that says nothing.
MIN_FAMILIES = 2

#: How long a clustered group's name must be to be used at all. Two characters
#: is the boundary measured on 1.20a: everything shorter is `2`, `U`, `M`, `B`,
#: `S`, `R` -- the compiler's alphabet, not the game's vocabulary.
MIN_NAME = 3


def head_word(prefix: str) -> str | None:
    """The leading word of a family prefix, or ``None`` if it is the whole thing.

    ``aBrewBox`` -> ``aBrew``; ``HoleBellFill`` -> ``Hole``; ``Ribbon`` ->
    ``None``, because a family whose name is one word has no group to be the
    leading part *of*.

    A lone lowercase letter joins the word after it, so ``aBrewBox`` groups under
    ``aBrew`` rather than under ``a``. The game prefixes a whole vocabulary this
    way -- ``aBrew``, ``bBar``, ``cFood``, ``dCard`` -- and splitting the letter
    off collapses all of them into four folders named after single letters.
    """
    words = WORD.findall(prefix)
    if not words:
        return None
    first = words[0]
    if len(first) == 1 and first.islower() and len(words) > 1:
        first, words = first + words[1], [first + words[1], *words[2:]]
    return first if len(words) > 1 else None


def group_families(prefixes: Iterable[str]) -> dict[str, str]:
    """Which folder each family sits in, for families that get one.

    Args:
        prefixes: Every family that has earned a directory of its own.

    Returns:
        Family prefix to group name. A family with no group is **absent** rather
        than mapped to something empty, so a caller cannot accidentally join a
        path against a blank and bury everything one level down.
    """
    families = list(prefixes)
    overrides = asset_groups()

    clustered: dict[str, str] = {}
    heads = {prefix: head_word(prefix) for prefix in families}
    shared = Counter(head for head in heads.values() if head is not None)
    for prefix, head in heads.items():
        if head is None or len(head) < MIN_NAME or shared[head] < MIN_FAMILIES:
            continue
        clustered[prefix] = head

    # The override wins, and it wins whether or not clustering had an opinion:
    # the cases it exists for are exactly the ones clustering gets wrong, so
    # deferring to the automatic answer where both apply would silently ignore
    # the entry a human wrote precisely because the automatic answer was wrong.
    for prefix in families:
        group = _override_for(prefix, overrides)
        if group is not None:
            clustered[prefix] = group
    return clustered


def _override_for(prefix: str, overrides: dict[str, str]) -> str | None:
    """The group a human named for this family, matching the longest rule.

    Longest first so a specific rule beats a general one: ``Cards*`` can put the
    whole card alphabet in one folder while ``CardsBorder`` is pulled out to
    another, without the answer depending on which was written first.
    """
    for pattern in sorted(overrides, key=len, reverse=True):
        if pattern.endswith("*"):
            if prefix.startswith(pattern[:-1]):
                return overrides[pattern]
        elif prefix == pattern:
            return overrides[pattern]
    return None
