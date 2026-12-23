"""One side of a change as a sentence, what in it a renderer may draw, and the names a sentence needs."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol

#: What the game calls money in a drop table, and what a reader calls it.
COINS = "Coins"


class SubjectKind(StrEnum):
    """What sort of thing a sentence is about, for a renderer that can draw it.

    **Not the same question as which id namespace a name is in.** Money proves
    it: a coin drop names nothing at all, and what a page draws for it is the
    amount. A renderer maps these to whatever it has -- the wiki to its own
    templates, the terminal to nothing.
    """

    Item = "Item"
    Monster = "Monster"
    Coins = "Coins"
    Talent = "Talent"
    #: A companion: drawn with its picture, but a pet has no page of its own.
    Pet = "Pet"
    #: An alchemy liquid by its number, from 1; the argument is the number.
    Liquid = "Liquid"
    #: A summoning essence by its number, from 0; the argument is the number.
    Essence = "Essence"


class Names(Protocol):
    """The joins a sentence needs, as much of them as it needs.

    A protocol rather than an import: `core.wiki.source.Source` satisfies it
    already and this package does not depend on that one. A caller with no
    repositories to hand passes :data:`UNRESOLVED` and every name comes back as
    the id it went in as.
    """

    def item_name(self, internal: str) -> str: ...

    def card_name(self, internal: str) -> str: ...

    def recipe_at(self, tab: int, position: int) -> str: ...

    def talent_at(self, index: int) -> str: ...


class _Unresolved:
    """Every name as the id it came in as, for a build with nothing to ask."""

    def item_name(self, internal: str) -> str:
        return internal

    def card_name(self, internal: str) -> str:
        return internal

    def recipe_at(self, tab: int, position: int) -> str:
        return f"SmithingRecipes{tab} {position}"

    def talent_at(self, index: int) -> str:
        return f"TalentBook {index}"


#: What a changelog uses where the build being compared has no sections to build
#: repositories from. An archived capture need not have them, and a changelog
#: that refuses to render is worse than one whose names are ids.
UNRESOLVED: Names = _Unresolved()


@dataclass(frozen=True, slots=True)
class Subject:
    """One side's sentence, and the part of it a renderer may draw.

    Three fields rather than one because the three questions are separate, and
    money is what separates them: what the sentence *says*, which run of
    characters inside it may be replaced by a drawing, and what to hand that
    drawing. For an item all three agree -- the name is the text and the
    argument. For a coin drop the text is ``69x Coins`` and the argument is
    ``69``, because the wiki's own template says "coins" itself.
    """

    said: str
    #: The run of characters inside :attr:`said` a renderer may replace. Empty
    #: where nothing in the sentence is drawable.
    shown: str = ""
    #: What to hand the drawing. The same as :attr:`shown` unless a kind says
    #: otherwise.
    argument: str = ""
    #: What sort of thing :attr:`shown` is, or None where it is nothing a
    #: renderer has a way to draw.
    kind: SubjectKind | None = None
    #: The run inside :attr:`said` that is a probability (`` (0.001)``), drawn
    #: as the wiki's chance template, and the probability written positionally
    #: for it. Empty where the sentence states no odds.
    odds: str = ""
    chance: str = ""

    def __post_init__(self) -> None:
        if self.shown and not self.argument:
            object.__setattr__(self, "argument", self.shown)
