"""The game's own typography, and how to read past it.

A bonus line is not plain text. The game substitutes a computed number wherever
it finds a marker, breaks a line at ``@``, and bullets a list with ``*``. None
of that is part of what the bonus says, and all of it has to come out before two
lines can be compared -- ``+{% Mob Fighting Damage`` and ``+30% Mob DMG for``
are the same effect written by two different tables.

**Nothing here fills a marker in.** What number goes there depends on the row's
own columns and on the player's level, neither of which this project has; a
substituted number would be a plausible value in place of a real one. The
markers are removed for matching and the stored text keeps every one of them.
"""

from __future__ import annotations

import re

from idleonwikibot.core.bonuses.marks import VOCABULARY

#: Where the game substitutes a computed number, taken from the one place that
#: says what a mark is. `VaultUpgradeRepo` uses ``~``, golden foods use ``[``,
#: and `BreedingUpgradeRepo.boostEffect` uses ``}`` and nothing else, so counting only
#: ``{`` misses that field's twelve bonuses entirely.
#:
#: **Derived, not typed out.** This list stood as its own string long enough to
#: fall out of step with `marks.VOCABULARY` by one character -- ``#``, which the
#: game writes 52 times in the fields that state an effect -- and a mark left in
#: is a mark that goes on to match as if it were a word.
MARKERS = "".join(VOCABULARY)

#: Where the game breaks a line. ``@`` everywhere, and ``&`` in
#: `AchievementRepo`, whose rewards are a list rather than a sentence.
BREAKS = "@&"

#: Decoration that carries no meaning: the bullet the achievements and the chips
#: put in front of a line. The ``+`` in front of a number is **not** here -- it
#: is the difference between a bonus that adds and one that takes away, and the
#: prayers state both.
DECORATION = "*"

_NOISE = re.compile(f"[{re.escape(MARKERS + BREAKS + DECORATION)}]")
_SPACE = re.compile(r"\s+")

#: `RandoListRepo` writes its strings with underscores where spaces belong,
#: because they are read out of a table the game indexes by whole string.
_UNDERSCORE = re.compile(r"_+")


def plain(text: str) -> str:
    """One line of the game's text with its markers and breaks taken out.

    Case is kept, so a report can print the result and a reader can check it
    against the row. Callers matching against it lower-case it themselves.
    """
    return _SPACE.sub(" ", _NOISE.sub(" ", _UNDERSCORE.sub(" ", text))).strip()


def matchable(text: str) -> str:
    """:func:`plain`, lower-cased and padded, for a substring test.

    The padding is what lets a phrase be written as ``" acc "`` and match the
    word rather than the inside of *accuracy*. Without it a phrase short enough
    to be useful is a phrase that matches half the export.
    """
    return f" {plain(text).lower()} "


_WORD = re.compile(r"[A-Z]+(?![a-z])|[A-Z][a-z]+|[a-z]+")

#: Grammar, and nothing else. **"more damage" and "more drop rate" share *more*
#: and nothing else**, so a word test that fires on it groups the whole export
#: onto one page.
#:
#: Words like *total*, *base*, *chance* and *rate* are deliberately **not** here,
#: although they are the commonest words in the export. They are what the topics
#: are named with -- *Total Damage*, *Crit Chance*, *Drop Rate* -- and filtering
#: them leaves *Total Damage* asking only for the word *damage*, which every
#: damage line in the game has.
EMPTY_WORDS = frozenset(
    {
        "the", "and", "for", "all", "you", "your", "this", "that", "with", "from",
        "per", "each", "every", "more", "less", "have", "has", "get", "gets",
        "give", "gives", "also", "but", "not", "now", "can", "when", "than",
        "then", "into", "onto", "out", "off", "only", "any", "one", "two", "are",
        "was", "its", "their", "they", "them", "will", "just", "who", "what",
    }
)

#: Words this short carry no signal. Three rather than four, because the game
#: writes *dmg*, *exp*, *afk*, *spd*, *pet* and *cap*, and a four-letter floor
#: throws all six away.
WORD_LENGTH = 3


def words(text: str) -> frozenset[str]:
    """The words of a bonus line worth comparing against another line's.

    Camel case is split, so ``PetDmg`` comes apart into *pet* and *dmg* and can
    meet the text that spells them out. Without that a key and a phrase never
    agree and every pairing is reported as a contradiction.
    """
    return frozenset(
        part.lower()
        for part in _WORD.findall(plain(text))
        if len(part) >= WORD_LENGTH and part.lower() not in EMPTY_WORDS
    )
