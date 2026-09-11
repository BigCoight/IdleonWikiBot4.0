"""The marks the game writes where a running game puts a number.

A description is not a finished sentence. The game leaves a mark where it will
substitute a number it computes while you play, and a page has no player behind
it. Eight marks do this, and **what a mark stands for is a property of the
section it is in, not of the mark**: `}` is a second per-level value in
`TalentDescriptions`, the target in `StarQuests`, a running total in `SummonUPG`,
a multiplier in `NinjaInfo`, and in `TaskShopDesc` it is **not a number at all**
-- *"Unlocks recipe to craft Amarok }"* substitutes a name. A rule read off one
section and applied to the others writes arithmetic where a word goes.

So this module says only what is true of every section: which characters are
marks, which of them can never be a page value, and what a page prints where a
readout cannot be filled. **What a particular mark on a particular row means is
in `overrides/tables/readouts.toml`**, one entry at a time with the bundle
expression quoted beside it.

**`{` and `@` are not filled here.** ``{`` is the per-level bonus and how a page
writes one is the page's business -- the wiki's shape is ``'''(N/Lvl)'''`` --
and ``@`` is a line break. Both are left in the text for the presentation layer,
which is the only thing that knows what a line break looks like where it is
drawing.

**A character in this vocabulary is not always a mark, and the difference is not
visible in the character.** Two rules, and both were found by counting a whole
build and reading what came back:

*Only in text the game shipped.* This project assembles text of its own and
puts it in the same fields -- ``SpecificItemRepo.misc2`` holds
``[[Keychains#Misc 2 Rolling|Misc 2 Table]]`` from an override, and a published
quest reward holds ``2x{{ItemDisplay|Gem}}``. Those brackets and braces are this
project's.
Counted as marks they come to over fifteen hundred, more than the game's own
``}``, and filling one would rewrite a link into ``?``.

*Only where the section says so.* Inside the game's own sentences a mark
character is also just a character: `DungeonTraitRepo` writes ``~`` for *and*
(*"Weapons drop instead of armor ~ jewelry"*), several dialogue lines end in
``#`` or ``^`` as a flourish (*"Blunb Blu ###"*), and a talent is named
``Symbols Of Beyond ~r``. `readouts.toml` records these as `not_a_mark` with the
sentence quoted, and :func:`resolve` then leaves the character exactly where it
found it. **A section nobody has read is the safe case and not the finished
one**: its marks come back as :data:`UNSAYABLE`, which is visible, rather than
as a number, which is not.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

#: What a page prints where a readout cannot be filled.
#:
#: **Not ``x``.** The game's own sentences write ``x`` after a multiplier --
#: *"}x more amber"* -- so a placeholder of ``x`` prints ``xx more amber``, on
#: six rows of the spelunking shop alone. ``?`` cannot collide with the game's
#: own text and reads as what it is: a number this page does not have.
UNSAYABLE = "?"


@dataclass(frozen=True)
class Mark:
    """One of the game's substitution marks.

    :attr:`sayable` is whether a page can *ever* fill this mark, which is a
    property of the mark itself and not of any row. ``^`` and ``#`` are always a
    tally of the reader's own -- *"You have ^ Discoveries"*, *"You've found # of
    these so far"* -- so no entry can make one sayable and none is accepted.
    """

    #: The character the game writes.
    sign: str
    #: What the running game puts there.
    stands_for: str
    #: Whether a page can ever carry this number.
    sayable: bool


#: Every mark, and what it stands for. Measured on 1.21 over the sections the
#: game ships in English -- the ``_``-prefixed manifests, the ``scripts.``
#: modules and the translated sections set aside, because a brace in a
#: JavaScript module or a character-set string is not a mark.
#:
#: The count beside each is how many times it appears in those sections. They
#: are wildly uneven and that is the point: a change to how ``{`` is read
#: touches four thousand sentences and a change to how ``[`` is read touches
#: one.
VOCABULARY: dict[str, Mark] = {
    # 4,393. The per-level bonus. Left in the text: see the module docstring.
    "{": Mark("{", "the bonus this upgrade gives per level", True),
    # 794, across 52 sections, meaning at least six different things.
    "}": Mark("}", "section-specific: a second value, a total, or a name", True),
    # 215. The upgrade's own running total, as `ShopUpgBonus(row, 0)`.
    "$": Mark("$", "a running total for this row", True),
    # 44. Always the reader's own tally.
    "#": Mark("#", "a count of the reader's own", False),
    # 30. Always the reader's own tally.
    "^": Mark("^", "a count of the reader's own", False),
    # 26. A second running total, where a row already spends `$`.
    "~": Mark("~", "a second running total for this row", True),
    # 5, of which one is a mark: `DungPlatforms` writes "[ cubes on the ground".
    "[": Mark("[", "a count the running game is counting down", False),
    # 48, of which five are marks: `Owlz` writes "]x Faster" and
    # `GuildBonuses` "] members or less". The rest are a separator inside a
    # packed string -- `KILLS]HR` -- and not a substitution at all.
    "]": Mark("]", "section-specific, as `}` is", True),
}

#: The marks a page fills or replaces, which is every mark but ``{``. A caller
#: wanting to know whether a piece of text still has an unresolved readout in it
#: asks about these.
READOUTS = frozenset(VOCABULARY) - {"{"}

#: Where the game breaks a line. Left in the text with ``{``: what a line break
#: looks like is the presentation layer's business.
BREAK = "@"


def readings(text: str) -> list[tuple[str, int]]:
    """Every readout in one description, as ``(mark, occurrence)`` in order.

    The occurrence counts from 1 **per mark**, so a sentence with two ``$`` and
    one ``~`` gives ``[("$", 1), ("~", 1), ("$", 2)]`` in the order they are
    written. That pair is the address an override entry uses, and counting it in
    one place is what stops the file and the filler disagreeing about which
    ``$`` an entry meant.
    """
    seen: dict[str, int] = {}
    found: list[tuple[str, int]] = []
    for character in text:
        if character in READOUTS:
            seen[character] = seen.get(character, 0) + 1
            found.append((character, seen[character]))
    return found


#: What an address is wrapped in. A control character, so that nothing the game
#: writes can be mistaken for one and nothing an address contains can be
#: mistaken for the game's own text.
_WRAP = "\x00"


def address(text: str) -> str:
    """``text`` with every readout replaced by the address of that readout.

    The point is that a caller can then **split and trim the sentence and still
    know which occurrence each surviving readout was**. A description's readouts
    are numbered against the column the game ships, and a consumer that drops a
    clause -- the spelunking page drops *"(You have ^ Discoveries)"* -- would
    otherwise renumber the ones it kept, and every entry addressing them would
    quietly move.

    An address keeps its own mark character inside it, so a caller matching on
    the mark still matches. It contains no ``@``, no bracket and no word, so it
    cannot change where a sentence breaks or which clause a caller decides to
    drop. Pass the result to :func:`resolve`.
    """
    out: list[str] = []
    seen: dict[str, int] = {}
    for character in text:
        if character not in READOUTS:
            out.append(character)
            continue
        seen[character] = seen.get(character, 0) + 1
        out.append(f"{_WRAP}{character}{seen[character]}{_WRAP}")
    return "".join(out)


def resolve(addressed: str, says: Mapping[tuple[str, int], str]) -> str:
    """An addressed text with each readout filled in, or marked unsayable.

    ``says`` is keyed by the ``(mark, occurrence)`` pairs :func:`readings`
    returns. An address with no entry becomes :data:`UNSAYABLE`, which is the
    whole safety property: **a section nobody has written entries for renders
    with every readout marked rather than with a guessed number**, and adding
    the file's first entry for a section cannot change any other section.

    ``{`` and ``@`` are returned untouched.
    """
    out: list[str] = []
    for index, piece in enumerate(addressed.split(_WRAP)):
        if index % 2 == 0:
            out.append(piece)
            continue
        out.append(says.get((piece[0], int(piece[1:])), UNSAYABLE))
    return "".join(out)


def fill(text: str, says: Mapping[tuple[str, int], str]) -> str:
    """One whole description with its readouts filled in.

    :func:`address` and :func:`resolve` in one step, for a caller that keeps the
    sentence whole. A caller that cuts the sentence up has to address it first,
    or the occurrences it kept are numbered against what it kept rather than
    against what the game wrote.
    """
    return resolve(address(text), says)


__all__ = [
    "BREAK",
    "READOUTS",
    "UNSAYABLE",
    "VOCABULARY",
    "Mark",
    "address",
    "fill",
    "readings",
    "resolve",
]
