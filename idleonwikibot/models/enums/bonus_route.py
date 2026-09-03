"""How a row was put under a bonus."""

from __future__ import annotations

from enum import StrEnum


class BonusRoute(StrEnum):
    """What reached a row and decided it grants this bonus.

    Kept on every grant because the three are not worth the same and a reader
    has to be able to tell which they have. A key is the game's own machine name
    for the effect; a phrase is a person's judgement that two wordings mean one
    thing; a word match is neither.

    **What binds is the confidence and not this.** A phrase found inside a field
    that holds more than bonuses is as weak as a word match, and one rule about
    one number is easier to be right about than two rules about two things.
    """

    #: The row carries the game's own machine name for the effect and the bonus
    #: claims that name. The strongest evidence there is: the developer wrote it.
    Key = "key"
    #: A phrase somebody wrote into the bonus is in the row's own text.
    Phrase = "phrase"
    #: The bonus's name is spelled out, word for word, inside the row's text.
    #: Nobody has said those two wordings are one bonus, so a pairing found this
    #: way is always weak and never reaches the exported index.
    Word = "word"
