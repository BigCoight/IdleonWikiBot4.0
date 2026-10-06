"""What the guild bonus screen fills a bonus's text with, beyond its ``{``.

The screen writes the selected bonus's text (``GuildBonuses[i][3]``) with ``{``
its value, and two more marks only Bonus GP for small guilds has::

    replace(text, "}", "" + FormatBonuses(100 - ArbitraryCode5Inputs(func, x1, x2, level, 0, 0), ...))
    replace(text, "]", "" + Math.round(level + 10))

A text the game cuts with ``...`` it finishes in a second line, shown in turn
with the first::

    0 == GenINFO[64] ? 0 < SinTime(.6) && (DummyText = "...Storage_Chest_every_week._Next_in_" + TimerDisplay(...))
    : 9 == GenINFO[64] ? 0 < SinTime(.5) && (DummyText = "...Upgrading_this_DECREASES_the_bonus_%@GP,_but_raises_the_Cap")

The record: ``{"inverseOf": 100, "membersFrom": 10, "continued": {"0": text}}``.
A second line that runs into a readout (``Next in`` and a timer) ends at its
last full sentence: the wiki has no save to fill the readout from.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: ``}``: a number less the bonus's value.
INVERSE = re.compile(r'"\}",""\+\w+\._customBlock_FormatBonuses\((\d+)-\w+\._customBlock_ArbitraryCode5Inputs\(')
#: ``]``: the bonus's level plus a number.
MEMBERS = re.compile(r'"\]",""\+Math\.round\(\w+\.asNumber\(this\._GenINFO\[59\]\[0\|\w+\.asNumber\(this\._GenINFO\[64\]\)\]\)\+(\d+)\)')
#: A bonus's second line, and whether a readout follows it.
CONTINUED = re.compile(r'(\d+)==this\._GenINFO\[64\]\?0<\w+\._customBlock_SinTime\([.\d]+\)&&\(this\._DummyText="(\.\.\.[^"]*)"(\+?)')


def _one(pattern: re.Pattern[str], code: str, what: str) -> re.Match[str]:
    found = list(pattern.finditer(code))
    if len(found) != 1:
        raise FactNotFound(f"the guild bonus screen's {what}: {len(found)} matches of the known shape")
    return found[0]


def _line(text: str, readout: bool) -> str:
    """The game's literal as words: ``_`` a space, ``@`` a line break, a trailing readout cut."""
    words = text.replace("_", " ").replace("@", " ")
    if readout:
        cut = words.rfind(". ")
        if cut < 0:
            raise FactNotFound(f"the guild bonus screen's line {text!r} runs into a readout with no sentence before it")
        words = words[:cut + 1]
    return re.sub(r"\s+", " ", words).strip()


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_guild_bonus_screen`."""
    continued = {match.group(1): _line(match.group(2), bool(match.group(3)))
                 for match in CONTINUED.finditer(code)}
    if not continued:
        raise FactNotFound("the guild bonus screen finishes no text in the known shape")
    return {
        "inverseOf": int(_one(INVERSE, code, "} fill").group(1)),
        "membersFrom": int(_one(MEMBERS, code, "] fill").group(1)),
        "continued": continued,
    }


def read_guild_bonus_screen(root: Node, source: bytes) -> Record:
    """``{"inverseOf": n, "membersFrom": n, "continued": {"bonus index": text}}``.

    Raises:
        FactNotFound: If the screen's fills are not in the shape above.
    """
    return _read(text_of(root, source))


class GuildBonusScreenRecord(Model):
    """The ``guild_bonus_screen`` record."""

    inverse_of: int
    members_from: int
    continued: dict[str, str]


GUILD_BONUS_SCREEN = Fact(
    name="guild_bonus_screen",
    at=WHOLE_FILE,
    about="what the guild bonus screen fills a bonus's } and ] with, and the second line of a cut text",
    read=read_guild_bonus_screen,
    gives=GuildBonusScreenRecord,
)
