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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Int, Opening
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The bonus the screen shows, by its place.
SHOWN = "this._GenINFO[64]"
#: The opening of a text continued from the line before.
CONTINUES = "..."


def _line(text: str, readout: bool) -> str:
    """The game's literal as words: ``_`` a space, ``@`` a line break, a trailing readout cut."""
    words = text.replace("_", " ").replace("@", " ")
    if readout:
        cut = words.rfind(". ")
        if cut < 0:
            raise FactNotFound(f"the guild bonus screen's line {text!r} runs into a readout with no sentence before it")
        words = words[:cut + 1]
    return " ".join(words.split())


def _record(holes: dict[str, Json]) -> Record:
    """The two fills, and every continued second line by the bonus it belongs to.

    Raises:
        FactNotFound: If the screen continues no text.
    """
    continued: dict[str, Json] = {
        str(index): _line(dug(line, str), dug(more, bool))
        for index, (line, more) in zip(entries(holes, "index"), (entries(one) for one in entries(holes, "line")), strict=True)
        if dug(line, str).startswith(CONTINUES)
    }
    if not continued:
        raise FactNotFound("the guild bonus screen finishes no text in the known shape")
    return {"inverseOf": holes["inverse"], "membersFrom": holes["members"], "continued": continued}


class GuildBonusScreenRecord(Model):
    """The ``guild_bonus_screen`` record."""

    inverse_of: int
    members_from: int
    continued: dict[str, str]


#: The screen fills ``}`` with a number less the bonus's value, ``]`` with the
#: bonus's level plus a number, and finishes a text cut short (``...``) on a
#: second line, some with a readout after.
GUILD_BONUS_SCREEN = Fact(
    name="guild_bonus_screen",
    at=WHOLE_FILE,
    about="what the guild bonus screen fills a bonus's } and ] with, and the second line of a cut text",
    read=Pieces(
        anchor=Name("_DummyList3"),
        pieces=(
            '"" + FormatBonuses($inverse - ArbitraryCode5Inputs($$$), $$$)',
            f'"" + round(this._GenINFO[59][{SHOWN}] + $members)',
            Each(f"$index == {SHOWN} ? 0 < SinTime($_) && (this._DummyText = $line) : $_"),
        ),
        holes={"inverse": Int(), "members": Int(), "index": Int(), "line": Opening()},
        record=_record,
    ),
    gives=GuildBonusScreenRecord,
    place=Place("Guild Bonuses"),
)
